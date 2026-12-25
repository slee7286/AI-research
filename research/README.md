# Current paper

## Decision context

- Claim: Conjecture only. For every deterministic horizon-free nonnegative finite scalar schedule, can one compact 2D nonsmooth convex 1-Lipschitz problem force projected SGD's last gap divided by b(k) = k^(-1/4) log(e+k)^(1/4) to have positive limsup almost surely? Conditional mean subgradient, conditional second moment at most 2; oracle sees the step.
- Control: Ou, Paudice and Wang, arXiv:2611.24151v1 Thms 4.1–4.2, App. E. They rule out negative log powers even for predictable policies, and achieve powers above 1/2. A growing loss would strengthen the rate obstruction for a smaller policy class.
- Venue: ICML 2027. Dec 31: reconstruct nearest proof; humans confirm profiles, contributions and reviewer eligibility (pending). Complete author list and abstract Jan 14 AoE; paper and supplement Jan 22 AoE. No submission.
- Lead: [Comparison](experiments/select-icml-question-review.md). Test the analogue of Lemma E.3: does finite sum of (step(k)/b(k))² imply liminf b(n) times cumulative steps before n equals zero? Include irregular schedules.
- Blocker: No proof or priority clearance. A subsequence of slow motion would still need one fixed hard instance and a valid recurrent-shock branch. Keep the conjecture out of public queries.
- Counterevidence: The refinement could be routine or false. Check the existing construction, not just its headline. A countersequence to the auxiliary lemma would not by itself refute the SGD claim.

## Paper map

Maintain one row per claim, including failures, with a link to its trial, evidence, contrary result and paper section. Never promote a pilot by editing its label.

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Last-iterate penalty](experiments/select-icml-question.md), deterministic schedules|[Ou et al.](https://arxiv.org/pdf/2611.24151v1), Thms 4.1–4.2: opposite log signs, broader lower-bound policies|[Six-paper comparison](experiments/select-icml-question-review.md), maturity 0; no proof|[Appendix E](https://arxiv.org/pdf/2611.24151v1#page=35) may already suffice. A universal faster schedule would defeat the conjecture.|Introduction / related work: retain a question, not a result.|

See [publication gates](publication.md), [ledger](experiments/README.md) and [next decision](next.md).
