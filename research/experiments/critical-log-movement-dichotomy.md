# Derive a critical weighted movement lemma

Original key: critical-log-movement-dichotomy:76317d6d48dbd03805cbb848b27e743a0896f6da8bac06f7028b4b22de04baca

## Before looking at outcomes · 25 December 2026

This is the first routed decision after [topic selection](select-icml-question.md). The prior review flagged Ou, Paudice and Wang v1, Appendix E, but did not derive this implication. The Jan 14 ICML abstract needs a supportable result. The sentence at stake is about a deterministic subsequence, not a last-iterate lower bound.

1. Advance (selected, Derive, up to 30 min): is a positive eventual movement floor incompatible with finite normalized energy? A proof clears one deterministic dependency; a countersequence rules out this reduction. Exact certificates can decide it without stochastic experiments.
2. Unblock (20 min alone): does Appendix E already imply this? Read the pinned proof first as a control. This changes attribution but, absent a direct implication, would leave the main dependency open.
3. Challenge (25 min): can a fixed hard instance exploit the movement conclusion? Premature until that conclusion is checked. A failure of one instance would not falsify the parent claim. No oracle work this cycle.

For all sequences of finite real numbers a_k ≥ 0 (k = 1, 2, ...), let L_k = log(e+k), b_k = (L_k/k)^(1/4) and S_n = sum of a_k over 1 ≤ k < n. Test whether sum of (a_k/b_k)² finite implies liminf b_n S_n = 0. Equivalently, for every positive tolerance and every cutoff there is a later positive index with nonnegative product below tolerance. No monotonicity, gap restrictions, horizon or randomness. Main obstruction: occasional very large blocks may defeat a pointwise Cauchy–Schwarz estimate.

- Check the source theorem, hypotheses and Appendix E against the versioned PDF and read the movement argument separately. Start with two local queries (`"last iterate" AND ("almost sure" OR nonsmooth)`, `"Hardy inequality"`), then at most three public searches on the published SGD result and discrete weighted Hardy inequalities. Inspect at most three primary texts in total, no citation chain. Log hits, versions and omissions; make no priority claim from absence.
- Freeze the precise sole target in Lean if the pinned modules fit. A checked statement is not a checked proof. Do not change the target to fit the library. Aim for a self-contained written proof and separate derivation. Maturity starts at 0. No new formal proof claim without a successful audit.
- Primary route: interchange finite sums against 1/(n L_n), prove a cutoff-uniform coefficient bound and compare growth with the weighted sum required by a positive floor. Check each constant and strict endpoint. Independent route: group dyadically and control the convolution of block energies without the first estimate. Check zero sequences, initial terms and sparse spikes.
- Pass only if both arguments certify the registered implication. Withdraw standalone novelty if already implied. Fail only on an explicit nonnegative infinite witness with certified finite energy and strictly positive liminf. Otherwise block on the first missing step or unresolved disagreement. A failure of one strategy never refutes the SGD conjecture.

Clock from registration: 30 min total for the decision (source control 5, formulation 3, primary 12, independent 6, reconciliation 4; stop early once conclusive). Local CPU only; 5 GB additional scratch including incremental library cache. No training, simulations, workers or follow-on study. Planner closeout separate. Checkpoint the statement before proof work; retain the written argument under `research/proofs/` and log costs and limitations here or in the result.

## Control and statement checkpoint

Ou, Paudice and Wang v1 p. 37, (E.10) assumes the weight √k on the squared steps, not √(k/L_k), and controls every large index. Its subsequent use at prescribed times (p. 38) cannot simply be replaced with an unspecified subsequence. The discrete Hardy criterion reported by Okpoti, Persson and Wedestig, p. 237, (1.3) and (1.5), is a serious overlap to check before any novelty claim.

The [frozen Lean statement](../proofs/CriticalMovement/Statement.lean) uses natural indices with zero deliberately unused, `i + 1` for the series, `Ico 1 n` for the strict prefix and a witness past every cutoff for every positive tolerance. Positivity makes this the lower-limit assertion, not convergence. `lake exe cache get Mathlib.Analysis.SpecialFunctions.Pow.Real Mathlib.Topology.Algebra.InfiniteSum.Real` and `lake env python3 -m research.tools.formal freeze CriticalMovement` succeeded. This is a formulation check only.

## Proof checkpoint

After the statement checkpoint, [CriticalMovement.result](../proofs/CriticalMovement/Proof.lean#L139) closed the frozen proposition. The finite potential proof uses the same weights as the primary route but telescopes instead of exchanging sums. `lake env python3 -m research.tools.formal verify CriticalMovement` and `make proofs` succeeded; [audit](../proofs/CriticalMovement/audit.json): only propext, Classical.choice and Quot.sound. A separate import and print of claim, scale and theorem confirmed the binder order, real quarter power and omitted index zero. A scratch API lookup included a nonexistent sum lemma; the proof uses `sum_Ico_succ_top` instead. A redundant `dsimp` rejected in a draft was removed. These were elaboration issues, not changes to the proposition. The required written cutoff and independent block arguments remain separate checks.

## After evidence · 25 December 2026

**Pass, auxiliary lemma only.** [Proof and scope](../proofs/CriticalMovement/README.md), §§1–4. For w_k = 1/(k L_k), the coefficient of a_k/b_k up to any finite cutoff is at most 4√w_k. The resulting upper bound grows only as the square root of the diverging test sum. Separately, the dyadic block estimate makes the squared normalized endpoint movements divided by L summable, excluding an eventual floor even along those endpoints. This stronger endpoint check is on paper, not the Lean target. No extra regularity, nonzero-step or probabilistic assumption was used. Both arguments handle arbitrarily sparse blocks. The informal checks are separate derivations, not independent human review.

**Attribution changes the paper.** [Source log](critical-log-movement-dichotomy-sources.json) and §5: the two-weight discrete Hardy criterion already bounds the whole weighted square sum by 24 times the input energy. Drop standalone novelty. Use the lemma only as an attributed dependency in the slow-movement argument. It need not supply small movement at the sparse test times prescribed in Appendix E. The parent SGD conjecture remains at maturity 0: a single admissible instance and oracle are still missing. No successor work was performed.

Routing pilot: one resolved mathematical dependency and one novelty claim ruled out. The registered grade records elapsed time, resources and sampled parent usage; the planner records its own usage. No additional worker, training, simulation, override or study-budget extension. For source reproduction see the versioned links and page locators in the proof and the exact query log. The proof and reading finished early; no exploratory runs followed.
