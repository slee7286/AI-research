# Current paper

## Decision context

- Claim: Conjecture only. For every deterministic horizon-free finite nonnegative scalar schedule, one compact 2D nonsmooth convex 1-Lipschitz problem forces positive limsup of projected SGD's last gap divided by b(k)=(log(e+k)/k)^(1/4) almost surely. Conditional mean subgradient, conditional second moment at most 2; oracle sees the step.
- Control: Ou, Paudice and Wang arXiv:2611.24151v1, Thms 4.1–4.2, App. E. Negative log powers excluded for predictable policies; powers above 1/2 achievable. Their clock uses fixed sparse test times.
- Venue: ICML 2027. Dec 31: finish closest-proof audit; human profiles, contributions and reviewer eligibility pending. Complete authors and abstract Jan 14 AoE; paper and supplement Jan 22 AoE. No submission.
- Lead: [Movement lemma](proofs/CriticalMovement/README.md) verified. Finite sum of (step/b)² gives arbitrarily late small normalized movement. Can a single fixed objective, allowed to depend on the deterministic schedule, exploit such times? Check the exact gap scale, not just clock delay.
- Blocker: No fixed-instance gap certificate at the proposed scale. The divergent-energy shock branch also remains open. Keep unpublished details out of public queries.
- Counterevidence: The lemma follows from a classical Hardy inequality. Ou et al. (E.13) has a shrinking factor. A family indexed by terminal time or a bound in expectation would not establish the conjecture.

## Paper map

Maintain one row per claim, including failures, with a link to its trial, evidence, contrary result and paper section. Never promote a pilot by editing its label.

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Critical movement](experiments/critical-log-movement-dichotomy.md), deterministic sequences|[Two-weight Hardy](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) gives more; differs from Ou et al. (E.10)|[Lean proof](proofs/CriticalMovement/Proof.lean#L139), level 5, and independent dyadic argument|Small movement need not occur at the prescribed sparse times; no objective gap proved.|Proof appendix: retain as attributed support, not a novel theorem.|
|[Last-iterate penalty](experiments/select-icml-question.md), deterministic schedules|[Ou et al.](https://arxiv.org/pdf/2611.24151v1), Thms 4.1–4.2: opposite log signs, broader lower-bound policies|[Six-paper comparison](experiments/select-icml-question-review.md), maturity 0; no proof|[Appendix E](https://arxiv.org/pdf/2611.24151v1#page=35) may already suffice. A universal faster schedule would defeat the conjecture.|Introduction / related work: retain a question, not a result.|

See [publication gates](publication.md), [ledger](experiments/README.md) and [next decision](next.md).
