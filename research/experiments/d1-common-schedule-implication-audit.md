# Decision: is the no-common-schedule consequence already supplied by a prior proof?

Original key: d1-common-schedule-implication-audit:e9ef356304b1667745dc1dd53e7640b2ae94656a4681802ef456bc630b034d57

## Before evidence · 30 December 2026 UTC

**ICML · last-iterate-sgd · D1 · review.** [Decision](archive/colt-pooled-posterior-variation/decision.json) · [backlog](../icml-backlog.md) · [calendar](../publication.md). At `5cd4a0d23f8c557e6abc9b6f655ae67d882b5e24`, the [schedule separation](../proofs/universal-schedule.md) and [preferred square proof](../paper/last-iterate-sgd/square-proof.md) are written level 2. The [matrix](../paper/last-iterate-sgd/attribution.md) treats this as a short consequence, not a stand-alone mechanism. [Last change](square-proof-dependency-cut-result.json): the direct proof keeps both claims without enlargement. Zero stagnant turns. Keep the claim fixed; assess prior implication, not its truth by a new experiment.

1. **Review simultaneous rate implications** — Unblock: Does an unscreened primary theorem or its proof already imply the D1 no-common-schedule consequence under the exact oracle and quantifier order? This directly addresses the strongest reviewer objection before the ICML evidence freeze. The contrary evidence is that the consequence is already a short synthesis, so even indirect coverage could substantially reduce its independent credit. First by impact and discrimination; cost 30 minutes.

2. **Test weighted prefix necessity** — Challenge: Can an existing weighted prefix criterion eliminate every deterministic schedule without constructing a second attainable profile? A valid implication would narrow the claimed contribution. Finite pilot mass alone does not force slow normalized prefixes, and the previous proof already changes weights. Second because reopening this issue requires a genuinely different primary criterion, not another divergence argument. Cost 20 minutes.

3. **Derive a simultaneous obstruction lemma** — Advance: Can the schedule obstruction be isolated as an abstract implication of the two deterministic square claims with explicit profile dependence? This could clarify what remains original after attribution. The strongest contrary fact is that the joint proof cut already supplies a short synthesis, so further abstraction may add no scientific content. Third because it cannot resolve priority and risks duplicating completed work. Cost 15 minutes.

**Select rank 1.** Attribution could change the abstract. A fresh prefix lemma alone would not determine earlier coverage, and single-schedule shocks would repeat work. The rival explanation is that a proof of sufficient convergence already contains a necessary estimate which, jointly with the square inputs, forces a fixed bad instance for each sequence. Trace the actual proof, not the direction suggested by its title. If overlap is complete, change credit even if the mathematical implication passes. Only a precise noncoverage result may count as a successful comparison, not an empty search.

### Claim and control

ICML D1 on the unit square with Euclidean projection, initial point (1,0) at index one, a globally convex one-Lipschitz loss on the plane, and an oracle whose conditional mean given pre-response history is a global subgradient at the current iterate and whose raw conditional second moment is at most two. Profiles L_n are positive, finite and nondecreasing, with L_n divided by n eventually nonincreasing to zero; B_n is the fourth root of L_n divided by n, with the quotient inside the root. Attainability means the sum of one divided by n times L_n, with the product in the denominator, is finite. Pin the supplied profile-specific control: for each attainable profile the steps one divided by the product n B_n give a last objective gap little-o of B_n almost surely per instance. Compare the closest actual primary statement and proof against this control and the proposed simultaneous obstruction, not against a generic power rate.

For every deterministic sequence of finite nonnegative steps, the target obstruction selects a finite-mass profile and one fixed instance before draws. Require infinite normalized limsup almost surely on that instance. Check last objective gaps above the square minimum, not squared distance, gradient residual or a selected output. Compare a primary proof against the exact substitution and again from its final event backwards. No new rate or priority claim.

### Frozen test and stops

Minutes 0 to 4: Check the screening record and primary lead for an unscreened theorem or proof addressing simultaneous rates or necessary weighted prefix conditions. Exclude previously screened OPW power comparisons.

Minutes 4 to 10: Read the relevant theorem, definitions and proof, following at most one directly cited primary necessity result. Pin exact pages, theorem identifiers, schedule restrictions, probability mode and oracle assumptions.

Minutes 10 to 18: Attempt an explicit substitution for the D1 target: for every deterministic sequence of finite nonnegative steps, there exist an attainable profile and one admissible instance, both fixed before the draws, such that the limsup of the last objective gap divided by B_n is infinite almost surely. Check zero steps, irregular schedules, the prescribed starting point and projection, global loss extension, and raw rather than centered conditional moments.

Minutes 18 to 24: Test joint implication with the supplied square claims. Identify the first inference not furnished by the source, particularly whether changing the weight, selecting sparse times, constructing a second attainable profile or fixing one translated-slope loss remains necessary. Do not infer slow prefixes from finite pilot mass.

Minutes 24 to 28: Independently reconstruct the quantifier order from the primary proof without relying on the theorem summary. Reject horizon-dependent instances, schedule-dependent failure of a single estimate, positive finite limsup and merely positive-probability failure as substitutes.

Minutes 28 to 30: Record a source-to-claim credit table and unresolved dependencies. Use local CPU only and at most 5 GB scratch. Preserve the January 5 evidence freeze, January 10 dependency and proof audit, January 12 anonymous artifact and manuscript draft, January 14 title, abstract, author and profile readiness lock, and January 22 ICML paper deadline, all AoE. Protect the other manuscripts' evidence gates; do not pivot claims after lock or submit anything.

- Pass: A checkable primary-source comparison identifies either an exact direct implication, a complete joint implication with every added inference identified, or a precise noncoverage boundary supported by the relevant proof and an independently checked quantifier map. Attribute direct coverage to prior work, credit only the additional steps in a joint implication, or retain D1 as a candidate with explicitly bounded literature clearance. No outcome alone establishes novelty.
- Fail: An aligned earlier proof that yields the full infinite almost-sure normalized limsup on one fixed admissible instance per arbitrary schedule falsifies independent credit for that consequence. Remove the corresponding originality claim and reassess the remaining D1 contribution before the evidence freeze. A failed substitution alone does not falsify D1 or establish originality.
- Stop: Stop at 30 minutes, two primary texts, or the first unavailable indispensable proof, whichever comes first. Block as inconclusive if no genuinely unscreened relevant source is accessible, the source's quantifiers cannot be recovered, or a necessary bridge cannot be verified. Do not repeat a twice-blocked fact without a new source or instrument, rerun power comparisons, or substitute another shock example. A deadlock requires a later authorized switch within the four manuscripts, not a renamed retry.

[Lead](https://proceedings.mlr.press/v178/liu22d/liu22d.pdf). Check the primary text for simultaneous schedule statements, necessary weighted prefix conditions and proof-level implications rather than matching rate exponents. Verify its identity and prior screening status first. If it supplies only sufficient convergence conditions, record that limitation and inspect at most one directly cited primary necessity result. Do not infer priority from absence. Check the [earlier search register](attainable-envelope-priority-crosswalk-sources.json) and grade history for theorem-level duplication. One primary work plus at most one directly cited primary necessity result. Do not spend that slot on a restatement or an uncited alternative. Log the identity, editions, public terms, hits, exclusions, checks and failed access in `d1-common-schedule-implication-audit-sources.json` when collected. Use local FTS (four per query) then web discovery (five each) for currency and overlap only. Check decisive PDF pages twice, raw and layout; no transfer of locators across editions. Search terms in order:

- `"almost sure" AND "gradient"`
- `"step sizes" AND "lower bounds"`
- `"Liu" "almost sure" gradient descent necessary conditions stepsizes COLT 2022 last iterate convergence rates`
- `stochastic gradient descent almost sure rates necessary weighted stepsizes last iterate universal schedules 2026`

One integrator, no parallel study. Stop by 30 minutes including failures; advance when a step is settled. CPU, 5 GB scratch. Reserve one seeded blind pass at three stagnant turns if eligible, not for access; switch within the four at deadlock or six. Record the comparison and reverse check in `proofs/common-schedule-credit.md`; keep manuscript and matrix together on any credit change. No submission.

**Timing.** ICML has least slack before Jan 5 and Jan 14. Keep the Dec 31 profile and contribution check separate. [COLT](colt-pooled-posterior-variation.md) now has a written pooled separation; protect attribution and significance before Jan 12. ICALP A and UAI have baseline comparisons, not distinct contributions yet. Protect the Jan 21 and Feb 4 evidence checks. No extra arms.

## Evidence · primary screen

[Inputs and exclusions](d1-common-schedule-implication-audit-sources.json) · [proof-level quantifier map](../proofs/common-schedule-credit.md). The PMLR hit was open, not previously ruled out: general convexity is in §4.2. The proof supplies a sufficient power regime; its cited lower bound changes coin bias with tolerance and controls expected error. Two works exhausted. Neither statement matches. Zero stagnant turns; the proof machinery, not the theorem titles, determines what credit survives.
