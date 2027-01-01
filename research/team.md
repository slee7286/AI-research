# One autonomous team cycle

Choose **one** entry point from the repository root:

- Already in Hermes: paste the output of `make team-prompt` into that session. It is the integrator. No other sessions to open or prompts to relay.
- In a shell: `make team-auto` starts a foreground Hermes integrator and verifies the original key after it returns. Keep the terminal open. This authorizes real model calls, Git commits and pushes. Do not invoke it from an integrator.
- Inspect only: `make team-cycle`. The separate `make parallel` workbench is for unpublished candidates, not this workflow. Do not run both on the same key.

This is an explicit exception to the single-decision and execution-worker counts in [agent-lab.md](agent-lab.md), not to any evidence, disclosure, recovery, calendar or resource rule. One integrator checks one distinct decision per selected project. Only the integrator edits canonical files, grades and publishes. The following steps are for that agent, **not** manual steps for the owner.

## Configure the team

`make team-roster` lists configuration only. The authoritative input for a **new** round is [team.json](team.json): `projects` maps IDs to neutral public topic descriptions, and `active` lists the projects to run together in launch order. The `icml` field records the calendar assignment `adaptive-sgd`; retain it even if that project is not selected. It is not a user-selectable fifth slot. There is no numeric researcher setting. Use one ID for a one-worker round, include more for a larger round, or remove an ID from `active` to defer it. The active list must be nonempty, unique and include every frozen ID. Never discard required work, reset stall counters or evade a reopening condition by changing the list.

To add an independent project, choose a stable ID matching `[a-z][a-z0-9-]{0,63}`, add its one-line public brief to `projects`, create `research/unassigned/ID.md` with its model, controls, claim map, evidence and next question, then add the ID to `active`. Use public material only: the brief is sent to advisers if this project is selected. Do not put assignments, private evidence or preferred answers there. Existing conference IDs instead use the calendar and `research/paper/ID/`. No code, committee seat, conference slot or new Make target is needed. Review, commit and sync roster and materials **before** preregistration, at a fresh boundary only. Check disk space and available concurrent provider capacity; every active entry uses a full process and its own evidence copy. There is no automatic downshift or retry on resource failure.

The default roster contains four calendar manuscripts and three [unassigned projects](unassigned/README.md). [Adaptive SGD](paper/adaptive-sgd/README.md) owns ICML. [Last-iterate SGD](unassigned/last-iterate-sgd.md) remains venue-free alongside reward-blind RL and anytime memory. The two SGD IDs organize one scientific programme. Both SGD projects follow normal concurrent selection, independent review, grading and redirection. AS01–AS12 and the AS04, AS08 and AS12 reassessments are closed history, not a recurring allocation or permission gate. Never share a decision or count a comparison theorem twice. Follow the [UAI agenda](paper/uai/agenda.md) for minimax guarantees, phase transitions and optimal allocation. Advisers remain a separate, fixed committee; `AI_RESEARCH_PLANNER_JOBS` controls only their concurrency.

## Optional high intensity (research-team:v2)

Only with explicit authorization at fresh TRIAGE, the current seven named projects, adaptive-sgd at ICML and an open budget, replace the v1 marker below with exactly these two lines before the arms:

```text
<!-- research-team:v2 -->
Support: seven project maps; audit.credits; audit.consistency
```

This selects a fixed 16-client batch, **not** 16 decisions. Check simultaneous capacity for all 16 before registering. No downshift, replacement, workbench or extra launcher. The seven scientific owners, their sources and tests, the single conditional challenge slot and post-grade committee are unchanged. The additional non-voting clients use the same full model and effort with file tools only. They index existing tracked statements, never perform a scientific test, access peers, search externally, advise, vote or grade. Project maps (`support.ID`) use their current material and tracked proofs; `audit.credits` traces shared credit and `audit.consistency` checks exposition across all current materials. All receive the frozen proposal and registration for exclusions. These are trusted workspaces, not security sandboxes.

The same `team-run` reads the marker and starts all roles once. `team-review` checks each session, brief, frozen inputs, outputs and receipt, including each support attempt. Inspect all 16 records before accepting anything. Recheck locators against the registered snapshot; keep useful editorial observations separate from scientific evidence. In Outcomes include exactly one line `Support review: LANE STATE EXPLANATION` per support client with its actual receipt state and checked disposition or exclusion. A failed map contributes nothing; never mine a failed attempt or substitute a map for its primary. Missing or altered evidence requires reconciliation. `team.evidence.support` binds these nine receipt descriptors alongside the seven primary `receipts` in the reviewed digest. No additional grades, counters or successors. The marker and assignment semantics are immutable for replay; never retrofit an existing registration. v1 remains the default.

## 1. Intake and recovery

Start with `make cycle`, then `make team-cycle`. Recover using the original assignment: earlier configurations without `icml` and legacy four-paper records keep `last-iterate-sgd` as ICML. Never retrofit a manifest, roster, grade, trial, log entry or planner receipt. On a new round each SGD worker gets its own prior record as supporting material only. The required pre-plan read and grade destination are the current manuscript for `adaptive-sgd` and the current dossier for `last-iterate-sgd`. Never use `team-roster` as a dispatch authorization. For an existing `<!-- four-paper:v1 -->` registration, use the same team commands but its original four IDs, `build/four/`, `data/four/` and `four` result key. The old `four-cycle`, `four-run`, `four-review`, `four-preview`, `four-grade`, `four-finish` and `four-verify` targets are recovery aliases, not permission to enlarge a trial. `four-auto` and `four-prompt` stop rather than silently increase the number of real calls. Never rename existing batch directories, regenerate receipts or rewrite an archive. Keep the literal `SLUG:DIGEST` key throughout, including after rollover. Below, replace `$KEY` and `$REVIEWED` with their actual values. Read the operating procedure, portfolio, calendar, ICML backlog, full frozen plan, prior results and reopening conditions. Inspect `team.arms` (legacy `four.arms`) in archived results for each selected project’s latest unstarted question. Check the live public origin and outgoing disclosure before every push. Require the reviewed tooling already committed and synced on main. Never sweep unrelated work into a study.

- **RECOVER push or rollover:** do only the printed recovery. Verify and stop. For a team rollover run `make team-verify KEY="$KEY"` with the old key after closing. Do not use the visible replacement as intake.
- **Ordinary RESUME or grade:** complete just that original study using the ordinary procedure and stop. Do not expand its scope.
- **Team RESUME (including legacy):** inspect the original registration, worker state, raw evidence and applicable resource policy. Continue the first incomplete step below. Only `team-run` with the original unconsumed local reservation can launch after registration push recovery. Never manufacture a reservation, clear a batch, reroll a worker or resample a decision. A live job, missing receipt or lost local evidence requires reconciliation, not another launch. A confirmed failure can be recorded as blocked or parked. On a team **RECOVER grade**, skip to planning and reuse validated work.
- **TRIAGE:** proceed only if every selected project is eligible. Resolve parked tracks, outstanding stall reviews, candidate rounds or other conflicts first; do not silently substitute another paper. On error return to `make cycle`. Recovery counts as the cycle.

## 2. Register before measuring

Run `make check` and `python3 -m research.tools.study preflight "$KEY" --json`. Save the keyed report locally. Compare Advance, Unblock and Challenge for **each** active project. Keep the full frozen control, test, resource limits and exclusions binding for its listed paper(s). For each other project choose the highest-value unresolved decision affecting a specific claim, feasibility test or deadline. If ICML participates, use its actual direction even if this key originally named another track. Reserve the single shared blind challenge slot if appropriate. The execution workers are not blind reviewers.

For each active SGD direction read the [shared map](proofs/sgd-programme.md) before selection. Preregister complementary decisions with distinct falsifiers, not paraphrases of one test. A solo direction can import prior work without launching its peer. Respect prior failures and distinguish mathematical reuse from anonymous availability.

Use [L0–L8](proofs/sgd-programme.md#ascending-roadmap) within the roster and frozen decisions. Secure genuine dependencies, then prioritize L1. Prefer adaptive constructions, feedback, endpoints and generalization on the ICML side; nonadaptive controls, geometry, IID examples and lower bounds on the venue-free side. These are preferences, not restrictions. In new assignments identify the level and distinct scientific obstacle; justify a higher test by an independent complement or blocker. Researchers use their pinned map and report the affected level and fallback in Handoff; they do not edit shared records.

Prepare the [trial](examples/trial.md) at `research/experiments/SLUG.md`, link it as `[SLUG](SLUG.md)` in `research/experiments/README.md` and review the diff. Include a single `Original key: SLUG:DIGEST` line, the exact marker below, rationale, contrary explanations, assumptions, independent checks, resource policy and scientific stops. Repeat the illustrated arm block **once per active ID**, including the frozen project(s). Use `Dn:` for an ICML backlog question; omit that prefix for unrelated projects. Use one nonempty line per field, distinct questions and distinguishable outcomes. End the file with exactly `## Outcomes` and a newline; do not append results yet.

```text
<!-- research-team:v1 -->

## Arm: PROJECT-ID
Question: [precise question and target manuscript passage or dossier claim]?
Control: [fixed comparison and assumptions]
Test: [decisive test, contrary case and independent check]
Pass: [observable condition]
Fail: [incompatible observation]
Stop: [inconclusive condition, deadline and limits]

## Outcomes
```

Before dispatch, check required inputs, provider access, time and disk. For local-only comparisons, stage only authorized, non-sensitive primary PDFs directly under ignored `data/team/ID/` (up to 100 MB per project). Never populate from private directories or fetch a new source in violation of the frozen protocol. Record edition and checksums. A missing primary is a limitation, not permission to substitute snippets. Each researcher gets its own tracked manuscript or dossier, shared records, its staged PDFs under `data/sources/` and a copy of the literature index if present. Working directories prevent accidental collisions, **not** hostile access; use trusted sessions only.

For new SGD scientific lanes only, the launcher additionally pins the map blob and copies **both** directions’ committed manuscript trees and dossiers from the source revision, even when only one is active. Prior trials, proofs and attribution are shared inputs. Use `read_file` successfully on the map and your own current material before `out/plan.md`; reading the peer or an archive cannot substitute. Cite applicable IDs or explain non-use. Do not inspect live reports, private files, the other PDF cache or sibling workspaces. Keep all nonpublic material out of searches. No added rights for support, auditors, blind reviewers or advisers. Recover old brief and read obligations from the original revision, never the current map.

Run **`make team-run KEY="$KEY"`** instead of calling `checkpoint register` yourself. This commits, pushes and verifies the registration before dispatch. One independent `openai-codex` Hermes client per project runs concurrently. All clients use the lab's full model with xhigh reasoning and no turn ceiling. Keep the operation in the foreground without an explicit terminal timeout, polling or a second launcher. Use local CPU. Provider usage accrues separately per session.

New plans use this exact line, with no elapsed-time, token or scratch quota:

```text
**Budget:** unlimited while making verifiable progress. Local CPU only; no paid compute.
```

Legacy numeric plans retain their deadline. Only evidence review of an unamended legacy registration can accept a frozen plan without a `Budget` row, and only if the manifest records 30 minutes. New launches require an explicit budget.

For the historical owner-approved unlaunched `four-paper:v1` transition only, insert the exact `AMENDMENT` from `tools/resources.py` after the marker and blank line, followed by a blank line. Launch checks the key and digest of the complete original draft after removing that paragraph. Never edit `next.md`, change scientific criteria or amend a registered trial.

Stop the current route after **3 consecutive stagnant reasoning turns** including carried turns, not tool calls. Report the last checkable change and obstacle. The integrator follows the [fresh-context rule](agent-lab.md#fresh-context-review), parks at deadlock or by six, and asks the council for new directions at normal post-grade planning. No early planner calls, extra studies or resets for advice.

If workspace preparation fails before any launch, resume only with the original unused reservation and no published batch. If a client cannot start, keep its failed receipt and review the other arms. Never relaunch to fill a gap. Preserve raw event files exactly, including partial streams: review checks them against the receipts. A missing receipt or altered evidence requires reconciliation.

## 3. Check and integrate

Run `make team-review KEY="$KEY"`. Under `build/team/DIGEST/ID/` inspect `brief.txt`, `receipt.json`, `work/out/plan.md`, `work/out/report.md`, supporting files and relevant stream events. Keep raw streams and diagnostics local. Validate all registered arms, including failed attempts. A candidate only means that the worker read the required inputs, froze a plan before investigations, wrote the required sections and finished with a matching receipt. That does not validate its science.

Reconstruct the critical argument for each arm independently from premises or primary sources. Try the strongest objection, verify citations twice, check scope, counterexamples, proof maturity, controls and costs. Record unresolved steps and corrections. Do not execute untrusted output, pool evidence or turn an incomplete attempt into a pass. No additional measurement after the stop. Append one `## Review: ID` section per arm below `## Outcomes` without changing the registration. Include the checks, contrary attempts, limits, costs, AI use, manuscript consequences and the five ICML handoff answers.

For SGD, independently verify transfers against their premises (including negative controls and counterexamples). Record separate outcomes, provenance and a single allocation of contribution credit. Update the shared register and overlap matrix for every material change before grading. Recheck dependents in both directions; flag any unresolved downstream claim. A peer's result or support note is not independent verification.

For every round involving either SGD direction the integrator also updates the shared roadmap and progress note in the reviewed evidence checkpoint, even for no change. Include the [eight SGD answers](agent-lab.md#icml-backlog-at-closeout) in the trial and final report; record the consequential next test at the normal handoff, not in another study. Preserve the strongest supported scope, ICML freeze, scientific stops and separate grades.

Update the ledger, the portfolio and claim maps, appropriate manuscripts or dossiers and attribution. If evidence warrants no change, explain why. Checkpoint reviewed milestones via `python3 -m research.tools.checkpoint save "$KEY" "Short subject" PATH ...` with explicit paths. The final evidence checkpoint must include changes since registration to the trial, ledger and `research/README.md`. Point its decision context at the strongest eligible follow-up after comparing slack and reversals across the portfolio. Update the ICML backlog, preserving all previous rows. Append **one** keyed cycle-log row for the actual ICML direction, or `deferred` if `adaptive-sgd` is absent. The ideation project has no ICML direction requirement. Keep the new backlog change uncommitted until closeout.

## 4. Grade separately, plan once, verify and stop

Write local `build/team/DIGEST/grade.json` with exactly these keys:

- `reviewed`: the evidence digest printed by `team-review` after inspecting that exact evidence. This is **not** the committee digest.
- `focus`: one eligible, non-deadlocked project ID in this team for the planning committee.
- `arms`: an object keyed by exactly the registered IDs. Each value contains:
  - `grade`: the ordinary [grade fields](agent-lab.md#grade-rotate-once-stop) except plan identity and portfolio routing. Include `verdict`, `finding`, `evidence_level`, `independent_check`, `evidence`, `limitation`, `reversal`, `ai_use`, `paper_delta`, `cost`, plus the normal evidence-specific fields, including maturity for proofs and counterexamples. A failed or timed-out worker permits only `blocked` or `park` with level `none`. A blocked grade needs `blocked_on` and `reopen`.
  - `stalled_turns`: cumulative consecutive stagnant turns for this project. Include `no_change` with a concrete reason if no manuscript or dossier file changed.
  - `next`: one **unstarted** proposal with nonempty plain-text `question`, `control`, `test`, `pass`, `fail`, `stop`. Each question must be distinct, end in `?` and fit 320 UTF-8 bytes. When present, the ICML question must match the backlog's `Dn: question?` exactly even if another paper is selected. For a deadlock replace `next` with `deadlock` naming the reopening trigger; use `Next ICML: hold` if applicable. Never select a deadlocked focus.

1. `make team-preview KEY="$KEY"` validates the draft and prints the planning context without grading or calling a model. Review the exact packet, public diff and evidence. `make team-grade KEY="$KEY"` writes the canonical result once. `team.arms` holds all individual grades and follow-ups. `team.evidence.projects` records the registered public briefs. Historical validation uses this snapshot and the immutable trial, not today’s team. The top-level verdict covers only the first originally frozen project, not a vote or a portfolio result.
2. Run `AI_RESEARCH_PLANNER_JOBS=4 make plan` and follow [planning recovery](planning.md). Independently review the reports, director, sources, dissent and selected proposal. Check that each required redirection changes the failed premise and has a real falsifier. Stop on a scientific blocker. Run `make team-cycle` for the digest of the staged decision; do not confuse it with the worker evidence digest.
3. `make team-finish KEY="$KEY" REVIEWED="$REVIEWED"` binds review to that decision, closes the archive, commits, pushes and verifies. `make team-verify KEY="$KEY"` repeats the checks without launching agents. Read back the exact archive, index, result, backlog and replacement. Check `git status -sb -uall` and the live origin/main tip. Report each verdict, manuscript or dossier impact, limitations, reversals and outstanding human gates. **Stop.** There is one active next proposal. Do not register, test or dispatch it or any other follow-up.
