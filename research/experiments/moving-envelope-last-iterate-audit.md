# Decision: Does the moving-envelope proof control every last iterate?

Original key: `moving-envelope-last-iterate-audit:cf50b1f92f44080040840d47c62ea8d95d65758522b227c0b27c16c290c70115`

## Before looking at outcomes · 28 December 2026

**ICML D1, last-iterate-sgd.** Diagnose the proof of the finite-mass implication in [Theorem 1, §1](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass), intake revision `ee0837ec4a9e27b36dc7530be385cceb9986d995`, before the Jan 5 evidence freeze. [Backlog](../icml-backlog.md#d1-independent-proof-and-novelty-audit). Last progress: [mixed-law obstruction](mixed-energy-corollary-reconstruction.md), zero stagnant turns. The [attribution audit](finite-mass-upper-attribution.md) and [dyadic proof](dyadic-noiseless-shadow-transfer.md) cannot certify the printed argument. Do not retune the relaxed estimate, rerun credit or test lower bounds. No Lean claim for the full implication.

1. **Unblock, selected, 30 minutes.** Can the movement of the smoothing parameter and of the normalizer be paid for under the printed assumptions? A bad sign, a shift in the charged index or an unjustified conditional step could invalidate the shortest proof even if the rate is true.
2. **Challenge, 15 minutes if selected.** Could rare projected excursions defeat this schedule? A real witness would be decisive; failure of a single-shock test leaves accumulation open. Not a separate arm.
3. **Advance, 30 minutes if selected.** Could a block maximal inequality bypass this question? A fallback does not audit the sentence at stake. Not run.

**Claim and control.** For every positive finite nondecreasing L with L_k/k eventually nonincreasing to zero and finite sum of 1/(k L_k), fix B_k=(L_k/k)^(1/4), a_k=1/(k B_k) before selecting the instance. Euclidean projection onto the unit square from (1,0), globally convex 1-Lipschitz loss, step and iterate known before response, conditional mean a global subgradient and raw conditional second moment at most two. No independence or bounded-noise assumption. On every instance separately the last objective gap divided by B_k must tend to zero almost surely, on one run through all indices. Compare to ordinary projected distance descent under identical assumptions.

**Ordered checks.** One local CPU audit, 5 GB scratch, 30 minutes including failures, stop early on resolution. No simulations. One integrator. No extraction or substitute worker; the shared UTC review slot was consumed by the preceding study. Use only a materially new in-scope route after three stagnant turns; park on practical deadlock or by six, switch only at handoff. Two blocks on one fact require new evidence or instrument.

- 0–4: pin manuscript, indexing and primary OPW v1 lead. Local literature search `"last iterate" AND stochastic` then at most five hits per query below. One primary comparator; check actual statement and proof pages in raw and layout text. Treat other hits as leads; no novelty inference from this search.
  - "last iterate" "almost sure" convex SGD projected subgradient second moment Ou Paudice Wang 2026
  - stochastic approximation almost sure rates convex Moreau envelope variable smoothing last iterate 2026
- 4–9: telescope squared distance to a fixed minimizer. Separate expectation and pathwise summability of the weighted current gap.
- 9–16: reconstruct conditional projected descent with the measurable proximal point for next smoothing. Check the raw-moment remainder and its normalization.
- 16–22: charge smoothing and normalization on the correct side of conditioning. Test constant L and constant B stretches including seams; verify convergence hypotheses and which error is pathwise summable.
- 22–26: identify the limit and transfer to all last gaps on the same trajectory for every reciprocal-integer tolerance.
- 26–30: check the parameter inequality directly at a common competitor and audit shifts against the distance recursion. Record the first discrepancy, if any, and its exact consequence.

**Decision rules.** Pass the printed proof only on a complete checkable chain, including an explicit summable error and all-index conclusion. If a line fails but a same-model correction works, distinguish the repair and require revision and independent audit before freeze. A positive probability of nonzero normalized limsup for this schedule on an explicit admissible target and instance refutes the schedule claim. A false proof line alone does not, and neither implies all schedules fail. Stop inconclusive at a missing printed argument, first indispensable unsupported estimate, uncontrolled drift, mere subsequence guarantee or budget exhaustion. Do not credit a new technique.

**Calendar.** ICML has least slack: Dec 31 profile activation, completeness and contribution check, Jan 5 evidence freeze, Jan 10 proof chain, Jan 12 full draft and inventory, Jan 14 title, abstract and authors lock, Jan 17 independent audit, Jan 20 handoff, Jan 22 paper AoE. Preserve COLT Dec 31 comparison completed, Jan 12 portal and learning check, Jan 19 draft; ICALP Jan 6 comparison recorded, Jan 21 freeze and Feb 1 draft; UAI Jan 12 first comparison, Feb 4 proof and Feb 15 draft. Other tracks deferred this decision, not stalled. No submission or pivot.
