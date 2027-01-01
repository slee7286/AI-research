"""Coordinate locked grade review, selection, staging and publication."""

from __future__ import annotations

import argparse
import fcntl
import os
import re
import subprocess
import tempfile

from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from . import checkpoint, committee, common, history as archive_chain, planning, portfolio, publication, roster
from . import next_search as next_search
from .common import ROOT as ROOT, local as local, need, sha as sha, trial_matches
from .evidence import check_trial, outcomes_merge
from .metrics import Metric, measured
from .models import (CloseoutState, FIELDS as FIELDS, Invocation, LENSES, Plan, Record, Review,
                     SLUG as SLUG, decode_object, encode as encode, study as study, text as text, usage_counts)
from .portfolio import (BACKLOG as BACKLOG, backlog_question as backlog_question,
                        check_reopening as check_reopening, cycle_log as cycle_log,
                        paper_ids as paper_ids, update_turns as update_turns)
from .render import (compact as compact, decision_context as decision_context, entry as entry,
                     grade_label as grade_label, packet as packet, render as render, SLOTS as SLOTS)
from .validation import (LEVELS as LEVELS, VERDICTS as VERDICTS, validate_decision as validate_decision,
                         validate_result as validate_result, validate_finding as validate_finding,
                         validate_portfolio as validate_portfolio)

LAB = ROOT / 'research'
read_grade = decode_object
indexed_names = archive_chain.indexed_names


# Compatibility entry points keep the injected checkout root of disposable labs.
def check(lab: Path = LAB) -> str:
    return archive_chain.check(lab, root=ROOT)


def history(lab: Path, current: str, *, resuming: bool = False) -> tuple[list[str], set[str], dict[str, int]]:
    return archive_chain.history(lab, current, resuming=resuming, root=ROOT)


def read_archive(folder: Path) -> tuple[Record, Record]:
    return archive_chain.read_archive(folder, root=ROOT)


def active_papers(lab: Path, plan: bytes) -> list[str]:
    return portfolio.active_papers(lab, plan, root=ROOT)


def check_manuscripts(lab: Path) -> None:
    portfolio.check_manuscripts(lab, root=ROOT)


def review_backlog(notes: str, before: bytes, result: Record, *, production: bool = False) -> None:
    portfolio.review_backlog(notes, before, result, production=production, root=ROOT)


def workers_for(store: Path, frozen: str) -> list[Record]:
    fields = ("route", "requested_model", "runtime_model", "state", "usage")
    workers = []
    for path in sorted(store.glob("*.json")):
        row = decode_object(local(path).read_bytes())
        if row.get("plan_sha256") == frozen:
            summary = {key: row.get(key) for key in fields}
            summary["usage"] = usage_counts(row.get("usage"))
            if row.get("purpose") == "fresh":
                summary["purpose"] = "fresh"
                if row.get("lens") in ("neutral", *LENSES):
                    summary["lens"] = row["lens"]
            workers.append(summary)
    return workers


def _has_trial_link(ledger: str, name: str) -> bool:
    filename = re.escape(f"{name}.md")
    return re.search(rf"\[[^\[\]\r\n]+\]\({filename}\)", ledger) is not None


@measured(Metric.COMMAND)
def complete(result: Record | None = None, *, lab: Path = LAB,
             search: Invocation | None = None, preview: bool = False, reviewed: str | None = None) -> str:
    need(lab.resolve() != common.ROOT / "research" or search is None, "injected search is for disposable fixtures only")
    directory = os.open(lab, os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        before = local(lab / "next.md").read_bytes()
        token = Plan.parse(before).key
        if lab == ROOT / "research":
            name = study(before)
            trial = f"research/experiments/{name}.md"
            with checkpoint.locked(ROOT) as pending:
                need(not pending.exists(), "recover the pending push first")
                need(checkpoint.head_matches(ROOT, checkpoint.PLAN, before), "plan not committed")
                need(trial_matches(checkpoint.git(ROOT, "show", f"HEAD:{trial}"), token), "register first")
                need(trial_matches(local(ROOT / trial).read_text(), token), "trial key changed")
                need(_has_trial_link(local(ROOT / checkpoint.LEDGER).read_text(), name) or
                     outcomes_merge(lab, token), "missing ledger link")
                need(checkpoint.remote_tip(ROOT) == checkpoint.git(ROOT, "rev-parse", "HEAD"), "remote moved")
            need(decision_context(local(lab / "README.md").read_text()), "missing decision context")
            grade = result if result is not None else read_grade(
                local(lab / "experiments" / f"{name}-result.json").read_bytes())
            publication.audit(grade)
        with tempfile.TemporaryDirectory(dir=lab) as temporary:
            successor = advance(lab, Path(temporary), result, search, preview=preview, reviewed=reviewed)
        # Only the integrator's checkout publishes. A scratch lab never touches Git.
        if lab == LAB and not preview:
            try:
                checkpoint.close(token, lab=lab)
            except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
                raise ValueError(
                    f"Plan already advanced. {exc}. Do not rerun the search. "
                    f"If not committed, run python3 -m research.tools.checkpoint close {token}"
                ) from exc
        return successor
    finally:
        os.close(directory)


def closeout_state(lab: Path) -> CloseoutState:
    pending = local(lab / ".handoff-pending.json")
    backlog = local(lab / BACKLOG)
    return CloseoutState(local(lab / "README.md").read_text(), local(lab / "experiments/README.md").read_text(),
            pending.read_bytes() if pending.exists() else None,
            backlog.read_bytes() if backlog.exists() else None)


def review_grade(lab: Path, before: bytes, raw: bytes | None, state: CloseoutState,
                 *, submitted: Record | None = None) -> Review:
    """Check a proposed or saved grade and any interrupted decision without writing."""
    check_manuscripts(lab)
    name = study(before)
    prior, parked, turns = history(lab, name, resuming=True)
    snapshot, ledger, cached, backlog = state
    require_level = bool(decision_context(snapshot))
    saved = local(lab / "experiments/archive" / name)
    decision = None
    if saved.exists():
        _, decision = read_archive(saved)
        need((saved / "next.md").read_bytes() == before, "archive collision")
    if cached is not None:
        pending = decode_object(cached)
        need(isinstance(pending, dict), "invalid pending decision")
        need(decision is None or decision == pending, "archive collision")
        decision = pending

    # Only a saved grade bound to a validated decision can predate the portfolio.
    # Even on recovery, frozen paper IDs or partial maps still force validation.
    def check_result(grade: Record) -> None:
        legacy = raw is not None and decision is not None and isinstance(grade, dict) and "next_papers" not in grade
        required = lab == ROOT / "research" and not legacy
        validate_result(grade, before, require_level=require_level, require_portfolio=required)
        check_reopening(parked, grade)

    if submitted is not None:
        check_result(submitted)
        if raw is None:
            raw = encode(submitted)
    if raw is None:
        raise ValueError("missing saved grade")
    result = read_grade(raw)
    need(submitted is None or submitted == result, "different result already saved")
    check_result(result)
    check_trial(lab, before, result, live=True)
    if submitted is not None and roster.mode(result):
        need(_has_trial_link(ledger, name), "missing ledger link; keep the plain trial target before grading")
    context = packet(snapshot, ledger, before, prior, result, turns)
    inputs = {
        "result_sha256": sha(raw),
        "plan_sha256": sha(before),
        "context_sha256": sha(context.encode()),
        "sources_sha256": sha(encode([snapshot, ledger, prior])),
    }
    # Only the reviewed next_papers question goes to search. Bind the full local
    # record to this closeout, never retrofit a pre-backlog cached decision.
    if decision is None:
        production = lab == ROOT / "research"
        if production:
            need(backlog is not None, f"missing {BACKLOG}")
        if backlog is not None:
            review_backlog(backlog.decode(), before, result, production=production)
            inputs["backlog_sha256"] = sha(backlog)
    elif "backlog_sha256" in decision:
        if backlog is None:
            raise ValueError(f"missing {BACKLOG}")
        inputs["backlog_sha256"] = sha(backlog)
    if decision is not None:
        need(all(decision.get(k) == v for k, v in inputs.items()), "decision inputs changed")
        validate_decision(decision, result)
    return Review(raw, result, context, inputs, decision)


@dataclass(frozen=True, slots=True)
class Transition:
    lab: Path
    plan: Plan
    review: Review
    state: CloseoutState
    previous_index: bytes

    @property
    def experiments(self) -> Path:
        return self.lab / 'experiments'

    @property
    def saved(self) -> Path:
        return local(self.experiments / 'archive' / self.plan.name)

    @property
    def pending(self) -> Path:
        return local(self.lab / '.handoff-pending.json')

    @property
    def index(self) -> Path:
        return local(self.experiments / 'archive/README.md')

    @property
    def seal(self) -> Path:
        folder = self.lab.parent / 'build/dispatch/planning' / self.review.inputs['plan_sha256']
        return local(folder / 'decision.json')

    def check_grade_and_plan(self) -> None:
        receipt = local(self.experiments / f'{self.plan.name}-result.json')
        need(receipt.read_bytes() == self.review.raw, 'grade changed during selection')
        need(local(self.lab / 'next.md').read_bytes() == self.plan.raw, 'plan changed during selection')

    def check_index(self) -> None:
        need(self.index.read_bytes() == self.previous_index, 'history changed during selection')

    def guard(self) -> None:
        self.check_grade_and_plan()
        need(not self.pending.exists() and not self.saved.exists(), 'decision appeared during selection')
        need(closeout_state(self.lab) == self.state, 'context changed during selection')
        self.check_index()

    def candidate(self, row: Record) -> str:
        experiments = self.experiments
        archive = experiments / 'archive'
        name = self.plan.name
        result = self.review.result
        successor = validate_decision(row, result)
        for exists, reason in (
            (successor == name or (archive / successor).exists(), "reused study"),
            (local(experiments / f"{successor}-result.json").exists(), "existing result"),
            (local(experiments / f"{successor}.md").exists(), "existing trial"),
        ):
            if exists:
                raise planning.Failure("research_decision", reason + ": " + successor)
        return successor



def select(tx: Transition, search: Invocation | None) -> Record:
    _, result, context, inputs, _ = tx.review
    guard, candidate = tx.guard, tx.candidate
    lab = tx.lab
    store = local(lab.parent / "build/dispatch")
    frozen = inputs["plan_sha256"]
    workers = workers_for(store, frozen)
    journal = planning.Journal(store / "planning" / frozen, inputs, guard)
    stage = publication.stage()
    if tx.seal.exists():
        need(search is None and set(journal.cache) == {*committee.ROLES, 'director'},
             'sealed decision lacks complete planner receipts; restore before recovery')
        # Calendar reminders can change overnight. Reconstruct the original
        # Director input; its exact prompt digest must still match the journal.
        previous = decode_object(tx.seal.read_bytes()).get('conference_stage')
        if not isinstance(previous, str):
            raise ValueError('missing sealed calendar')
        stage = previous
    if search is None:
        briefs = result['team']['evidence']['projects'] if 'team' in result else None
        previous_owner = portfolio.icml_for(result, tx.plan.raw) == publication.PREVIOUS_ICML_ID
        response = committee.select(journal, stage + "\n" + context, frozen, list(result["next_papers"]),
                                    lambda row: candidate(dict(row, **inputs)), stalled=committee.redirects(result),
                                    briefs=briefs, previous=previous_owner)
    else:
        # Offline integration fixtures exercise the legacy single-planner contract.
        response = journal.run("planner", context, lambda _: search(context),
                               lambda row: candidate(dict(row, routing_version=1)))
        response = dict(response, routing_version=1)
    guard()
    decision = dict(response, conference_stage=stage, closed=datetime.now(UTC).isoformat(),
                    workers=workers, planner_attempts=len(journal.history),
                    evidence_bytes=len(context.encode()), **inputs)
    return decision


def stage_decision(tx: Transition, decision: Record, staging: Path) -> Record:
    """Seal first, then link the exact selected bytes for interrupted publication."""
    cached = tx.state.pending
    selecting = tx.review.decision is None
    successor = tx.candidate(decision)
    if cached is not None and (decision.get('routing_version') == 2 or tx.seal.exists()):
        need(tx.seal.is_file() and tx.seal.read_bytes() == cached, 'preview changed')
    replacement = render(tx.review.result, decision['proposal'])
    need(study(replacement) == successor, 'invalid replacement')
    outgoing = staging / 'archive'
    outgoing.mkdir()
    common.stage_bytes(outgoing / 'next.md', tx.plan.raw)
    data = cached if cached is not None else encode(decision)
    if selecting and decision.get('routing_version') == 2:
        if not tx.seal.exists():
            planning.write_once(tx.seal, decision)
        data = tx.seal.read_bytes()
        prior = decode_object(data)
        need(dict(decision, closed=prior['closed']) == prior, 'preview changed')
        decision = prior
    common.stage_bytes(outgoing / 'decision.json', data)
    common.sync_directory(outgoing)
    if selecting:
        os.link(outgoing / 'decision.json', tx.pending)
        common.sync_directory(tx.lab)
    common.stage_bytes(staging / 'next.md', replacement)
    return decision


def publish(tx: Transition, decision: Record, staging: Path, preview: bool) -> str:
    line = entry(tx.plan.name, tx.review.result, decision).encode()
    common.stage_bytes(staging / 'index', tx.previous_index + line)
    has_pending = tx.state.pending is not None or tx.review.decision is None
    if has_pending:
        expected = tx.state.pending or (planning.canonical(decision) + b'\n'
                                        if decision.get('routing_version') == 2 else encode(decision))
        need(tx.pending.read_bytes() == expected, 'pending decision changed during publication')
    need(closeout_state(tx.lab)._replace(pending=None) == tx.state._replace(pending=None),
         'context changed during publication')
    tx.check_grade_and_plan()
    tx.check_index()
    if preview:
        print(encode(decision).decode())
        return study((staging / 'next.md').read_bytes())
    if not tx.saved.exists():
        (staging / 'archive').rename(tx.saved)
        common.sync_directory(tx.saved.parent)
    else:
        need(read_archive(tx.saved) == (tx.review.result, decision), 'archive collision')
    if has_pending:
        need(tx.pending.read_bytes() == expected, 'pending decision changed during publication')
        tx.pending.unlink()
        common.sync_directory(tx.lab)
    if line.rstrip(b'\n') not in tx.previous_index.splitlines():
        tx.check_index()
        (staging / 'index').replace(tx.index)
        common.sync_directory(tx.index.parent)
    tx.check_grade_and_plan()
    (staging / 'next.md').replace(local(tx.lab / 'next.md'))
    common.sync_directory(tx.lab)
    return check(tx.lab)


def advance(lab: Path, staging: Path, result: Record | None, search: Invocation | None, *,
            preview: bool = False, reviewed: str | None = None) -> str:
    plan = Plan.parse(local(lab / 'next.md').read_bytes())
    experiments = lab / 'experiments'
    receipt = local(experiments / f'{plan.name}-result.json')
    index = local(experiments / 'archive/README.md').read_bytes()
    state = closeout_state(lab)
    fresh = not receipt.exists()
    need(not fresh or result is not None, f'no graded result: {receipt}')
    review = review_grade(lab, plan.raw, None if fresh else receipt.read_bytes(), state, submitted=result)
    tx = Transition(lab, plan, review, state, index)
    if roster.mode(review.result) and not preview:
        staged = state.pending
        if staged is None and tx.saved.exists():
            staged = local(tx.saved / 'decision.json').read_bytes()
        need(staged and reviewed == sha(staged), 'review the exact committee decision before make team-finish')
    if fresh:
        grade_file = staging / 'result.json'
        common.stage_bytes(grade_file, review.raw)
        os.link(grade_file, receipt)
        common.sync_directory(receipt.parent)
    decision = review.decision
    if decision is None:
        need(preview or lab.resolve() != common.ROOT / 'research',
             'run make plan and review the decision before make finish')
        decision = select(tx, search)
    staged_decision = stage_decision(tx, decision, staging)
    return publish(tx, staged_decision, staging, preview)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("plan", "finish", "check"))
    args = parser.parse_args()
    try:
        if args.action == "plan":
            complete(preview=True)
        else:
            active = complete() if args.action == "finish" else check()
            print(f"Current proposal: {active} (research/next.md)")
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as e:
        parser.exit(1, f"Handoff blocked: {e}\n")
