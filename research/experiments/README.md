# Study ledger

Add a forward link per registration; append outcome and links to receipts on close. [Frozen decisions](archive/README.md).

- [colt-arrival-only-adaptation-audit](colt-arrival-only-adaptation-audit.md) — registered: do prior guarantees match the graph benchmark without advance notice?
- [colt-equal-delay-graph-implication](colt-equal-delay-graph-implication.md) — pass for prior implication: [known schedules with equal total delay](../proofs/equal-delay.md), level 2. [Related work only](../paper/colt/equal-delay.md) · [Sources](colt-equal-delay-graph-implication-sources.json) · [Result](colt-equal-delay-graph-implication-result.json).
- [recurrent-projected-shock-certificate](recurrent-projected-shock-certificate.md) — pass: divergent case and [combined deterministic bound](../paper/last-iterate-sgd/lower-bound.md), level 2 overall, [scalar recurrence](../proofs/ProjectedShock/README.md) level 5. [Sources](recurrent-projected-shock-certificate-sources.json) · [Result](recurrent-projected-shock-certificate-result.json).
- [adaptive-staircase-gap-certificate](adaptive-staircase-gap-certificate.md) — pass for finite normalized energy, level 2 overall, scalar certificate level 5. [Proof](../proofs/StaircaseBarrier/README.md) · [Sources](adaptive-staircase-gap-certificate-sources.json) · [Result](adaptive-staircase-gap-certificate-result.json).
- [critical-log-movement-dichotomy](critical-log-movement-dichotomy.md) — pass for the deterministic lemma only, level 5. [Proof](../proofs/CriticalMovement/README.md) · [Sources](critical-log-movement-dichotomy-sources.json) · [Result](critical-log-movement-dichotomy-result.json).
- [select-icml-question](select-icml-question.md) — pass for topic selection only: [last-iterate logarithmic penalty](select-icml-question-review.md), maturity 0. [Sources](select-icml-question-sources.json) · [Result](select-icml-question-result.json).

## What not to repeat without new evidence

- COLT: the delayed-prefix versus batch separation follows from the known-graph bounds. Do not claim it as new, attribute the difference to peak overlap alone, or transfer a common-lag lower bound to every schedule. A learner chosen separately for each schedule does not establish adaptation.
- ICML: both energy cases now have a written proof for deterministic schedules only. The stochastic case adapts Appendix E of Ou et al.; do not claim the shock mechanism as new. Compare the combined result to prior work before promoting it. No adaptive extension by choosing a staircase after seeing a random trajectory.
- Do not reprove the critical movement lemma or sell it as novel. The discrete Hardy criterion gives a stronger bound. A vanishing lower limit does not establish small movement at the sparse times in Ou et al. (E.13), let alone a fixed-instance objective gap.
- Do not reopen broad topic selection without contrary evidence. Lei et al. already handle finite-moment replacement envelopes; the obvious coverage correction is flagged by Vaze. Neither alternative has a stronger scoped target yet.
- Do not swap an average for a last iterate, an expectation for a pathwise assertion, or horizon-specific instances for a single trajectory.
