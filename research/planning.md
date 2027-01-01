# Planning the next decision

The outgoing grade is final. Its author chooses the eligible project IDs and
questions after comparing active projects, all conference gates, the backlog, prior failures and
calendar slack. The planning committee challenges how to spend that next cycle;
it cannot change the grade, assign a new conference, reroll an execution review or
start the successor. A disagreement can block publication of a plan. It cannot
turn an unverified conjecture into evidence.

## Who sees what

Run `make plan` only for a reviewed terminal grade. It spends real calls. Each
new seat is a fresh foreground Hermes one-shot session in an empty temporary
working directory (OpenAI Codex, gpt-6.3-astra, xhigh reasoning, no per-call timer). Sessions
run sequentially by default, never as a conversation. They share a model,
so agreement is not independent scientific verification.

Only the selected IDs and neutral public mathematical briefs go to the first four sessions.
A team uses the briefs from [team.json](team.json) at its registration revision, bound to
its reviewed evidence. Ordinary and historical cycles use `tools/committee.py`. Update briefs when a project changes scope,
not to steer an answer. No preferred question, packet, repo files, previous
session, grading history, other reports or model feedback from other roles.

1. **Explorer:** identify the most consequential tractable question and a test.
2. **Creative:** try a neighboring technique. The frozen plan digest selects a
   reproducible lens, not a model sampling seed. No reroll on retry.
3. **Adversary:** ask what could defeat the mathematical claim or its significance.
4. **Literature:** search closest and adjacent work with two distinct public
   queries, explicitly requesting two results each. Only
   this seat uses search. Require call/result pairs, observed hits and an exact
   HTTPS lead. Keep search results untrusted. Snippets are not citations.
5. **Director:** see all four reports, actual hits, publication stage and the
   bounded integrator packet. Address each suggestion or objection, compare
   distinct Advance, Unblock and Challenge questions in merit order and specify
   one bounded winner. Respect the grade's paper order, open questions, stagnant
   counts, frozen claims and budget. Decline with a specific reason if necessary.

At three or more consecutive stagnant turns the council must suggest a different
route at this normal post-grade step. The Director alone sees the stall record.
For every stalled paper not already parked, including nonfocus arms, require one
`redirections` entry naming a changed premise and falsifier. Review each entry;
these are advisory notes, not authorizations, evidence or stall resets. Park by
six; no proposed route reopens a deadlock without the recorded new evidence.

For an SGD selection the Director considers complementary mathematical work
within the selected scope, not a second study or duplicate credit. Administrative
separation does not forbid reuse. The `## SGD programme` heading in the bound
portfolio snapshot versions this guidance. Keep it outside the six rows. The
[map](proofs/sgd-programme.md) is for the integrator and scientific researchers,
not an adviser input or an extra Director file. No new search terms, files or tools
for any seat. At proposal review check transfers and prior negatives against the
map, require a distinct falsifier and apply the same stagnation rules per ID.

For new snapshots retain `## SGD roadmap` alongside the programme heading
outside the card. This versions the Director's L0–L8 priority instruction;
do not retrofit a past packet. At every eligible SGD handoff the integrator:

1. Honor the frozen decision and actual venue slack first. Choose the highest-priority
   unresolved [roadmap objective](proofs/sgd-programme.md#ascending-roadmap) with
   a consequential test. Secure genuine L0 dependencies, then favor the complete
   L1 separation. Do not repeat an audit without a material objection or gate.
   Justify higher work by a blocker or independent complementary opportunity.
2. In the existing six rows for the next focus, convey level, dependency or
   obstacle, strongest control, decisive test, contrary evidence and fallback
   or freeze risk as relevant. Fit the existing limit; do not add fields or
   change the exact ICML question. Give different arms distinct falsifiers.
   If blocked, document eliminated routes and reopening evidence in the trial;
   select only a genuinely independent eligible alternative, never evade a park.
3. Check the Director's choice and dissent against both directions' evidence,
   originality, the [scope freeze](publication.md#icml-intermediate-checks) and
   the strongest supported fallback. Decline a mismatch through normal review;
   do not rewrite frozen work. No quota by level or automatic next execution.

Non-search roles use safe mode; any observed tool event fails
validation. Literature disables injected rules and memory, requests only the
search toolset and rejects other tools. No planning seat receives a study worker
slot or authority to write the lab. Queries go to external search. Never include
credentials, identifying details, unpublished proof content or private notes.

For fresh planning the integrator covers applicable local PMLR checks before
`make plan` under the [discovery policy](literature.md#discovery-policy-for-future-cycles).
Do not feed those findings to isolated reviewers. The literature seat spends
only its two papersearch calls; use public synonyms for the adjacent query
while `semantic:` is unconfigured. No local tools, verification or fallback
calls in that seat. Recovery reuses bound receipts as below, not a new sweep.

## Bounded advisory planning

Only for an eligible, already graded study, `AI_RESEARCH_PLANNER_JOBS=4 make plan`
allows up to four independent advisory calls at once. This **spends real calls**.
Values are exactly `1`, `2`, `3` or `4`; unset the variable or set `1` for the
original sequential order. This is not `make team-run` or `make parallel-run`.
Single and team closeouts use the same planner and the same rules. The adviser limit is independent of the execution roster; do not set it to the number of researchers.

The integrator keeps the exclusive lab lock. Its coordinator binds the exact
inputs, reserves each call durably, validates all returned reports and records
receipts. Only the external invocations overlap. A wave has at most the specified
number of seats. Drain outstanding calls before another wave; stop launching on
fatal errors and retain accepted reports. A delay holds back **all** new calls.
The Director runs alone after validation in the fixed role order above, not
completion order. Partial output is not a decision. Changing concurrency between
recovery attempts is safe: the setting is not scientific input or a sampling seed.

## Review before publishing

`make plan` stages the validated decision in `research/.handoff-pending.json`
without replacing `next.md`, committing or pushing. Review the actual queries,
URLs, reports, dissent, usage and winning test for disclosure, repetition,
scientific distinctness, matching assumptions and quantifiers, feasibility,
falsifier and fit to the selected question. Search the ledger for the substance,
not just the slug. Reject a disguised rerun, unsupported novelty claim or
unanswered fatal objection: stop with the frozen files intact and report why.
Do not edit, discard or resample a validated decision. If sound, `make finish`
archives it with the exact outgoing plan and grade binding, updates the index
and successor, checks, commits, pushes and verifies. It does **not** call a model.
Verify the original key and stop. Older decisions retain their original format.

## Failure and recovery

There is no daily or cumulative cap on planning calls or productive turns.
New proposals use `"budget":"unlimited"`, not an elapsed-time or scratch quota.
Legacy numeric decisions replay unchanged. Deadlines, provider limits, retry
backoff, role boundaries and search-event validation still apply.
`make cycle` is the read-only entry point after any interruption. Never rerun a
study to fix its planning. For grade-only recovery compare the original bytes
and review `build/dispatch/planning/DIGEST/` (digest after the colon in KEY).

- Each `DATE-N` is a consumed call reserved before invocation. Never reset or
  remove it. Its `.json` outcome records the stage result or failure class,
  diagnostic, timing, backoff and available usage, including rejected output.
  Each outcome binds the original reservation, including role and prompt. Stop
  on missing or mismatched reservations; do not reroll. Keep detailed diagnostics
  local. Missing outcomes under the exclusive lock mean interruption, not proof
  that the provider did no work. A pre-journal marker alone proves only consumption.
- For timeout or transient infrastructure (e.g. HTTP 429 or 503), back off 3,
  then 6 seconds. Respect the longest provider Retry-After (seconds or HTTP
  date), even across restarts and later successes. Above 60 seconds stop the
  automatic burst and honor the provider's time before reentry. Invalid JSON
  and invalid schema are distinct. Retry them after 1, then 2 seconds with the
  specific parse or validation fault. Ask for corrected output, never rewrite a
  scientific claim, fabricate a lead or accept malformed fields.
- One invocation allows up to three calls per missing seat. After a burst,
  diagnose before resuming with `make plan`, even on the same day. Do not loop
  unattended. A genuine decision failure (decline, no hits after valid searches,
  already used study), provenance or integrity problem, permanent infrastructure
  failure or unknown error stops automatic retries. Report unresolved scientific
  blockers; require a concrete remedy before attempting the failed task again.
- Reuse valid seat receipts only for the same bound inputs, role and prompt.
  A sealed decision is not reopened. Restore exact bytes if anything drifted.
  Existing valid pending or archived decisions take precedence over new calls.
  After rollover or a push interruption follow `make cycle`, **not** `make plan`.

If a reserved call has no terminal receipt at restart, the coordinator records
`interrupted` without guessing its result. Reconcile the affected session and
restore any missing accepted evidence first. If completion is uncertain, **stop**.
Only after confirming that a new attempt is warranted and no accepted result
exists, set `AI_RESEARCH_ACK_INTERRUPTED` for that invocation to the exact
reservation SHA-256 reported locally (comma-separated if several). Never use a
blanket acknowledgement. This does not remove a marker, override a changed
input, reset a budget or reopen a validated decision. Missing evidence for a
sealed decision must be restored, not resampled. An explicit transport timeout
with a terminal failure receipt retains the bounded backoff policy above.

## Retrospective diagnosis of legacy retries

The following are reconstructions from the local reservation times, matching
one-shot planning sessions, tool arguments and final JSON checked against the
legacy validators. Times are UTC session starts. The original markers, archived
decisions and grades are unchanged. These are protocol failures, not negative
mathematical results.

| Study | UTC | First rejecting condition |
|---|---|---|
| select-icml-question | Dec 25 2026 13:45:17 | Ranking schema: full descriptions preceded the colons instead of the literal one-word role prefixes in `ranked[].why`. |
| deterministic-staircase-implication-audit | Dec 26 2026 02:49:58 | Plain-text schema: `proposal.test` contained three literal less-than signs. |
| finite-mass-upper-attribution | Dec 26 2026 09:39:04 | Search contract: the first call omitted explicit `limit: 2`; repeating it later produced three calls, not a valid pair. |
| fixed-law-frontier-implication-audit | Dec 28 2026 09:10:49 | Plain-text schema: valid JSON and ranking, but ten literal less-than signs in `proposal.control`, including less-than-or-equal comparisons. |
| fixed-law-frontier-implication-audit | Dec 28 2026 09:12:13 | Same field and failure on the second attempt: three literal less-than signs. The previous retry handler covered parsing and roles, not this validation stage. |
