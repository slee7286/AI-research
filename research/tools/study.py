"""Read-only entry and exit checks for one proposal, never a study runner."""

import argparse
import json
import re
import subprocess

from . import handoff
from .common import need, sha

PORTFOLIO = ("Review each paper after 3 stagnant turns. On deadlock or 6 stagnant turns, "
             "park it and switch topics at handoff. Choose parallel or sequential papers as warranted.")


def active(expected=None, *, lab=handoff.LAB):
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


def preflight(expected=None, *, lab=handoff.LAB):
    token = active(expected, lab=lab)
    name, digest = token.split(":")
    report = {"study": name, "plan_sha256": digest}
    active(token, lab=lab)
    return report


def routing_note(archive, predecessors, plan):
    """Bind the proposal to its issuing decision, not a mutable count of prompts."""
    if not predecessors:
        return ""
    number, turns = 0, {}
    for name in predecessors:
        result, decision = handoff.read_archive(archive / name)
        if decision.get("routing_version") == 1:
            number += 1
        turns.update(result.get("stalled_turns", {}))
        for paper in result.get("reopened", {}):
            turns.pop(paper, None)  # New evidence breaks the stagnant streak.
    need(plan == handoff.render(result, decision["proposal"]), "not the exact successor; stop")
    carried = [f"{p}: {turns[p]}" for p in handoff.paper_ids(plan) if turns.get(p)]
    note = "\nCarried stagnant turns: " + ", ".join(carried) if carried else ""
    if decision.get("routing_version") != 1 or number > 6:
        return note
    task = "compare decision yield across these six at close" if number == 6 else "record decision and cost"
    return f"\nRouting pilot {number}/6: {task}.{note}"


def cycle(lab=handoff.LAB):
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
            _, parked = handoff.history(lab, name, resuming=True)
            card = handoff.decision_context(handoff.local(lab / "README.md").read_text())
            grade = json.loads(receipt.read_bytes())
            handoff.validate_result(grade, plan, require_level=bool(card),
                                    require_portfolio=lab == handoff.ROOT / "research")
            handoff.check_reopening(parked, grade)
            return (f"RECOVER grade only: {token}\nReview evidence, saved decision and attempt cap. "
                    "Run make finish without confirmation within the cap. Never remeasure. Verify and stop.")
        active(token, lab=lab)
        trial = handoff.local(studies / f"{name}.md")
        if trial.exists():
            need(token in trial.read_text(), "existing trial has a different or missing key")
            action = "RESUME: inspect registration, receipts, job state and remaining budget. No restart or redesign."
        else:
            need(not checkpoint.git(root, "ls-files", "--", str(trial.relative_to(root))),
                 "tracked trial missing; reconcile first")
            action = ("TRIAGE: compare Advance, Unblock and Challenge. Use the most decisive feasible mode. "
                      "Honor this plan or document why to park it unrun; never substitute a different trial.")
        papers = ", ".join(handoff.paper_ids(plan)) or "see research/README.md"
        return (f"{action}{note}\nPapers: {papers}. {PORTFOLIO}\nKEY: {token}\n"
                "Follow research/agent-lab.md. Verify live origin/main, "
                "run keyed preflight, register before measuring and checkpoint each milestone. "
                "Close and verify only this key. Leave the successor unstarted.")


def goal(lab=handoff.LAB):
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


def verify(token, *, lab=handoff.LAB):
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
    return f"Closed {name}: {result['verdict']}. Successor: {proposal['study']}. Stop."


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
