# Next decision: Review a discrete slow-convergence proof

<!-- study: discrete-slow-descent-attribution -->

**Proposed, not run.** Leave this for the next cycle.

**Last result (pass):** Credit Zhou et al. for maximal control near minimizers. Their late-start display is stronger than an endpoint bound, but not the projected sublevel claim. Reset the comparator and combine errors after entry to recover the exact excursion bound without a diameter. A fixed-diameter split can lose summability. Keep the shorter stopped square; no new rate or priority claim.

**Papers:** last-iterate-sgd

- last-iterate-sgd: D1: Does a distinct discrete slow-convergence proof already give the finite target-energy obstruction on the square, with one fixed convex objective per variable-step schedule and infinite normalized limsup?

## One bounded goal

**Control:** ICML D1 finite-energy attribution only. For every positive finite nondecreasing sequence L_n with L_n divided by n eventually nonincreasing to zero and divergent sum of 1 divided by n L_n, set B_n to the fourth root of L_n divided by n. For every deterministic horizon-free sequence of finite nonnegative a_n with finite sum of the squares of a_n divided by B_n and infinite sum of a_n, the target is existence, after fixing the whole schedule but before play, of one globally convex 1-Lipschitz loss on the plane and a fixed deterministic supporting-slope rule of norm at most one. From (1,0), subtract a_n times that slope and project in Euclidean distance onto the unit square. For every positive multiplier and every starting index there must be a later iterate whose actual objective gap above the square minimum exceeds that multiplier times B_n. No horizon-dependent loss, averaging, distance surrogate or stochastic oracle. The closest recorded comparison is the short deduction at B_n using Hardy, the Siegel and Wojtowytsch flow and the OPW clock, not direct discrete coverage or an enlarged-scale energy split.

**Test:** Minutes 0 to 5: Verify the lead and locate one distinct accessible primary discrete slow-descent proof through its citations or a local primary copy. Exclude previously audited proofs and blocked journal access. Minutes 5 to 12: Record version, page, theorem and strongest proof display; transcribe the order of schedule, objective, tolerance and time choices, the update and any step restrictions. Minutes 12 to 21: Substitute the control schedule into that display. Identify the decisive estimate preserving an objective lower bound at unbounded indices for a single loss, not just a continuous trajectory. Trace how the proof handles zero steps, arbitrarily large finite prefixes, projection and sparse late indices. Mark the first inference not supplied by the source, including any passage from a bounded normalized residual to infinite limsup. Minutes 21 to 27: Independently check the proposed transfer by writing the exact scalar projected recurrence if the construction is one-dimensional, verifying its plane extension, supporting slopes and constrained minimum, and testing the largest permitted early displacement against the claimed residual. For a genuinely two-dimensional construction check the projected update directly. Reverse the quantifier transcription against the cited display and verify that no multiplier changes the loss. Minutes 27 to 30: Record direct coverage, a precisely located added inference, or unknown, with citations and the resulting attribution wording. Local CPU only, at most 5 GB scratch. Freeze evidence Jan 5 and dependencies Jan 10; reserve Jan 12 for the anonymous draft and artifact inventory without displacing COLT, verify profile activation and completeness before the Jan 14 23:59 AoE title, abstract and authors lock, then reserve Jan 17 for proof audit and Jan 20 for anonymous manuscript and artifact handoff ahead of Jan 22 AoE. No post-lock claim pivot, submission or release.

**Budget:** 30 min total, local only, 5 GB scratch, CPU by default. Use the registered resource limits. Stop if any step requires more.

**Pass:** Classify direct coverage only if a distinct primary proof supplies every control quantifier and the exact discrete objective estimate, with a cited display and independent recurrence check. Credit that source and remove any standalone novelty implication for this branch. If a complete transfer instead needs a demonstrable additional inference, record its first exact location and credit the source for the narrower input only. Neither outcome establishes priority or settles another branch.

**Fail:** An exact admissible update contradicting the source-to-target residual estimate, or an explicit dependence of the required loss on the multiplier or horizon with no uniform construction in the inspected proof, defeats that proposed direct transfer. Record the offending display and witness or quantifier mismatch, retain the narrower comparison and leave the D1 target itself unchanged. A failed derivation is not a counterexample.

**Stop:** Stop as inconclusive if no distinct relevant primary proof is accessible after discovery, the decisive display cannot be verified, or the fixed-instance transfer remains unresolved at 30 minutes. Do not infer novelty from absence, rerun the prior audits or substitute simulations. After two blocks on the same fact require a new source or instrument; at three stagnant turns consider only a materially different route, and on DEADLOCK switch within the four papers under the next authorized selection.

## Why this task, not the alternatives?

1. **Review a discrete slow-convergence proof** — Unblock: Does a distinct primary discrete descent proof already imply the finite target-energy obstruction for every admissible schedule with one fixed objective? First because direct coverage changes the attribution of D1 before evidence freeze. Cost 30 minutes. The strongest contrary fact is that a short deduction from the previously examined flow and clock arguments is already recorded, so another indirect derivation alone adds little.
1. **Test a discrete crossing obstruction** — Challenge: Can a legal large early step erase the positive residual required by a candidate discrete lower-bound construction? Second because an exact crossing can invalidate a proposed transfer and narrow the attribution claim. Cost 12 minutes. The strongest contrary fact is that the objective may depend on the entire schedule, so defeating one predetermined loss does not defeat the target.
1. **Derive a schedule-dependent barrier** — Advance: Can one fixed convex slope profile preserve prescribed positive residuals at infinitely many sparse clock times despite zero steps and early overshoots? Third because such a lemma could supply a missing discrete inference, but the packet already records a standalone argument and no specific defect in it. Cost 25 minutes. Without a distinct source identifying a gap, this risks duplicating prior work rather than resolving attribution.

## Independent planning advice (not evidence)

- **Explorer:** Defer. Power laws and a pair of examples do not address every finite target-energy schedule or the fixed-objective quantifier. The shock half belongs to a different branch.

- **Creative:** Defer. The workload proposal revisits upper excursions rather than deterministic slow descent. The outgoing grade already distinguishes maximal control near minimizers from stopped sublevel control.

- **Adversary:** The proposed recurring shocks require divergent squared steps, whereas B_n tends to zero and finite target energy implies summable squared steps. The relevant objection is instead whether discrete updates can destroy a slow residual in one step or whether prior work already handles that problem.

- **Literature:** Use the proposed record only as an unverified bibliographic entry point. A matching upper exponent is not the comparison. Inspect a distinct primary discrete lower-bound proof, including estimates stronger than its theorem, for schedule dependence, fixed-instance scope and actual last objective gaps. Do not reopen the previously examined upper bounds, flow or clock audits.

**Search lead, not verified evidence:** <https://arxiv.org/html/2611.24151v1> — Verify the record's identity and inspect its references for a primary proof of arbitrarily slow discrete convex gradient or subgradient descent. If the record is an already audited source, use only its bibliography to locate a distinct proof. Neither the search label nor the reported exponent establishes relevance. If no distinct relevant proof is accessible, leave coverage unknown.

Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: save `research/experiments/discrete-slow-descent-attribution-result.json`, review `make plan`, then run `make finish`. History: `research/experiments/archive/README.md`.
