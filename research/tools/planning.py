"""Local, append-only planner receipts. Calendar dates are labels, never quotas."""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import time
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from contextlib import nullcontext
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import get_args

from .common import install, local, need, sha
from .metrics import Metric, measured, record
from .models import (Attempt, FailureKind, Invocation, Record, Reservation, Role, Usage,
                     decode_object, fields, usage_counts)


class Failure(ValueError):
    """Only controlled, public-safe diagnostics may go into a correction prompt."""

    def __init__(self, kind: FailureKind, reason: str, *, wait: int = 0) -> None:
        self.kind = kind
        self.wait = wait
        self.usage: Usage | None = None
        super().__init__(reason)


def canonical(value: object) -> bytes:
    return json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":")).encode()


def write_once(path: Path, record: object) -> None:
    install(path, canonical(record) + b"\n")


def now() -> datetime:
    return datetime.now(UTC)


def retry_after(raw: str) -> int:
    """Use the longest visible Retry-After. Never persist a provider header."""
    delays = [0]
    for token in re.findall(r'(?im)retry-after[: ]+([^\r\n]+)', raw):
        if number := re.match(r'\d+', token):
            delays.append(int(number[0]))
            continue
        try:
            deadline = parsedate_to_datetime(token)
        except (ValueError, OverflowError):
            continue  # No recognized provider deadline; use normal category backoff.
        if deadline.tzinfo is not None:
            delays.append(math.ceil((deadline - now()).total_seconds()))
    return max(delays)


def transport(message: object, fallback: str) -> Failure:
    """Extract a code, never echo provider bodies, argv or untrusted search results."""
    raw = str(message)
    code = re.search(r"(?i)(?:HTTP(?:/\d(?:\.\d)?)?|status(?: code)?|error code)[: =]+([45]\d\d)\b", raw)
    seconds = retry_after(raw)
    if code:
        status = int(code[1])
        if status in (408, 504):
            return Failure("timeout", f"{fallback}: HTTP {status}", wait=seconds)
        if status in (425, 429, 500, 502, 503):
            return Failure("transient_infrastructure", f"{fallback}: HTTP {status}",
                           wait=seconds)
        return Failure("infrastructure", f"{fallback}: HTTP {status}", wait=seconds)
    for cause in ("timed out", "timeout", "rate limit", "temporarily unavailable",
                  "connection reset", "connection refused", "temporary failure in name resolution"):
        if cause in raw.lower():
            kind: FailureKind = "timeout" if cause in ("timed out", "timeout") else "transient_infrastructure"
            return Failure(kind, f"{fallback}: {cause}", wait=seconds)
    return Failure("infrastructure", fallback, wait=seconds)


def diagnose(error: BaseException) -> Failure:
    if isinstance(error, Failure):
        return error
    if isinstance(error, subprocess.TimeoutExpired):
        return Failure("timeout", f"CLI exceeded {error.timeout}s; remote completion unknown")
    if isinstance(error, TimeoutError):
        return Failure("timeout", "planner transport timed out")
    if isinstance(error, subprocess.CalledProcessError):
        return transport(error.stderr, f"CLI exit {error.returncode}")
    if isinstance(error, OSError):
        return transport(error.strerror, f"{type(error).__name__}: errno {error.errno}")
    if isinstance(error, json.JSONDecodeError):
        return Failure("malformed_output", f"JSON {error.msg} at line {error.lineno} column {error.colno}")
    if isinstance(error, UnicodeError):
        return Failure("malformed_output", "invalid output encoding")
    if isinstance(error, ValueError):
        return Failure("integrity", str(error))
    if isinstance(error, (KeyboardInterrupt, SystemExit)):
        return Failure("interrupted", type(error).__name__)
    return Failure("internal", type(error).__name__)


DELAYS = {"transient_infrastructure": 3, "timeout": 3, "malformed_output": 1, "schema_validation": 1}
BURST = 3  # Stops unattended retry storms, not a daily or cumulative limit.


def jobs() -> int:
    value = os.environ.get('AI_RESEARCH_PLANNER_JOBS', '1')
    need(value in ('1', '2', '3', '4'), 'AI_RESEARCH_PLANNER_JOBS must be 1, 2, 3 or 4')
    return int(value)


@dataclass(frozen=True, slots=True)
class Task:
    role: str
    prompt: str
    invoke: Invocation
    validate: Callable[[Record], object]
    attempt: int = 0
    correction: str = ''
    queued: float = field(default_factory=time.monotonic)

    def retry(self, issue: Failure) -> Task:
        correction = self.correction
        if issue.kind in ('malformed_output', 'schema_validation'):
            correction = ('\nCorrection for the same task: ' + str(issue) +
                          '. Return one valid JSON object matching the requested fields. '
                          'Do not change the evidence, invent a hit or weaken the scientific test.')
        return Task(self.role, self.prompt, self.invoke, self.validate, self.attempt + 1, correction)


@dataclass(frozen=True, slots=True)
class Reply:
    value: Record | None
    error: BaseException | None
    elapsed: float


def _invoke(call: Invocation, prompt: str) -> Reply:
    """The only pool entry point. No journal, validator, guard or shared state."""
    start = time.perf_counter()
    try:
        return Reply(call(prompt), None, time.perf_counter() - start)
    except BaseException as exc:
        # Even a cancelled client must return control to its durable reservation owner.
        return Reply(None, exc, time.perf_counter() - start)


class Journal:
    """Single owner under the lab lock. Only terminal, bound successes are reusable."""

    def __init__(self, folder: Path, inputs: dict[str, str], guard: Callable[[], None]) -> None:
        need(folder.resolve() == folder, 'unexpected planning symlink')
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.folder, self.guard = folder, guard
        self.binding = sha(canonical(inputs))
        self.history: list[Record] = []
        self.cache: dict[str, tuple[str, Record]] = {}
        self.outstanding: dict[Path, str] = {}
        self.bound_files: dict[Path, str] = {}
        self.serials: dict[str, int] = {}
        self.interrupted: dict[str, str] = {}
        self.blocked_until: datetime | None = None
        reservations = []
        for path in folder.iterdir():
            need(not path.is_symlink(), 'unexpected planning symlink')
            match = re.fullmatch(r'(\d{4}-\d{2}-\d{2})-(\d+)', path.name)
            if re.fullmatch(r'\d{4}-\d{2}-\d{2}-\d+\.json', path.name):
                need(path.with_suffix('').is_file(), 'outcome without reservation')
            if match:
                reservations.append((match[1], int(match[2]), path))
        for day, serial, path in sorted(reservations):
            self.serials[day] = serial
            self.load(path)

    def load(self, path: Path) -> None:
        raw = local(path).read_bytes()
        outcome = local(path.with_suffix('.json'))
        self.bound_files[path] = sha(raw)
        if not raw.startswith(b'{'):
            # A legacy marker proves consumption, NOT success or a failure category.
            need(not outcome.exists() and re.fullmatch(rb'[A-Za-z0-9][A-Za-z0-9._ -]{0,79}\n', raw),
                 'damaged planning reservation')
            self.history.append(dict(attempt=path.name, role='legacy', status='unknown'))
            return
        start = fields(decode_object(raw), set(Reservation.__annotations__), 'reservation', exact=True)
        need(start['attempt'] == path.name, 'changed reservation identity')
        need(start['binding'] == self.binding, 'planning inputs changed; restore reviewed inputs')
        need(start['role'] in get_args(Role) and isinstance(start['start'], str) and
             all(isinstance(start[k], str) and re.fullmatch('[a-f0-9]{64}', start[k])
                 for k in ('prompt', 'submitted')), 'damaged planning reservation')
        if not outcome.exists():
            # Exclusive lock: only on restart can a reservation lack its receipt.
            need(path not in self.outstanding, 'missing active receipt')
            write_once(outcome, Attempt(reservation=sha(raw), status='failed', kind='interrupted',
                       end=now().isoformat(), reason='no terminal receipt; remote completion unknown'))
        terminal = outcome.read_bytes()
        self.bound_files[outcome] = sha(terminal)
        row = fields(decode_object(terminal), {'reservation', 'status', 'end'}, 'outcome')
        need(row['reservation'] == sha(raw), 'outcome does not match reservation')
        need(row.keys() <= Attempt.__annotations__.keys(), 'invalid planner outcome fields')
        self._accept(start, row)
        self.history.append(dict(start, **{k: v for k, v in row.items() if k != 'result'}))
        self.outstanding.pop(path, None)

    def _accept(self, start: Record, row: Record) -> None:
        role = start['role']
        need(isinstance(row['end'], str), 'invalid receipt timestamp')
        end = datetime.fromisoformat(row['end'])
        need(end.tzinfo is not None, 'missing receipt timezone')
        if row['status'] == 'ok':
            need(set(row) <= {'status', 'reservation', 'end', 'digest', 'result', 'usage'} and
                 isinstance(row.get('result'), dict) and
                 row.get('digest') == sha(canonical([row['reservation'], row['result']])),
                 'changed planner receipt')
            need(role not in self.cache, 'duplicate accepted planner role')
            self.cache[role] = start['prompt'], row['result']
        else:
            need(row['status'] == 'failed' and row.get('kind') in get_args(FailureKind) and
                 not {'digest', 'result'}.intersection(row), 'invalid planner outcome')
            delay = row.get('retry_after', 0)
            need(type(delay) is int and 0 <= delay <= 999999999, 'invalid provider delay')
            if delay:
                until = end + timedelta(seconds=delay)
                self.blocked_until = max(until, self.blocked_until or until)
        if row.get('kind') == 'interrupted':
            self.interrupted[role] = row['reservation']
        else:
            self.interrupted.pop(role, None)

    def reusable(self, task: Task) -> bool:
        self.guard()
        if task.role in self.cache:
            fingerprint, cached = self.cache[task.role]
            need(fingerprint == sha(task.prompt.encode()), 'cached planner prompt changed')
            task.validate(cached)
            record(Metric.CACHE)
            return True
        if task.role in self.interrupted:
            digest = self.interrupted[task.role]
            need(digest in os.environ.get('AI_RESEARCH_ACK_INTERRUPTED', '').split(','),
                 f'interrupted {task.role}; reconcile before retry: reservation {digest}')
        return False

    def reserve(self, role: str, prompt: str, correction: str = '') -> Path:
        need(role in get_args(Role) and role not in self.cache, 'invalid or accepted role')
        if self.blocked_until is not None:
            need(now() >= self.blocked_until, f'respect provider Retry-After until {self.blocked_until.isoformat()}')
        start = now()
        day = start.date().isoformat()
        serial = self.serials.get(day, 0) + 1
        path = self.folder / f'{day}-{serial}'
        reservation = Reservation(attempt=path.name, role=role, start=start.isoformat(),
                                  prompt=sha(prompt.encode()), binding=self.binding,
                                  submitted=sha((prompt + correction).encode()))
        write_once(path, reservation)
        self.serials[day] = serial
        self.outstanding[path] = sha(canonical(reservation) + b'\n')
        need(sha(local(path).read_bytes()) == self.outstanding[path], 'changed reservation before invocation')
        return path

    def verify(self) -> None:
        """Check exact local inputs at acceptance; never memoize across a transition."""
        self.guard()
        for path, digest in self.bound_files.items():
            need(local(path).is_file() and sha(path.read_bytes()) == digest, 'changed planner receipt')

    def _publish(self, path: Path, receipt: Attempt) -> None:
        outcome = path.with_suffix('.json')
        write_once(outcome, receipt)
        self.load(path)
        need(self.bound_files[outcome] == sha(canonical(receipt) + b'\n'), 'changed planner receipt')

    def finish(self, task: Task, path: Path, reply: Reply) -> tuple[Task, int] | None:
        """Validate and persist one outcome before accepting it or considering a retry."""
        record(Metric.INVOCATION, reply.elapsed)
        record(Metric(task.role), reply.elapsed)
        reservation = self.outstanding[path]
        value = reply.value
        try:
            if reply.error is not None:
                raise reply.error
            if not isinstance(value, dict):
                raise ValueError('invalid planner response envelope')
            task.validate(value)
            self.guard()
            digest = sha(canonical([reservation, value]))
        except BaseException as exc:
            # This boundary owns the terminal receipt, including cancellation.
            issue = diagnose(exc)
            record(Metric(issue.kind))
            if issue.wait:
                record(Metric.THROTTLE)
            delay = max(issue.wait, DELAYS.get(issue.kind, 0) * 2**task.attempt)
            retry = task.attempt + 1 < BURST and issue.kind in DELAYS and delay <= 60
            failure = Attempt(reservation=reservation, status='failed', kind=issue.kind,
                              reason=str(issue), end=now().isoformat(), retry_after=issue.wait,
                              retry_seconds=delay if retry else None,
                              usage=usage_counts(value.get('usage')) if isinstance(value, dict) else issue.usage)
            self._publish(path, failure)
            print(f'{path.name} {task.role}: {issue.kind}: {issue}')
            if not retry:
                raise
            self.guard()
            return task.retry(issue), delay
        success = Attempt(status='ok', end=now().isoformat(), reservation=reservation,
                          digest=digest, result=value, usage=usage_counts(value.get('usage')))
        self._publish(path, success)
        return None

    def run(self, role: str, prompt: str, invoke: Invocation, validate: Callable[[Record], object]) -> Record:
        return self.run_all([Task(role, prompt, invoke, validate)], 1)[role]

    @measured(Metric.PLANNING)
    def run_all(self, tasks: list[Task], limit: int) -> dict[str, Record]:
        need(not self.outstanding, 'unfinished planner attempt; reopen the journal under the lab lock')
        need(type(limit) is int and 1 <= limit <= 4, 'invalid planner concurrency')
        need(len({task.role for task in tasks}) == len(tasks), 'duplicate planner role')
        need(all(task.role in get_args(Role) for task in tasks), 'unknown planner role')
        if len(tasks) > 1:
            need(all(task.role not in ('director', 'planner') for task in tasks), 'dependent planner role')
        self.verify()
        missing = [task for task in tasks if not self.reusable(task)]
        # Bounded waves: do not release the next group until all prior outcomes
        # are accounted for. This also makes a provider delay global, not per lane.
        with (ThreadPoolExecutor(max_workers=limit) if limit > 1 else nullcontext()) as pool:
            for offset in range(0, len(missing), limit):
                pending = missing[offset:offset + limit]
                while pending:
                    pending, delay = self._wave(pending, pool)
                    if delay:
                        time.sleep(delay)
        self.verify()
        return {task.role: self.cache[task.role][1] for task in tasks}

    def _wave(self, tasks: list[Task], pool: ThreadPoolExecutor | None) -> tuple[list[Task], int]:
        active: dict[Future[Reply], tuple[Task, Path]] = {}
        retries: list[Task] = []
        delay = 0
        fatal: BaseException | None = None
        queued = list(tasks)
        while active or queued:
            try:
                if queued and fatal is None and not delay and not any(f.done() for f in active):
                    task = queued.pop(0)
                    self.guard()
                    path = self.reserve(task.role, task.prompt, task.correction)
                    record(Metric.QUEUE, time.monotonic() - task.queued)
                    if task.attempt:
                        record(Metric.RETRY)
                    prompt = task.prompt + task.correction
                    if pool is None:
                        future: Future[Reply] = Future()
                        future.set_result(_invoke(task.invoke, prompt))
                    else:
                        future = pool.submit(_invoke, task.invoke, prompt)
                    active[future] = task, path
                    continue
                if not active:
                    break
                done, _ = wait(active, return_when=FIRST_COMPLETED)
                for completed in done:
                    task, path = active.pop(completed)
                    retry = self.finish(task, path, completed.result())
                    if retry is not None:
                        next_task, seconds = retry
                        delay = max(delay, seconds)
                        retries.append(next_task)
            except BaseException as exc:
                # Stop submitting. Drain and journal every other completed call;
                # an interrupted write leaves its reservation for explicit recovery.
                if fatal is None:
                    fatal = exc
        if fatal is not None:
            raise fatal
        return retries + queued, delay
