# Research overview

## Paper portfolio

Keep one row per independent paper, including parked and completed work. The decision context below covers the next selected paper(s), not the whole backlog. See [when to switch topics](agent-lab.md#choose-papers-and-stop-dead-ends).

|Paper ID and claim map|Status and venue|Last progress|Next question or reopening trigger|
|---|---|---|---|
|[last-iterate-sgd](#last-iterate-sgd)|Active · ICML 2027, pre-abstract|[Finite-energy case](proofs/StaircaseBarrier/README.md)|Can recurrent gaps survive projection in the divergent-energy case?|

## Decision context

- Claim: Conjecture for all deterministic horizon-free sequences of finite nonnegative steps. For each, one compact 2D nonsmooth convex 1-Lipschitz problem forces positive limsup of projected SGD's last gap divided by b(k)=(log(e+k)/k)^(1/4) almost surely. Step-visible oracle, conditional mean subgradient, conditional second moment at most 2.
- Control: Ou, Paudice and Wang arXiv:2611.24151v1, Thms 4.1–4.2, App. E. Negative log powers excluded for predictable policies; powers above 1/2 achievable. Compare their weighted sum, time index and calibrated oracle, not just the polynomial exponent.
- Venue: ICML 2027. Dec 31: finite-case comparison done; check remaining proof and human profiles, contributions and reviewer eligibility. Complete authors and abstract Jan 14 AoE; paper and supplement Jan 22 AoE. No submission.
- Lead: [Fixed staircase](proofs/StaircaseBarrier/README.md) proves the finite sum of (step/b)² case. One schedule-dependent objective gives last gap at least b/2 infinitely often. [Movement](proofs/CriticalMovement/README.md) and scalar reduction checked in Lean; 2D application on paper.
- Blocker: Divergent sum of (step/b)². Need a fixed admissible instance with recurrent gaps after projection at the target scale, including zero and arbitrarily large steps. Keep private details out of queries.
- Counterevidence: The plateau idea is inherited. (E.13) gives a shrinking factor. Our quantifier order is weaker than theirs. A stochastic argument may also be a direct adaptation of (E.4)–(E.11); audit before claiming novelty.

## Paper map

Maintain one row per claim, including failures, with a link to its trial, evidence, contrary result and paper section. Never promote a pilot by editing its label.

### last-iterate-sgd

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Fixed last gaps](experiments/adaptive-staircase-gap-certificate.md), deterministic finite normalized energy|[Control audit](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply): Ou et al. fix the profile first. Here times and heights depend on the schedule.|[Written proof](proofs/StaircaseBarrier/README.md), level 2 overall; [scalar reduction](proofs/StaircaseBarrier/Proof.lean#L191) level 5.|Plateau geometry is inherited; no common instance across policies, no infinite-energy conclusion.|Lower-bound proof: retain finite case only. Do not announce the parent result.|
|[Critical movement](experiments/critical-log-movement-dichotomy.md), deterministic sequences|[Two-weight Hardy](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) gives more; differs from Ou et al. (E.10)|[Lean proof](proofs/CriticalMovement/Proof.lean#L139), level 5, and independent dyadic argument|Small movement need not occur at the prescribed sparse times; no objective gap proved.|Proof appendix: retain as attributed support, not a novel theorem.|
|[Last-iterate penalty](experiments/select-icml-question.md), deterministic schedules|[Ou et al.](https://arxiv.org/pdf/2611.24151v1), Thms 4.1–4.2: opposite log signs, broader lower-bound policies|[Six-paper comparison](experiments/select-icml-question-review.md), maturity 0; no proof|[Appendix E](https://arxiv.org/pdf/2611.24151v1#page=35) may already suffice. A universal faster schedule would defeat the conjecture.|Introduction / related work: retain a question, not a result.|

See [publication gates](publication.md), [ledger](experiments/README.md) and [next decision](next.md).
