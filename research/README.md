# Research overview

## Paper portfolio

Produce **exactly four distinct, submission-ready manuscripts** for 2027, one per row. The existing ICML paper counts. Keep these IDs even when a direction fails or a paper finishes; neither frees a fifth slot. Explore additional topics only as named contributions to one of these papers. The decision context covers the next selected paper(s), not the whole portfolio. See the [deadline calendar](publication.md) and [switching rules](agent-lab.md#choose-papers-and-stop-dead-ends).

|Paper ID and claim map|Status and venue|Last progress|Next internal milestone (AoE) or reopening trigger|
|---|---|---|---|
|[last-iterate-sgd](#last-iterate-sgd)|Active · ICML 2027, pre-abstract|[Finite-energy case](proofs/StaircaseBarrier/README.md)|Dec 31: compare the nearest proof. Can recurrent gaps survive projection in the divergent-energy case?|
|[colt](#colt)|Scoping · COLT 2027|No result yet|Dec 31: check whether the timing of delayed feedback changes the minimax regret of prediction with expert advice.|
|[icalp](#icalp)|Scoping · ICALP 2027 Track A|No result yet|Jan 6: compare memory bounds for sliding-window quantiles with bounded out-of-order arrivals.|
|[uai](#uai)|Scoping · UAI 2027|No result yet|Jan 12: compare bounds on group calibration error with selective labels and a small random audit.|

Count a paper only after the [promotion checks](publication.md#promotion-criteria) and a complete, independently audited manuscript with a dated handoff. A scoped question, negative study, checked lemma, abstract or empty directory is not a paper. Never count the same central result twice.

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

### colt

Working question, not a novelty claim. In full-information online prediction with a fixed expert pool, compare delay schedules with equal total delay but different overlap of outstanding feedback. First check the strongest delay-dependent regret bounds against both schedules and fix what the learner knows. Seek a separation with a matching algorithm, or a proof that the proposed distinction disappears. This concerns sequential regret, not the trajectory of an optimizer.

### icalp

Working question, not a novelty claim. For a timestamped stream, quantify how bounded lateness changes the space needed to answer approximate rank queries over an event-time window. Specify when a query must be answered, which arrivals are observable and how ties count. Compare the best in-order sketch plus a reorder buffer against a direct sketch and an information lower bound. A mere buffering wrapper is not the intended contribution.

### uai

Working question, not a novelty claim. For a fixed risk score and prespecified groups, characterize which calibration errors are consistent with selectively observed outcomes. Separate population identification from finite-sample uncertainty when an independent audit reveals a subset of missing labels. First compare observationally indistinguishable label laws and audit assumptions against existing bounds. The target is inference about missing outcomes, not regret or streaming memory.

Replace each working question with a claim table like the ICML map as evidence arrives. See the [ledger](experiments/README.md) and [next decision](next.md).
