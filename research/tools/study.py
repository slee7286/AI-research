"""Read-only entry and exit checks for one proposal, never a study runner."""

from __future__ import annotations

from pathlib import Path
from .models import Identity

import argparse
import json
import re
import subprocess

from . import handoff, publication
from .common import need, sha, trial_matches

PORTFOLIO = (publication.GOAL + " Check all four milestones in research/publication.md; prioritize the least slack. "
             "Read research/icml-backlog.md and update its cycle log before grading, even on deferral. "
             "Keep the frozen plan first. When last-iterate-sgd is next, route its Next ICML question. "
             "After 3 stagnant turns on a paper, use one fresh-context review if in scope and budget. "
             "Keep the plan's seeded assignment (neutral or one proof hint); no rerolls. "
             "Verify the lead; do not reset the count for advice. On deadlock or 6 stagnant turns, "
             "park it and switch within the four at handoff. Interleave or parallelize as warranted.")


def active(expected: str | None=None, *, lab: Path=handoff.LAB) -> str:
    path = handoff.local(lab / "next.md")
    plan = path.read_bytes()
    name = handoff.check(lab)
    need(
        not (lab / ".handoff-pending.json").exists(),
        "pending decision; reconcile first",
    )
    need(path.read_bytes() == plan, "plan changed during check")
    token = f"{name}:{sha(plan)}"
    need(expected is None or expected == token, "not the frozen plan; stop")
    return token


def preflight(expected: str | None=None, *, lab: Path=handoff.LAB) -> Identity:
    token = active(expected, lab=lab)
    name, digest = token.split(":")
    report: Identity = {"study": name, "plan_sha256": digest}
    active(token, lab=lab)
    return report


def routing_note(archive: Path, predecessors: list[str], plan: bytes) -> str:
    """Bind the proposal to its issuing decision, not a mutable count of prompts."""
    if not predecessors:
        return ""
    number = 0
    turns: dict[str, int] = {}
    for name in predecessors:
        result, decision = handoff.read_archive(archive / name)
        if decision.get("routing_version") == 1:
            number += 1
        handoff.update_turns(turns, result)
    need(plan == handoff.render(result, decision["proposal"]), "not the exact successor; stop")
    carried = [f"{p}: {turns[p]}" for p in handoff.paper_ids(plan) if turns.get(p)]
    note = "\nCarried stagnant turns: " + ", ".join(carried) if carried else ""
    if decision.get("routing_version") != 1 or number > 6:
        return note
    task = "compare decision yield across these six at close" if number == 6 else "record decision and cost"
    return f"\nRouting pilot {number}/6: {task}.{note}"


def cycle(lab: Path=handoff.LAB) -> str:
    """Inspect local state only. Recovery takes precedence over new work."""
    from . import checkpoint

    root = lab.parent
    if not checkpoint.git(root, "rev-list", "--all", "--max-count=1"):
        return "BOOTSTRAP: no commits. Review research/agent-lab.md before publishing a baseline. No study started."
    studies = lab / "experiments"
    archive = studies / "archive"
    with checkpoint.locked(root) as pending:
        head = checkpoint.git(root, "rev-parse", "HEAD")
        if pending.exists():
            need(handoff.local(pending).read_text().strip() == head, "pending push is not HEAD")
            return "RECOVER push only: review HEAD, then python3 -m research.tools.checkpoint retry. Verify and stop."
        need(checkpoint.git(root, "rev-parse", "origin/main") == head,
             "local origin/main differs from HEAD; check the remote and reconcile first")
        plan = handoff.local(lab / "next.md").read_bytes()
        name = handoff.study(plan)
        token = f"{name}:{sha(plan)}"
        names = handoff.indexed_names(handoff.local(archive / "README.md").read_text())
        if not checkpoint.head_matches(root, checkpoint.PLAN, plan):
            need(names, "uncommitted plan edit; stop")
            previous = handoff.local(archive / names[-1] / "next.md").read_bytes()
            need(checkpoint.head_matches(root, checkpoint.PLAN, previous), "unexpected plan edit; stop")
            old = f"{names[-1]}:{sha(previous)}"
            verify(old, lab=lab)
            return (f"RECOVER rollover only: review, then python3 -m research.tools.checkpoint close {old}. "
                    "No search or measurements. Verify and stop.")
        # An interrupted rollover may already have indexed this plan's own grade.
        predecessors = names[:-1] if names and names[-1] == name else names
        note = routing_note(archive, predecessors, plan)
        receipt = handoff.local(studies / f"{name}-result.json")
        if receipt.exists():
            _, grade, _, _, decision = handoff.review_grade(lab, plan, receipt.read_bytes(), handoff.closeout_state(lab))
            if 'four' in grade:
                finish = 'Run make plan, review the committee and use make four-finish per research/four.md.'
                if decision:
                    staged = handoff.local(lab / '.handoff-pending.json')
                    if not staged.exists():
                        staged = handoff.local(archive / name / 'decision.json')
                    finish = f'After independent review: make four-finish KEY={token} REVIEWED={sha(staged.read_bytes())}'
                return f'RECOVER grade only: {token}\n{finish}\nNo remeasurement or new cycle.'
            return (f"RECOVER grade only: {token}\nReview evidence and planner receipts. "
                    "Run make plan, inspect the decision, then make finish without confirmation. Never remeasure. Verify and stop.")
        active(token, lab=lab)
        trial = handoff.local(studies / f"{name}.md")
        if trial.exists():
            need(trial_matches(trial.read_text(), token), "existing trial has a different or missing key")
            from .four import MARKER, reservation

            if MARKER in trial.read_text().splitlines():
                path = str(trial.relative_to(root))
                registered = checkpoint.git(root, 'ls-files', '--', path)
                step = 'four-review' if registered and not reservation(lab, token).exists() else 'four-run'
                return (f"RESUME: four-paper trial. Follow research/four.md; never duplicate a launch.\n"
                        f"KEY: {token}\nAfter review: make {step} KEY={token}")
            action = "RESUME: inspect registration, receipts, job state and remaining budget. No restart or redesign."
        else:
            need(not checkpoint.git(root, "ls-files", "--", str(trial.relative_to(root))),
                 "tracked trial missing; reconcile first")
            action = ("TRIAGE: compare Advance, Unblock and Challenge. Use the most decisive feasible mode. "
                      "Honor this plan or document why to park it unrun; never substitute a different trial.")
        papers = ", ".join(handoff.active_papers(lab, plan)) or "see research/README.md"
        return (f"{action}{note}\nPapers: {papers}. {PORTFOLIO}\nKEY: {token}\n"
                "Follow research/agent-lab.md. Verify live origin/main, "
                "run keyed preflight, register before measuring and checkpoint each milestone. "
                "Close and verify only this key. Leave the successor unstarted.")


def goal(lab: Path=handoff.LAB) -> str:
    # Never interpolate body text or search results into a slash command.
    action = cycle(lab)
    if action.startswith(("RECOVER", "BOOTSTRAP")):
        return ("/goal Run make cycle first and follow research/agent-lab.md. "
                "Resolve only the following operation without confirmation. "
                "If the state has changed, stop. Do not start another study.\n" + action)
    token = active(lab=lab)
    name = token.split(":")[0]
    return f"""/goal Run only the {name} study in this AI-research checkout.
Outcome: Grade once from observed evidence, archive the frozen plan and propose one successor. A negative or justified blocked verdict counts.
Portfolio: {PORTFOLIO}
Verify: Report decisive evidence, verified origin/main checkpoints, passing `make check` and `python3 -m research.tools.study verify {token}`.
Constraints: First run make cycle. Recover unfinished work without confirmation. Otherwise run make check and python3 -m research.tools.study preflight {token}. Before measuring, preregister with python3 -m research.tools.checkpoint register {token}. Use checkpoint save for every coherent tested change as it lands. Never rerun a graded study or a validated decision.
Scope: Follow research/agent-lab.md and research/next.md within their caps. Choose tools and scoped workers autonomously. No conference submission, background monitoring or successor execution.
Stop when: The study closes, the frozen plan changes unexpectedly, the budget is exhausted or recovery is unsafe. Preserve evidence and report unresolved blockers."""


def verify(token: str, *, lab: Path=handoff.LAB) -> str:
    need(re.fullmatch(rf"{handoff.SLUG}:[0-9a-f]{{64}}", token), "invalid plan key")
    name, digest = token.split(":")
    successor = active(lab=lab)
    folder = handoff.local(lab / "experiments/archive" / name)
    need(folder.is_dir(), f"{name} not closed")
    result, decision = handoff.read_archive(folder)
    need(
        result["plan_sha256"] == digest == decision["plan_sha256"],
        "different archived plan",
    )
    proposal = decision["proposal"]
    need(
        successor == f"{proposal['study']}:{sha(handoff.render(result, proposal))}",
        "active plan is not the exact successor; stop",
    )
    outcome = result['verdict']
    if 'four' in result:
        outcome = '; '.join(f"{paper}: {arm['grade']['verdict']}" for paper, arm in result['four']['arms'].items())
    return f"Closed {name}: {outcome}. Successor: {proposal['study']}. Stop."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("prompt")
    commands.add_parser("cycle")
    commands.add_parser("goal")
    start = commands.add_parser("preflight")
    start.add_argument("plan", nargs="?")
    start.add_argument("--json", action="store_true")
    commands.add_parser("verify").add_argument("plan")
    args = parser.parse_args()
    try:
        if args.action == "prompt":
            print(f"Run one autonomous research cycle in {handoff.LAB.parent}. "
                  "Start with make cycle and follow research/agent-lab.md. Recover unfinished work first; "
                  f"otherwise choose and complete the highest-value decision. {PORTFOLIO} Commit, push and verify. "
                  "Leave the next proposal unstarted.")
        elif args.action == "cycle":
            print(cycle())
        elif args.action == "goal":
            print(goal())
        elif args.action == "verify":
            print(verify(args.plan))
        else:
            report = preflight(args.plan)
            if args.json:
                print(json.dumps(report, indent=2))
            else:
                print("Plan and history only; check this study's inputs separately.")
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.SubprocessError,
    ) as exc:
        parser.exit(1, f"Study check blocked: {exc}\n")
