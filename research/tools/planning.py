"""Local, append-only planner receipts. Calendar dates are labels, never quotas."""

from __future__ import annotations

from pathlib import Path
from collections.abc import Callable
from .models import Record, Invocation, FailureKind, Usage

import json
import os
import re
import subprocess
import tempfile
import time
from datetime import UTC, datetime, timedelta

from .common import need, sha


class Failure(ValueError):
    """Only controlled, public-safe diagnostics may go into a correction prompt."""

    def __init__(self, kind: FailureKind, reason: str, *, wait: int=0) -> None:
        self.kind = kind
        self.wait = wait
        self.usage: Usage | None = None
        super().__init__(reason)


def canonical(value: object) -> bytes:
    return json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":")).encode()


def write_once(path: Path, record: object) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent) as tmp:
        tmp.write(canonical(record) + b"\n")
        tmp.flush()
        os.fsync(tmp.fileno())
        os.link(tmp.name, path)


def now() -> datetime:
    return datetime.now(UTC)


def transport(message: object, fallback: str) -> Failure:
    """Extract a code, never echo provider bodies, argv or untrusted search results."""
    raw = str(message)
    code = re.search(r"(?i)(?:HTTP(?:/\d(?:\.\d)?)?|status(?: code)?|error code)[: =]+([45]\d\d)\b", raw)
    if code:
        status = int(code[1])
        if status in (408, 504):
            return Failure("timeout", f"{fallback}: HTTP {status}")
        if status in (425, 429, 500, 502, 503):
            delay = re.search(r"(?i)retry-after[: ]+(\d+)", raw)
            return Failure("transient_infrastructure", f"{fallback}: HTTP {status}",
                           wait=int(delay[1]) if delay else 0)
        return Failure("infrastructure", f"{fallback}: HTTP {status}")
    for cause in ("timed out", "timeout", "rate limit", "temporarily unavailable",
                  "connection reset", "connection refused", "temporary failure in name resolution"):
        if cause in raw.lower():
            kind: FailureKind = "timeout" if cause in ("timed out", "timeout") else "transient_infrastructure"
            return Failure(kind, f"{fallback}: {cause}")
    return Failure("infrastructure", fallback)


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


class Journal:
    def __init__(self, folder: Path, inputs: dict[str, str], guard: Callable[[], None]) -> None:
        need(folder.resolve() == folder, "unexpected planning symlink")
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.folder, self.guard = folder, guard
        self.binding = sha(canonical(inputs))
        self.history: list[Record] = []
        self.cache: dict[str, tuple[str, Record]] = {}
        reservations = []
        for path in folder.iterdir():
            need(not path.is_symlink(), "unexpected planning symlink")
            match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-(\d+)", path.name)
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}-\d+\.json", path.name):
                need(path.with_suffix("").is_file(), "outcome without reservation")
            if match:
                reservations.append((match[1], int(match[2]), path))
        for _, _, path in sorted(reservations):
            self.load(path)

    def load(self, path: Path) -> None:
        raw = path.read_bytes()
        outcome = path.with_suffix(".json")
        if not raw.startswith(b"{"):
            # A legacy marker proves consumption, NOT success or a failure category.
            need(not outcome.exists() and re.fullmatch(rb"[A-Za-z0-9][A-Za-z0-9._ -]{0,79}\n", raw),
                 "damaged planning reservation")
            self.history.append(dict(attempt=path.name, role="legacy", status="unknown"))
            return
        start = json.loads(raw)
        need(start["attempt"] == path.name, "changed reservation identity")
        need(start["binding"] == self.binding, "planning inputs changed; restore reviewed inputs")
        if not outcome.exists():
            # Called under the exclusive lab lock; no live writer can own this reservation.
            write_once(outcome, dict(reservation=sha(raw), status="failed", kind="interrupted", end=now().isoformat(),
                                     reason="no terminal receipt; remote completion unknown"))
        row = json.loads(outcome.read_bytes())
        need(row.get("reservation") == sha(raw), "outcome does not match reservation")
        need(row["status"] in {"ok", "failed"}, "invalid planner outcome")
        summary = {k: v for k, v in row.items() if k != "result"}
        self.history.append(dict(start, **summary))
        if row["status"] == "ok":
            need(row["digest"] == sha(canonical([row["reservation"], row["result"]])), "changed planner receipt")
            self.cache[start["role"]] = start["prompt"], row["result"]

    def reserve(self, role: str, prompt: str, correction: str="") -> Path:
        day = now().date().isoformat()
        serial = max((int(r["attempt"].split("-")[-1]) for r in self.history
                      if r["attempt"].startswith(day + "-")), default=0) + 1
        path = self.folder / f"{day}-{serial}"
        write_once(path, dict(attempt=path.name, role=role, start=now().isoformat(),
                              prompt=sha(prompt.encode()), binding=self.binding,
                              submitted=sha((prompt + correction).encode())))
        return path

    def run(self, role: str, prompt: str, invoke: Invocation, validate: Callable[[Record], object]) -> Record:
        self.guard()
        if role in self.cache:
            fingerprint, cached = self.cache[role]
            need(fingerprint == sha(prompt.encode()), "cached planner prompt changed")
            validate(cached)
            return cached
        if self.history and (wait := self.history[-1].get("retry_after")):
            until = datetime.fromisoformat(self.history[-1]["end"]) + timedelta(seconds=wait)
            need(now() >= until, f"respect provider Retry-After until {until.isoformat()}")
        correction = ""
        for n in range(BURST):
            if n:
                self.guard()
            path = self.reserve(role, prompt, correction)
            reservation = sha(path.read_bytes())
            value = None
            try:
                value = invoke(prompt + correction)
                need(isinstance(value, dict), "invalid planner response envelope")
                validate(value)
                self.guard()
                digest = sha(canonical([reservation, value]))
            except BaseException as exc:
                issue = diagnose(exc)
                delay = max(issue.wait, DELAYS.get(issue.kind, 0) * 2**n)
                retry = n + 1 < BURST and issue.kind in DELAYS and delay <= 60
                write_once(path.with_suffix(".json"), dict(
                    reservation=reservation, status="failed", kind=issue.kind, reason=str(issue), end=now().isoformat(),
                    retry_seconds=delay if retry else None, retry_after=issue.wait,
                    usage=value.get("usage") if isinstance(value, dict) else issue.usage))
                self.load(path)
                print(f"{path.name} {role}: {issue.kind}: {issue}")
                if not retry:
                    raise
                self.guard()
                if issue.kind in ("malformed_output", "schema_validation"):
                    correction = ("\nCorrection for the same task: " + str(issue) +
                                  ". Return one valid JSON object matching the requested fields. "
                                  "Do not change the evidence, invent a hit or weaken the scientific test.")
                time.sleep(delay)
                continue
            write_once(path.with_suffix(".json"), dict(status="ok", end=now().isoformat(),
                       reservation=reservation, digest=digest, result=value, usage=value.get("usage")))
            self.load(path)
            return value
        raise RuntimeError("empty planner burst")
