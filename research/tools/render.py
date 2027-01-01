"""Deterministic Markdown and bounded advisory context; no filesystem I/O."""

import re

from . import committee, publication, roster, sgd
from .common import need
from .models import FIELDS, Record
from .portfolio import update_turns
from .resources import OPEN_BUDGET

SLOTS = ("Control", "Claim", "Venue", "Lead", "Blocker", "Counterevidence")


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


def packet(snapshot: str, ledger: str, before: bytes, prior: list[str],
           result: Record, prior_turns: dict[str, int] | None = None) -> str:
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
    if mode := roster.mode(result):
        record = result[mode]
        grade += '\nSeparate outcomes (the headline covers only the original primary paper):'
        for paper in (publication.LEGACY_TRACKS if mode == 'four' else record['arms']):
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
        # The version signal lives in the bound snapshot, never in today's checkout.
        # Only the Director sees the packet; no map contents or new tool access.
        if ('## SGD programme' in snapshot.splitlines() and
                set(sgd.DIRECTIONS).intersection(result["next_papers"])):
            grade += ("\nFor the selected scope, treat the two directions as one SGD programme. "
                      "Separation is administrative. Consider mathematical transfers without duplicate "
                      "credit or work. Preserve independent tests, selected IDs and venue assignments.")
            if '## SGD roadmap' in snapshot.splitlines():
                grade += ("\nFor SGD only, apply L0–L8 within the supplied questions. Protect the ICML "
                          "fallback and frozen claims. Secure L0 dependencies, then prioritize the L1 "
                          "matched separation. Prefer the first unresolved productive objective; justify "
                          "a higher independent test by a blocker or complementary work.")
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


def render(result: Record, proposal: Record) -> bytes:
    choices = proposal["ranked"]
    previous = result
    if mode := roster.mode(result):
        record = result[mode]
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
            value = OPEN_BUDGET if value == "unlimited" else (
                f"{value} min total, local only, 5 GB scratch, CPU by default. "
                "Use the registered resource limits. Stop if any step requires more."
            )
        lines.append(f"**{field.title()}:** {value}")
    lines.append("## Why this task, not the alternatives?")
    lines.append("\n".join(f"1. **{c['title']}** — {c['why']}" for c in choices))
    if "assessment" in proposal:
        lines.append("## Independent planning advice (not evidence)")
        lines.extend(f"- **{role.title()}:** {proposal['assessment'][role]}" for role in committee.ROLES)
    if "redirections" in proposal:
        lines.append("## Council redirections (advice only; no restart or reset)")
        lines.extend(f"- {paper}: {route}" for paper, route in sorted(proposal["redirections"].items()))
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


def entry(name: str, result: Record, decision: Record) -> str:
    return (
        f"- {decision['closed'][:10]} · [{name}]({name}/next.md) · "
        f"[{result['verdict']}](../{name}-result.json) · "
        f"[search]({name}/decision.json) → {decision['proposal']['study']}\n"
    )
