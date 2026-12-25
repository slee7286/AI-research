# Research overview

## Paper portfolio

Produce **exactly four distinct, submission-ready manuscripts** for 2027, one per row. The existing ICML paper counts. Keep these IDs even when a direction fails or a paper finishes; neither frees a fifth slot. Explore additional topics only as named contributions to one of these papers. The decision context covers the next selected paper(s), not the whole portfolio. See the [deadline calendar](publication.md) and [switching rules](agent-lab.md#choose-papers-and-stop-dead-ends).

|Paper ID and claim map|Status and venue|Last progress|Next internal milestone (AoE) or reopening trigger|
|---|---|---|---|
|[last-iterate-sgd](#last-iterate-sgd)|Active · ICML 2027, pre-abstract|[Both cases written](paper/last-iterate-sgd/lower-bound.md); [prior proof compared](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof)|Dec 31: confirm human profiles, contributions and reviewer eligibility. Check for an existing implication of the combined result before claiming novelty; independent full-proof audit still due.|
|[colt](#colt)|Scoping · COLT 2027|No result yet|Dec 31: check whether the timing of delayed feedback changes the minimax regret of prediction with expert advice.|
|[icalp](#icalp)|Scoping · ICALP 2027 Track A|No result yet|Jan 6: compare memory bounds for sliding-window quantiles with bounded out-of-order arrivals.|
|[uai](#uai)|Scoping · UAI 2027|No result yet|Jan 12: compare bounds on group calibration error with selective labels and a small random audit.|

Count a paper only after the [promotion checks](publication.md#promotion-criteria) and a complete, independently audited manuscript with a dated handoff. A scoped question, negative study, checked lemma, abstract or empty directory is not a paper. Never count the same central result twice.

## Decision context

- Claim: COLT scoping only. For full-information prediction with a fixed pool of experts, does the timing of delayed feedback change minimax regret among schedules with equal total delay? No separation asserted.
- Control: Find the closest schedule-dependent upper and lower bounds. Match horizon, expert count, loss range, adversary, delay convention, feedback order, knowledge of future delays and whether the comparator is the best fixed expert. Do not compare different information models.
- Venue: COLT 2027. Closest theorem due Dec 31, proof or sharp negative Jan 12, draft Jan 19, audit Jan 24, anonymous handoff Jan 27, full paper Jan 29 AoE. No external submission. Keep ICML human checks Dec 31 and abstract gate Jan 14 visible.
- Lead: [Working question](#colt). Compare total delay with the overlap of outstanding feedback. Identify an exact prior implication before deriving a new bound. Search only published concepts.
- Blocker: No aligned primary theorem or independently checked schedule comparison yet. A valid comparison must distinguish a realized schedule from worst-case regret over all schedules with a given budget.
- Counterevidence: Existing bounds for arbitrary feedback graphs or delays may already imply a separation. Distinct upper bounds alone cannot prove different minimax values. A direct prior result should narrow or remove this candidate, not be repackaged.

## Paper map

Maintain one row per claim, including failures, with a link to its trial, evidence, contrary result and paper section. Never promote a pilot by editing its label.

### last-iterate-sgd

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Deterministic last-iterate lower bound](experiments/recurrent-projected-shock-certificate.md), all finite nonnegative step sequences fixed in advance|[Comparison](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof): stronger logarithmic scale, weaker quantifiers than Ou et al. 4.1.|[Both cases](paper/last-iterate-sgd/lower-bound.md), level 2. One instance per schedule gives limsup of the gap divided by (log(e+n)/n)^(1/4) at least 1/2 almost surely.|The combined result may be implied by existing arguments. No optimal logarithmic exponent, priority or human sign-off.|Retain theorem in proof draft; withhold novelty and readiness claims.|
|[Divergent normalized energy](proofs/ProjectedShock/README.md), gap at least one target scale infinitely often|Rescaling Ou et al. (E.4)–(E.11) suffices on their box. Our unit-box construction uses a single adverse atom.|[Scalar recurrence](proofs/ProjectedShock/Proof.lean#L74) level 5, given independent events and scale hypotheses. Uniform realization and conditional oracle interpretation written separately.|The shock mechanism is inherited. Independence is for designated events, not errors.|Lower-bound proof: include as an attributed case, not a novelty claim.|
|[Fixed last gaps](experiments/adaptive-staircase-gap-certificate.md), deterministic finite normalized energy|[Control audit](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply): Ou et al. fix the profile first. Here times and heights depend on the schedule.|[Written proof](proofs/StaircaseBarrier/README.md), level 2 overall; [scalar reduction](proofs/StaircaseBarrier/Proof.lean#L191) level 5.|Plateau geometry is inherited; no common instance across policies.|Lower-bound proof: supplies the finite case.|
|[Critical movement](experiments/critical-log-movement-dichotomy.md), deterministic sequences|[Two-weight Hardy](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) gives more; differs from Ou et al. (E.10)|[Lean proof](proofs/CriticalMovement/Proof.lean#L139), level 5, and independent dyadic argument|Small movement need not occur at the prescribed sparse times; no objective gap proved.|Proof appendix: retain as attributed support, not a novel theorem.|
|[Initial question selection](experiments/select-icml-question.md), deterministic schedules|[Ou et al.](https://arxiv.org/pdf/2611.24151v1), Thms 4.1–4.2: opposite log signs, broader lower-bound policies|[Six-paper comparison](experiments/select-icml-question-review.md), maturity 0 at selection|A universal faster schedule under the same assumptions would contradict the combined proof.|Introduction / related work: historical motivation, not proof evidence.|

### colt

Working question, not a novelty claim. In full-information online prediction with a fixed expert pool, compare delay schedules with equal total delay but different overlap of outstanding feedback. First check the strongest delay-dependent regret bounds against both schedules and fix what the learner knows. Seek a separation with a matching algorithm, or a proof that the proposed distinction disappears. This concerns sequential regret, not the trajectory of an optimizer.

### icalp

Working question, not a novelty claim. For a timestamped stream, quantify how bounded lateness changes the space needed to answer approximate rank queries over an event-time window. Specify when a query must be answered, which arrivals are observable and how ties count. Compare the best in-order sketch plus a reorder buffer against a direct sketch and an information lower bound. A mere buffering wrapper is not the intended contribution.

### uai

Working question, not a novelty claim. For a fixed risk score and prespecified groups, characterize which calibration errors are consistent with selectively observed outcomes. Separate population identification from finite-sample uncertainty when an independent audit reveals a subset of missing labels. First compare observationally indistinguishable label laws and audit assumptions against existing bounds. The target is inference about missing outcomes, not regret or streaming memory.

Replace each working question with a claim table like the ICML map as evidence arrives. See the [ledger](experiments/README.md) and [next decision](next.md).
