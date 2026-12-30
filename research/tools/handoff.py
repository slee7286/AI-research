"""Close the graded study, retain its proposal and publish one successor."""

from __future__ import annotations

from .models import (CloseoutState, Invocation, Record, Review, routing, decode,
                     decode_object, encode as encode, study as study, text as text)

import argparse
import fcntl
import json
import os
import re
import subprocess
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from . import committee, common, next_search, planning, publication
from .common import ROOT, need, sha as sha, trial_matches
from .dispatch import LENSES

read_grade = decode_object
LAB = ROOT / "research"
BACKLOG = "icml-backlog.md"
VERDICTS = ("keep", "pass", "reject", "fail", "park", "blocked")
SLUG = r"[a-z][a-z0-9-]{0,63}"
FIELDS = ("control", "test", "budget", "pass", "fail", "stop")
LEVELS = ("none", "mechanism", "comparative", "replication-ready", "measured", *publication.THEORY)
SLOTS = ("Control", "Claim", "Venue", "Lead", "Blocker", "Counterevidence")


def paper_ids(plan: bytes, *, fixed: bool=False) -> list[str]:
    rows = re.findall(r"^\*\*Papers:\*\* (.+)$", plan.decode(), re.MULTILINE)
    if not rows:
        # The existing ICML plan predates labels. Never rewrite its frozen bytes.
        return [publication.ICML_ID] if fixed else []
    ids: list[str] = rows[0].strip().split(", ")
    need(len(rows) == 1 and all(re.fullmatch(SLUG, p) for p in ids)
         and len(ids) == len(set(ids)), "invalid frozen paper IDs")
    if fixed:
        need(set(ids) <= publication.TRACKS.keys(), "unknown paper track in frozen plan")
    return ids


def active_papers(lab: Path, plan: bytes) -> list[str]:
    return paper_ids(plan, fixed=lab == ROOT / "research")


def check_manuscripts(lab: Path) -> None:
    if lab != ROOT / "research":
        return
    folder = local(lab / "paper")
    if folder.exists():
        for path in folder.iterdir():
            if path.name == "README.md" and local(path).is_file():
                continue
            need(path.name in publication.TRACKS and local(path).is_dir(),
                 "put manuscript material under one of the four paper tracks")


def validate_portfolio(result: Record, before: bytes, *, required: bool=False) -> None:
    frozen = paper_ids(before, fixed=required)
    if 'four' in result:
        from .four import compose

        need(compose(before, result['four']) == result, 'four-paper grade or routing changed')
        frozen = list(publication.TRACKS)
    fields = ("stalled_turns", "next_papers", "deadlocks", "reopened")
    if not required and not frozen and not any(k in result for k in fields):
        return
    for field in fields:
        entries = result.get(field, {})
        need(isinstance(entries, dict), f"expected a paper map: {field}")
        if required:
            need(entries.keys() <= publication.TRACKS.keys(), f"unknown paper track in {field}")
        for paper, value in entries.items():
            need(re.fullmatch(SLUG, text(paper)), "invalid paper ID")
            if field == "stalled_turns":
                need(type(value) is int and value >= 0, "expected a nonnegative stalled turn count")
            else:
                need(len(text(value).encode()) <= 320, f"shorten {field} entry to 320 bytes")
    turns = result.get("stalled_turns", {})
    focus = result.get("next_papers", {})
    stopped = result.get("deadlocks", {})
    need(turns and focus, "record stalled_turns and select next_papers")
    need(not frozen or set(turns) == set(frozen), "report every frozen paper and no others")
    need(stopped.keys() <= turns.keys(), "deadlock outside this study")
    need(all(n < 6 or p in stopped for p, n in turns.items()), "declare deadlock at 6 stagnant turns")
    need(not stopped.keys() & focus.keys(), "switch away from the deadlocked paper")


def check_reopening(parked: set[str], result: Record) -> None:
    returning = parked.intersection(result.get("next_papers", {}))
    need(returning == set(result.get("reopened", {})), "record new evidence for each returning deadlock")


def update_turns(turns: dict[str, int], result: Record) -> None:
    turns.update(result.get("stalled_turns", {}))
    for paper in result.get("reopened", {}):
        turns.pop(paper, None)  # New evidence breaks the stagnant streak.


def validate_result(result: Record, before: bytes, *, require_level: bool=False, require_portfolio: bool=False) -> None:
    need(isinstance(result, dict) and result.get("verdict") in VERDICTS, "not final")
    need(result.get("plan_sha256") == sha(before), "result for a different plan")
    validate_portfolio(result, before, required=require_portfolio)
    validate_finding(result, require_level=require_level)


def validate_finding(result: Record, *, require_level: bool=True) -> None:
    need(result.get('verdict') in VERDICTS, 'not final')
    finding = text(result.get("finding"))
    need(len(finding.encode()) <= 4000, "summarize the finding in 4000 UTF-8 bytes")
    if require_level or "evidence_level" in result:
        need(result.get("evidence_level") in LEVELS, "missing or invalid evidence_level")
        if result["evidence_level"] in publication.THEORY:
            publication.audit(result)
        if result["verdict"] == "blocked" or "blocked_on" in result:
            need(re.fullmatch(SLUG, text(result.get("blocked_on"))), "use a stable missing-fact slug")
            need(len(text(result.get("reopen")).encode()) <= 320, "limit reopen to 320 bytes")


def compact(note: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", note).strip()


def decision_context(snapshot: str) -> str:
    """Keep the six planning inputs visible even when the narrative grows long."""
    sections = re.split(r"(?m)^## Decision context$", snapshot)
    if len(sections) == 1:
        return ""  # Historical snapshots and their packet hashes predate this section.
    need(len(sections) == 2, "duplicate decision context")
    card = compact(sections[1].partition("\n## ")[0])
    for slot in SLOTS:
        rows = re.findall(rf"(?m)^- {slot}: (.+)$", card)
        need(len(rows) == 1 and rows[0].strip(), f"expected one decision context row: {slot}")
    need(len(card.encode()) <= 1700, "shorten decision context to 1700 bytes excluding links")
    return card


def grade_label(result: Record) -> str:
    label: str = result["verdict"]
    if "evidence_level" in result:
        if "blocked_on" in result:
            label += f" [{result['blocked_on']}]"
        label += f" ({result['evidence_level']})"
    return label


def packet(snapshot: str, ledger: str, before: bytes, prior: list[str], result: Record, prior_turns: dict[str, int] | None=None) -> str:
    """Limit recurring context, not the on-disk record or latest finding."""

    def excerpt(note: str, size: int) -> str:
        raw = compact(note).encode()
        if len(raw) <= size:
            return raw.decode()
        return raw[: size - 3].decode(errors="ignore") + "..."

    negatives = ledger.partition("## What not to repeat without new evidence")[2]
    plan = before.decode().partition("## Why this task")[0]
    card = decision_context(snapshot)
    grade = grade_label(result) + ": " + result["finding"]
    if result.get("evidence_level") in publication.THEORY:
        for field in ("statement", "assumptions", "prior_result", "limitation"):
            grade += f"\n{field}: {excerpt(result[field], 500)}"
    if card:
        # Don't use most of the allowance repeating the predecessor's finding.
        title, _, goal = plan.partition("## One bounded goal")
        control, _, method = goal.partition("**Test:**")
        plan = excerpt(title.partition("\n")[0], 180) + "\n" + excerpt(control, 600)
        if method:
            plan += "\nTest: " + excerpt(method, 850)
    if "blocked_on" in result and "evidence_level" in result:
        fact = result["blocked_on"]
        grade += "\nReopen: " + result["reopen"]
        if result["verdict"] == "blocked" and any(
            g.partition(": ")[2].startswith(f"blocked [{fact}] ") for g in prior
        ):
            grade += f"\nREPEAT BLOCK: {fact}. Require a new source or instrument; otherwise park."
    if 'four' in result:
        record = result['four']
        grade += '\nSeparate outcomes (the headline covers only the original primary paper):'
        for paper in publication.TRACKS:
            row = record['arms'][paper]['grade']
            grade += f'\n{paper}: {grade_label(row)}: {excerpt(row["finding"], 300)}'
        focus = record['focus']
        arm = record['arms'][focus]
        grade += f'\nSelected arm: {focus}. Limit: {excerpt(arm["grade"]["limitation"], 300)}'
        for field in ('control', 'test', 'pass', 'fail', 'stop'):
            grade += f'\nProposed {field}: {excerpt(arm["next"][field], 300)}'
    if "next_papers" in result:
        carried = dict(prior_turns or {})
        update_turns(carried, result)
        for paper, turns in result["stalled_turns"].items():
            grade += f"\nStagnant turns: {paper}: {turns}"
        for paper in result["next_papers"]:
            if paper in carried and paper not in result["stalled_turns"]:
                grade += f"\nCarried stagnant turns: {paper}: {carried[paper]}"
        for paper, trigger in result.get("deadlocks", {}).items():
            grade += f"\nDEADLOCK: {paper}. Reopen only on: {trigger}"
        for paper, evidence in result.get("reopened", {}).items():
            grade += f"\nReopened {paper}: {evidence}"
        grade += "\nNext papers:"
        for paper, question in result["next_papers"].items():
            grade += f"\n{paper}: {question}"
    return "\n\n".join(
        [
            card or excerpt(snapshot, 1700),
            "Previous tests: " + excerpt(negatives or ledger, 1050),
            "Recent grades:\n" + "\n".join(excerpt(g, 250) for g in prior[-3:]),
            "Outgoing plan: " + excerpt(plan, 1650 if "evidence_level" in result else 2250),
            "New grade: " + grade,
        ]
    )


def validate_decision(decision: Record, result: Record | None=None) -> str:
    if routing(decision) == 2:
        if result is None or not isinstance(result.get("next_papers"), dict):
            raise ValueError("missing committee paper IDs")
        committee.validate(decision, list(result["next_papers"]))
    else:
        need("committee" not in decision, "missing committee routing version")
    proposal = decision["proposal"]
    need(re.fullmatch(SLUG, text(proposal["study"])), "unsafe successor name")
    minutes = proposal.get("budget")
    need(type(minutes) is int and 1 <= minutes <= 30, "budget must be 1–30 minutes")
    for field in (*FIELDS, "relevance"):
        if field != "budget":
            text(proposal[field])
    ranked = proposal["ranked"]
    need(isinstance(ranked, list) and len(ranked) == 3, "rank three alternatives")
    titles = {text(c["title"]).strip().casefold() for c in ranked}
    need(len(titles) == 3, "duplicate alternatives")
    for choice in ranked:
        text(choice["why"])
    lead = text(proposal["lead"])
    need(re.fullmatch(r"https://[^\s<>]+", lead), "expected an HTTPS lead")
    hits = {u for q in decision["queries"] if text(q["query"]) for u in q["urls"]}
    need(lead in hits, "lead was not returned by search")
    if "routing_version" in decision:
        need(decision["routing_version"] in (1, 2), "unknown routing version")
        next_search.validate_queries(decision["queries"])
        next_search.validate_routes(proposal)
    return text(proposal["study"])


def render(result: Record, proposal: Record) -> bytes:
    choices = proposal["ranked"]
    previous = result
    if 'four' in result:
        record = result['four']
        previous = record['arms'][record['focus']]['grade']
    lines = [
        "# Next decision: " + choices[0]["title"],
        "<!-- study: " + proposal["study"] + " -->",
        "**Proposed, not run.** Leave this for the next cycle.",
        f"**Last result ({previous['verdict']}):** {previous['finding']}",
    ]
    if "next_papers" in result:
        lines.append("**Papers:** " + ", ".join(result["next_papers"]))
        lines.extend(f"- {paper}: {question}" for paper, question in result["next_papers"].items())
    lines.append("## One bounded goal")
    for field in FIELDS:
        value = proposal[field]
        if field == "budget":
            value = (
                f"{value} min total, local only, 5 GB scratch, CPU by default. "
                "Use the registered resource limits. Stop if any step requires more."
            )
        lines.append(f"**{field.title()}:** {value}")
    lines.append("## Why this task, not the alternatives?")
    lines.append("\n".join(f"1. **{c['title']}** — {c['why']}" for c in choices))
    if "assessment" in proposal:
        lines.append("## Independent planning advice (not evidence)")
        lines.extend(f"- **{role.title()}:** {proposal['assessment'][role]}" for role in committee.ROLES)
    lines.append(
        f"**Search lead, not verified evidence:** <{proposal['lead']}> — {proposal['relevance']}"
    )
    if "assessment" in proposal:
        lines.append(
            "Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: "
            f"save `research/experiments/{proposal['study']}-result.json`, review `make plan`, "
            "then run `make finish`. History: `research/experiments/archive/README.md`."
        )
        return ("\n\n".join(lines) + "\n").encode()
    lines.append(
        "Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: "
        "call `research.tools.handoff.complete(result)` or save "
        f"`research/experiments/{proposal['study']}-result.json` and run `make finish`. "
        "History: `research/experiments/archive/README.md`."
    )
    return ("\n\n".join(lines) + "\n").encode()


def local(path: Path) -> Path:
    need(path.resolve() == path, f"unexpected symlink: {path}")
    return path


def entry(name: str, result: Record, decision: Record) -> str:
    return (
        f"- {decision['closed'][:10]} · [{name}]({name}/next.md) · "
        f"[{result['verdict']}](../{name}-result.json) · "
        f"[search]({name}/decision.json) → {decision['proposal']['study']}\n"
    )


def read_archive(folder: Path) -> tuple[Record, Record]:
    name = folder.name
    original = local(folder / "next.md").read_bytes()
    need(study(original) == name, "wrong archived proposal")
    decision = json.loads(local(folder / "decision.json").read_bytes())
    raw = local(folder.parent.parent / f"{name}-result.json").read_bytes()
    need(sha(raw) == decision["result_sha256"], "changed graded result")
    result = read_grade(raw)
    validate_decision(decision, result)
    production = folder.parent.parent.parent == ROOT / "research"
    tracked = production and isinstance(result, dict) and "next_papers" in result
    validate_result(result, original, require_portfolio=tracked)
    if 'four' in result:
        from .four import check_trial

        check_trial(folder.parent.parent.parent, original, result, live=False)
    if production:
        publication.audit(result)
        need(decision["plan_sha256"] == sha(original), "changed archived plan")
    return result, decision


def indexed_names(index: str) -> list[str]:
    return re.findall(rf"\]\(({SLUG})/next.md\)", index)


def history(lab: Path, current: str, *, resuming: bool=False) -> tuple[list[str], set[str], dict[str, int]]:
    """Return grades, deadlocks and stalled counts, excluding any replayed grade."""
    archive = local(lab / "experiments/archive")
    index = local(archive / "README.md").read_text()
    names = indexed_names(index)
    folders = {p.name for p in archive.iterdir() if p.is_dir()}
    if resuming and current in folders and current not in names:
        folders.remove(current)
    need(len(names) == len(folders) and set(names) == folders, "unindexed history")
    for path in archive.parent.glob("*-result.json"):
        if path.name.removesuffix("-result.json") in folders | {current}:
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
        result, decision = read_archive(archive / name)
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


def check(lab: Path=LAB) -> str:
    check_manuscripts(lab)
    card = decision_context(local(lab / "README.md").read_text())
    if lab == ROOT / "research":
        need(card, "missing decision context")
    plan = local(lab / "next.md").read_bytes()
    name = study(plan)
    active_papers(lab, plan)
    result = local(lab / "experiments" / f"{name}-result.json")
    need(not result.exists(), f"{name}: unclosed result; review make plan before make finish")
    history(lab, name)
    return name


def workers_for(store: Path, frozen: str) -> list[Record]:
    fields = ("route", "requested_model", "runtime_model", "state", "usage")
    workers = []
    for path in sorted(store.glob("*.json")):
        row = json.loads(local(path).read_bytes())
        if row.get("plan_sha256") == frozen:
            summary = {key: row.get(key) for key in fields}
            if row.get("purpose") == "fresh":
                summary["purpose"] = "fresh"
                if row.get("lens") in ("neutral", *LENSES):
                    summary["lens"] = row["lens"]
            workers.append(summary)
    return workers


def complete(result: Record | None=None, *, lab: Path=LAB, search: Invocation | None=None, preview: bool=False, reviewed: str | None=None) -> str:
    need(lab.resolve() != common.ROOT / "research" or search is None, "injected search is for disposable fixtures only")
    directory = os.open(lab, os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        before = local(lab / "next.md").read_bytes()
        token = f"{study(before)}:{sha(before)}"
        if lab == ROOT / "research":
            from . import checkpoint

            name = study(before)
            trial = f"research/experiments/{name}.md"
            with checkpoint.locked(ROOT) as pending:
                need(not pending.exists(), "recover the pending push first")
                need(checkpoint.head_matches(ROOT, checkpoint.PLAN, before), "plan not committed")
                need(trial_matches(checkpoint.git(ROOT, "show", f"HEAD:{trial}"), token), "register first")
                need(trial_matches(local(ROOT / trial).read_text(), token), "trial key changed")
                need(f"]({name}.md)" in local(ROOT / checkpoint.LEDGER).read_text(), "missing ledger link")
                need(checkpoint.remote_tip(ROOT) == checkpoint.git(ROOT, "rev-parse", "HEAD"), "remote moved")
            need(decision_context(local(lab / "README.md").read_text()), "missing decision context")
            grade = result if result is not None else read_grade(
                local(lab / "experiments" / f"{name}-result.json").read_bytes())
            publication.audit(grade)
        with tempfile.TemporaryDirectory(dir=lab) as temporary:
            successor = advance(lab, Path(temporary), result, search, preview=preview, reviewed=reviewed)
        # Only the integrator's checkout publishes. A scratch lab never touches Git.
        if lab == LAB and not preview:
            from . import checkpoint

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


def backlog_question(notes: str) -> str:
    ids = re.findall(r"^## D(\d+) .+$", notes, re.M)
    need(sorted(ids) == list("123456789"), "keep all nine ICML backlog directions exactly once")
    rows = re.findall(r"^Next ICML: (.*)$", notes, re.M)
    need(len(rows) == 1 and (rows[0] == "hold" or re.fullmatch(r"D[1-9]: .+\?", rows[0])),
         "expected one Next ICML: Dn: question? or hold")
    need(len(text(rows[0]).encode()) <= 320, "shorten Next ICML to 320 UTF-8 bytes")
    return text(rows[0])


def cycle_log(notes: str) -> list[str]:
    sections = notes.split("\n## Cycle log\n")
    need(len(sections) == 2, "expected one ICML cycle log")
    return [line for line in sections[1].splitlines() if line.strip()]


def review_backlog(notes: str, before: bytes, result: Record, *, production: bool=False) -> None:
    name = study(before)
    question = backlog_question(notes)
    log = cycle_log(notes)
    prefix = f"- [{name}](experiments/{name}.md) — "
    rows = [line for line in log if line.startswith(prefix)]
    tag = "deferred"
    if publication.ICML_ID in result.get("stalled_turns", {}):
        header = before.decode().partition("## One bounded goal")[0]
        frozen = re.search(rf"^- {publication.ICML_ID}: (D[1-9]): ", header, re.M)
        tag = frozen[1] if frozen else r"D[1-9]"  # Pre-backlog plans have no direction.
    need(len(rows) == 1 and re.fullmatch(tag + r": \S.*", rows[0][len(prefix):]),
         f"update the ICML cycle log once for {name} ({tag}) before grading")
    if production:
        from .checkpoint import git

        path = f"research/{BACKLOG}"
        if git(ROOT, "ls-tree", "--name-only", "HEAD", "--", path):
            prior = cycle_log(git(ROOT, "show", f"HEAD:{path}") + "\n")
        else:
            # The initial log may include instructions and an unkeyed baseline.
            prior = [line for line in log if not line.startswith("- [")]
        need(log == prior + rows, f"only append the {name} entry to the ICML cycle log")
    if publication.ICML_ID in result.get("next_papers", {}):
        need(question != "hold" and result["next_papers"][publication.ICML_ID] == question,
             "copy the reviewed Next ICML question into next_papers for last-iterate-sgd")


def closeout_state(lab: Path) -> CloseoutState:
    pending = local(lab / ".handoff-pending.json")
    backlog = local(lab / BACKLOG)
    return CloseoutState(local(lab / "README.md").read_text(), local(lab / "experiments/README.md").read_text(),
            pending.read_bytes() if pending.exists() else None,
            backlog.read_bytes() if backlog.exists() else None)


def review_grade(lab: Path, before: bytes, raw: bytes | None, state: CloseoutState, *, submitted: Record | None=None) -> Review:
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
        pending = json.loads(cached)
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
    from .four import check_trial

    check_trial(lab, before, result, live=True)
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


def advance(lab: Path, staging: Path, result: Record | None, search: Invocation | None, *, preview: bool=False, reviewed: str | None=None) -> str:
    plan = local(lab / "next.md")
    before = plan.read_bytes()
    name = study(before)
    experiments = lab / "experiments"
    archive = experiments / "archive"
    saved = local(archive / name)
    receipt = local(experiments / f"{name}-result.json")
    index = local(archive / "README.md")
    previous_index = index.read_bytes()
    pending = local(lab / ".handoff-pending.json")
    state = closeout_state(lab)
    _, _, cached, _ = state
    fresh = not receipt.exists()
    need(not fresh or result is not None, f"no graded result: {receipt}")
    raw, result, context, inputs, decision = review_grade(
        lab, before, None if fresh else receipt.read_bytes(), state, submitted=result)
    if 'four' in result and not preview:
        staged = cached
        if staged is None and saved.exists():
            staged = local(saved / 'decision.json').read_bytes()
        need(staged and reviewed == sha(staged), 'review the exact committee decision before make four-finish')
    if fresh:
        grade_file = staging / "result.json"
        grade_file.write_bytes(raw)
        os.link(grade_file, receipt)

    def check_grade_and_plan() -> None:
        need(local(receipt).read_bytes() == raw, "grade changed during selection")
        need(local(plan).read_bytes() == before, "plan changed during selection")

    def guard() -> None:
        check_grade_and_plan()
        need(not pending.exists() and not saved.exists(), "decision appeared during selection")
        need(closeout_state(lab) == state, "context changed during selection")
        need(local(index).read_bytes() == previous_index, "history changed during selection")

    def candidate(row: Record) -> str:
        successor = validate_decision(row, result)
        for exists, reason in (
            (successor == name or (archive / successor).exists(), "reused study"),
            (local(experiments / f"{successor}-result.json").exists(), "existing result"),
            (local(experiments / f"{successor}.md").exists(), "existing trial"),
        ):
            if exists:
                raise planning.Failure("research_decision", reason + ": " + successor)
        return successor

    selecting = decision is None
    if decision is None:
        need(preview or lab.resolve() != common.ROOT / "research", "run make plan and review the decision before make finish")
        store = local(lab.parent / "build/dispatch")
        frozen = inputs["plan_sha256"]
        workers = workers_for(store, frozen)
        journal = planning.Journal(store / "planning" / frozen, inputs, guard)
        stage = publication.stage()
        if search is None:
            response = committee.select(journal, stage + "\n" + context, frozen, list(result["next_papers"]),
                                        lambda row: candidate(dict(row, **inputs)))
        else:
            # Offline integration fixtures exercise the legacy single-planner contract.
            response = journal.run("planner", context, lambda _: search(context),
                                   lambda row: candidate(dict(row, routing_version=1)))
            response = dict(response, routing_version=1)
        guard()
        decision = dict(response, conference_stage=stage, closed=datetime.now(UTC).isoformat(),
                        workers=workers, planner_attempts=len(journal.history),
                        evidence_bytes=len(context.encode()), **inputs)
    successor = candidate(decision)
    # A structurally valid edit of the pending proposal is still a different decision.
    # Archive replay on a clean clone deliberately needs no ignored files.
    if cached is not None:
        folder = local(lab.parent / "build/dispatch/planning" / inputs["plan_sha256"])
        if decision.get("routing_version") == 2 or (folder / "decision.json").exists():
            seal = local(folder / "decision.json")
            need(seal.is_file() and seal.read_bytes() == cached, "preview changed")
    replacement = render(result, decision["proposal"])
    need(study(replacement) == successor, "invalid replacement")
    outgoing = staging / "archive"
    outgoing.mkdir()
    (outgoing / "next.md").write_bytes(before)
    (outgoing / "decision.json").write_bytes(cached if cached is not None else encode(decision))
    if selecting:
        # Retain the validated search even if publishing the directory fails.
        if decision.get("routing_version") == 2:
            seal = local(journal.folder / "decision.json")
            if not seal.exists():
                planning.write_once(seal, decision)
            # A crash may have occurred between sealing and linking. Keep the first timestamp.
            data = seal.read_bytes()
            prior = json.loads(data)
            need(dict(decision, closed=prior["closed"]) == prior, "preview changed")
            decision = prior
            (outgoing / "decision.json").write_bytes(data)
        os.link(outgoing / "decision.json", pending)
    (staging / "next.md").write_bytes(replacement)
    line = entry(name, result, decision).encode()
    (staging / "index").write_bytes(previous_index + line)

    def check_index() -> None:
        need(
            local(index).read_bytes() == previous_index,
            "history changed during selection",
        )

    check_grade_and_plan()
    check_index()
    if preview:
        print(encode(decision).decode())
        return successor
    if not saved.exists():
        outgoing.rename(saved)
    else:
        need(read_archive(saved) == (result, decision), "archive collision")
    if cached is not None or selecting:
        pending.unlink()
    if line.rstrip(b"\n") not in previous_index.splitlines():
        check_index()
        (staging / "index").replace(index)
    check_grade_and_plan()
    (staging / "next.md").replace(plan)
    return check(lab)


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
