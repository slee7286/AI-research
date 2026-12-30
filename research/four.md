# One autonomous four-paper cycle

Choose **one** entry point from the repository root:

- Already in Hermes: paste the output of `make four-prompt` into that session. It is the integrator. No other sessions to open or prompts to relay.
- In a shell: `make four-auto` starts a foreground Hermes integrator and verifies the original key after it returns. Keep the terminal open. This authorizes real model calls, Git commits and pushes. Do not invoke it from an integrator.
- Inspect only: `make four-cycle`. The separate `make parallel` workbench is for unpublished candidates, not this workflow. Do not run both on the same key.

This is an explicit exception to the single-decision and execution-worker counts in [agent-lab.md](agent-lab.md), not to any evidence, disclosure, recovery, calendar or resource rule. One integrator checks four separate decisions. Only the integrator edits canonical files, grades and publishes. The following steps are for that agent, **not** manual steps for the owner.

## 1. Intake and recovery

Start with `make cycle`, then `make four-cycle`. Keep the literal `SLUG:DIGEST` key throughout, including after rollover. Below, replace `$KEY` and `$REVIEWED` with their actual values. Read the operating procedure, portfolio, calendar, ICML backlog, full frozen plan, prior results and reopening conditions. Inspect the most recent `four.arms` in the archived results for each paper's unstarted question. Check the live public origin and outgoing disclosure before every push. Require the reviewed tooling already committed and synced on main. Never sweep unrelated work into a study.

- **RECOVER push or rollover:** do only the printed recovery. Verify and stop. For a four-paper rollover run `make four-verify KEY="$KEY"` with the old key after closing. Do not use the visible replacement as intake.
- **Ordinary RESUME or grade:** complete just that original study using the ordinary procedure and stop. Do not expand its scope.
- **Four-paper RESUME:** inspect the original registration, worker state, raw evidence and applicable resource policy. Continue the first incomplete step below. Only `four-run` with the original unconsumed local reservation can launch after registration push recovery. Never manufacture a reservation, clear a batch, reroll a worker or resample a decision. A live job, missing receipt or lost local evidence requires reconciliation, not another launch. A confirmed failure can be recorded as blocked or parked. On a four-paper **RECOVER grade**, skip to planning and reuse validated work.
- **TRIAGE:** proceed only if all four are eligible. Resolve parked tracks, outstanding stall reviews, candidate rounds or other conflicts first; do not silently substitute another paper. On error return to `make cycle`. Recovery counts as the cycle.

## 2. Register before measuring

Run `make check` and `python3 -m research.tools.study preflight "$KEY" --json`. Save the keyed report locally. Compare Advance, Unblock and Challenge for **each** paper. Keep the full frozen control, test, resource limits and exclusions binding for its listed paper(s). For each other paper choose the highest-value unresolved decision that affects a specific manuscript claim or deadline. Use the actual ICML direction even if this key originally named another track. Reserve the single shared blind challenge slot if appropriate. The four execution workers are not blind reviewers.

Prepare the [trial](examples/trial.md) at `research/experiments/SLUG.md`, link it as `[SLUG](SLUG.md)` in `research/experiments/README.md` and review the diff. Include a single `Original key: SLUG:DIGEST` line, the exact marker below, rationale, contrary explanations, assumptions, independent checks, resource policy and scientific stops. Repeat the illustrated arm block **once per ID**: `last-iterate-sgd`, `colt`, `icalp`, `uai`. Use one nonempty line per field, distinct questions and distinguishable outcomes. End the file with exactly `## Outcomes` and a newline; do not append results yet.

```text
<!-- four-paper:v1 -->

## Arm: last-iterate-sgd
Question: Dn: [precise question and target manuscript passage]?
Control: [fixed comparison and assumptions]
Test: [decisive test, contrary case and independent check]
Pass: [observable condition]
Fail: [incompatible observation]
Stop: [inconclusive condition, deadline and limits]

## Outcomes
```

Before dispatch, check required inputs, provider access, time and disk. For local-only comparisons, stage only authorized, non-sensitive primary PDFs directly under ignored `data/four/ID/` (up to 100 MB per paper). Never populate from private directories or fetch a new source in violation of the frozen protocol. Record edition and checksums. A missing primary is a limitation, not permission to substitute snippets. Each researcher gets its own tracked manuscript, shared records, its staged PDFs under `data/sources/` and a copy of the literature index if present. Working directories prevent accidental collisions, **not** hostile access; use trusted sessions only.

Run **`make four-run KEY="$KEY"`** instead of calling `checkpoint register` yourself. This commits, pushes and verifies the registration before dispatch. Four independent `openai-codex` Hermes clients use the lab's full model with xhigh reasoning and no turn ceiling. Keep the operation in the foreground without an explicit terminal timeout, polling or a second launcher. Use local CPU. Provider usage accrues separately per session.

New plans use this exact line, with no elapsed-time, token or scratch quota:

```text
**Budget:** unlimited while making verifiable progress. Local CPU only; no paid compute.
```

Legacy numeric plans retain their deadline. Only evidence review of an unamended legacy registration can accept a frozen plan without a `Budget` row, and only if the manifest records 30 minutes. New launches require an explicit budget.

For the owner-approved unlaunched transition only, insert the exact `AMENDMENT` from `tools/resources.py` after the marker and blank line, followed by a blank line. Launch checks the key and digest of the complete original draft after removing that paragraph. Never edit `next.md`, change scientific criteria or amend a registered trial.

Stop the current route after **3 consecutive stagnant reasoning turns** including carried turns, not tool calls. Report the last checkable change and obstacle. The integrator follows the [fresh-context rule](agent-lab.md#fresh-context-review), parks at deadlock or by six, and asks the council for new directions at normal post-grade planning. No early planner calls, extra studies or resets for advice.

If workspace preparation fails before any launch, resume only with the original unused reservation and no published batch. If a client cannot start, keep its failed receipt and review the other arms. Never relaunch to fill a gap. Preserve raw event files exactly, including partial streams: review checks them against the receipts. A missing receipt or altered evidence requires reconciliation.

## 3. Check and integrate

Run `make four-review KEY="$KEY"`. Under `build/four/DIGEST/ID/` inspect `brief.txt`, `receipt.json`, `work/out/plan.md`, `work/out/report.md`, supporting files and relevant stream events. Keep raw streams and diagnostics local. Validate all four, including failed attempts. A candidate only means that the worker read the required inputs, froze a plan before investigations, wrote the required sections and finished with a matching receipt. That does not validate its science.

Reconstruct the critical argument for each arm independently from premises or primary sources. Try the strongest objection, verify citations twice, check scope, counterexamples, proof maturity, controls and costs. Record unresolved steps and corrections. Do not execute untrusted output, pool evidence or turn an incomplete attempt into a pass. No additional measurement after the stop. Append one `## Review: ID` section per arm below `## Outcomes` without changing the registration. Include the checks, contrary attempts, limits, costs, AI use, manuscript consequences and the five ICML handoff answers.

Update the ledger, all portfolio rows and claim maps, appropriate manuscripts and attribution. If evidence warrants no change, explain why. Checkpoint reviewed milestones via `python3 -m research.tools.checkpoint save "$KEY" "Short subject" PATH ...` with explicit paths. The final evidence checkpoint must include changes since registration to the trial, ledger and `research/README.md`. Point its decision context at the strongest eligible follow-up after comparing slack and reversals across the four. Update the ICML backlog, preserving all previous rows. Append **one** keyed cycle-log row for the actual ICML direction (not deferred in this mode). Keep the new backlog change uncommitted until closeout.

## 4. Grade separately, plan once, verify and stop

Write local `build/four/DIGEST/grade.json` with exactly these keys:

- `reviewed`: the evidence digest printed by `four-review` after inspecting that exact evidence. This is **not** the committee digest.
- `focus`: one eligible paper ID for the planning committee.
- `arms`: an object keyed by all four IDs. Each value contains:
  - `grade`: the ordinary [grade fields](agent-lab.md#grade-rotate-once-stop) except plan identity and portfolio routing. Include `verdict`, `finding`, `evidence_level`, `independent_check`, `evidence`, `limitation`, `reversal`, `ai_use`, `paper_delta`, `cost`, plus the normal evidence-specific fields, including maturity for proofs and counterexamples. A failed or timed-out worker permits only `blocked` or `park` with level `none`. A blocked grade needs `blocked_on` and `reopen`.
  - `stalled_turns`: cumulative consecutive stagnant turns for this manuscript. Include `no_change` with a concrete reason if no manuscript file changed.
  - `next`: one **unstarted** proposal with nonempty plain-text `question`, `control`, `test`, `pass`, `fail`, `stop`. Each question must be distinct, end in `?` and fit 320 UTF-8 bytes. The ICML question must match the backlog's `Dn: question?` exactly even if another paper is selected. For a deadlock replace `next` with `deadlock` naming the reopening trigger; use `Next ICML: hold` if applicable. Never select a deadlocked focus.

1. `make four-preview KEY="$KEY"` validates the draft and prints the planning context without grading or calling a model. Review the exact packet, public diff and evidence. `make four-grade KEY="$KEY"` writes the canonical result once. `four.arms` holds all four grades and follow-ups. The legacy top-level verdict covers only the first originally frozen paper, not a vote or a portfolio result.
2. Run `make plan` and follow [planning recovery](planning.md). Independently review the reports, director, sources, dissent and selected proposal. Check that each required redirection changes the failed premise and has a real falsifier. Stop on a scientific blocker. Run `make four-cycle` for the digest of the staged decision; do not confuse it with the worker evidence digest.
3. `make four-finish KEY="$KEY" REVIEWED="$REVIEWED"` binds review to that decision, closes the archive, commits, pushes and verifies. `make four-verify KEY="$KEY"` repeats the checks without launching agents. Read back the exact archive, index, result, backlog and replacement. Check `git status -sb -uall` and the live origin/main tip. Report each verdict, manuscript impact, limitations, reversals and outstanding human gates. **Stop.** There is one active next proposal. Do not register, test or dispatch it or any other follow-up.
