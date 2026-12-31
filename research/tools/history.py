"""Reconstruct the indexed chain and verify exact study and successor identities."""

import os
import re
from pathlib import Path

from . import publication, roster
from .common import ROOT, HistoryError, local, need, sha
from .evidence import check_trial
from .metrics import Metric, measured, record
from .models import Record, SLUG, archived, decode, decode_object, study
from .portfolio import active_papers, check_manuscripts, check_reopening, update_turns
from .render import decision_context, entry, grade_label, render
from .validation import validate_decision, validate_result

LAB = ROOT / 'research'


def _read_child(path: Path) -> bytes:
    # Only literal direct children of the already resolved archive ancestors.
    # Refuse final symlinks at open, not just in an earlier path check.
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as stream:
        return stream.read()


def read_archive(folder: Path, *, root: Path = ROOT) -> tuple[Record, Record]:
    name = local(folder).name
    original = _read_child(folder / "next.md")
    need(study(original) == name, "wrong archived proposal")
    decision = decode_object(_read_child(folder / "decision.json"))
    raw = _read_child(folder.parent.parent / f"{name}-result.json")
    result = decode_object(raw)
    header = archived(decision)
    if sha(raw) != header["result_sha256"]:
        raise HistoryError("changed graded result")
    validate_decision(decision, result)
    production = folder.parent.parent.parent == root / "research"
    tracked = production and isinstance(result, dict) and "next_papers" in result
    validate_result(result, original, require_portfolio=tracked, archived=True)
    if roster.mode(result):
        check_trial(folder.parent.parent.parent, original, result, live=False)
    if production:
        publication.audit(result)
        need(decision.get("plan_sha256") == sha(original), "changed archived plan")
    record(Metric.FILES, count=3)
    record(Metric.RECORDS)
    return result, decision


def indexed_names(index: str) -> list[str]:
    return re.findall(rf"\]\(({SLUG})/next.md\)", index)


@measured(Metric.ARCHIVE)
def history(lab: Path, current: str, *, resuming: bool = False,
            root: Path = ROOT) -> tuple[list[str], set[str], dict[str, int]]:
    """Return grades, deadlocks and stalled counts, excluding any replayed grade."""
    archive = local(lab / "experiments/archive")
    index = local(archive / "README.md").read_text()
    names = indexed_names(index)
    folders = {p.name for p in archive.iterdir() if p.is_dir()}
    if resuming and current in folders and current not in names:
        folders.remove(current)
    if len(names) != len(folders) or set(names) != folders:
        raise HistoryError("unindexed history")
    registered = folders | {current}
    for path in archive.parent.glob("*-result.json"):
        if path.name.removesuffix("-result.json") in registered:
            continue
        record = decode(local(path).read_bytes())
        need(
            not isinstance(record, dict) or "plan_sha256" not in record,
            f"unarchived grade: {path.name}",
        )
    grades: list[str] = []
    parked: set[str] = set()
    turns: dict[str, int] = {}
    expected = None
    for name in names:
        need(expected in (None, name), "broken plan sequence")
        result, decision = read_archive(archive / name, root=root)
        need(entry(name, result, decision) in index, "inconsistent archive index")
        expected = decision["proposal"]["study"]
        if resuming and name == current == names[-1]:
            continue
        check_reopening(parked, result)
        parked.difference_update(result.get("reopened", {}))
        parked.update(result.get("deadlocks", {}))
        update_turns(turns, result)
        grades.append(f"{name}: {grade_label(result)} — {result['finding']}")
    if not (resuming and names and names[-1] == current):
        need(expected in (None, current) and current not in folders, "detached plan")
    return grades, parked, turns


@measured(Metric.COMMAND)
def check(lab: Path = LAB, *, root: Path = ROOT) -> str:
    check_manuscripts(lab, root=root)
    card = decision_context(local(lab / "README.md").read_text())
    if lab == root / "research":
        need(card, "missing decision context")
    plan = local(lab / "next.md").read_bytes()
    name = study(plan)
    active_papers(lab, plan, root=root)
    result = local(lab / "experiments" / f"{name}-result.json")
    need(not result.exists(), f"{name}: unclosed result; review make plan before make finish")
    history(lab, name, root=root)
    return name


def active(expected: str | None = None, *, lab: Path = LAB, root: Path = ROOT) -> str:
    path = local(lab / "next.md")
    plan = path.read_bytes()
    name = check(lab, root=root)
    need(
        not (lab / ".handoff-pending.json").exists(),
        "pending decision; reconcile first",
    )
    need(path.read_bytes() == plan, "plan changed during check")
    token = f"{name}:{sha(plan)}"
    need(expected is None or expected == token, "not the frozen plan; stop")
    return token


def verify(token: str, *, lab: Path = LAB, root: Path = ROOT) -> str:
    need(re.fullmatch(rf"{SLUG}:[0-9a-f]{{64}}", token), "invalid plan key")
    name, digest = token.split(":")
    successor = active(lab=lab, root=root)
    folder = local(lab / "experiments/archive" / name)
    need(folder.is_dir(), f"{name} not closed")
    result, decision = read_archive(folder, root=root)
    need(
        result["plan_sha256"] == digest == decision["plan_sha256"],
        "different archived plan",
    )
    proposal = decision["proposal"]
    need(
        successor == f"{proposal['study']}:{sha(render(result, proposal))}",
        "active plan is not the exact successor; stop",
    )
    outcome = result['verdict']
    if mode := roster.mode(result):
        outcome = '; '.join(f"{paper}: {arm['grade']['verdict']}" for paper, arm in result[mode]['arms'].items())
    return f"Closed {name}: {outcome}. Successor: {proposal['study']}. Stop."
