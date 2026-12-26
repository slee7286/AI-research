# Research overview

## Paper portfolio

Produce **exactly four distinct, submission-ready manuscripts** for 2027, one per row. The existing ICML paper counts. Keep these IDs even when a direction fails or a paper finishes; neither frees a fifth slot. Explore additional topics only as named contributions to one of these papers. The decision context covers the next selected paper(s), not the whole portfolio. See the [deadline calendar](publication.md) and [switching rules](agent-lab.md#choose-papers-and-stop-dead-ends).

|Paper ID and claim map|Status and venue|Last progress|Next internal milestone (AoE) or reopening trigger|
|---|---|---|---|
|[last-iterate-sgd](#last-iterate-sgd)|Active · ICML 2027, pre-abstract|[Both cases written](paper/last-iterate-sgd/lower-bound.md); [prior proof compared](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof)|Dec 28: [D1 comparison](icml-backlog.md) of the combined result. Dec 31: closest proof, human profiles, contributions and reviewer eligibility. Independent proof and priority audit outstanding.|
|[colt](#colt)|Scoping · COLT 2027, no separate abstract date listed|[Arrival-only comparison](proofs/arrival-only.md): the tested transfers fail; existence unresolved|Dec 31: recheck portal and closest work. A placement-sensitive bound or a lower bound for every learner is needed by Jan 12; neither is established.|
|[icalp](#icalp)|Scoping · ICALP 2027 Track A|No result yet|Jan 6: compare memory bounds for sliding-window quantiles with bounded out-of-order arrivals.|
|[uai](#uai)|Scoping · UAI 2027|No result yet|Jan 12: compare bounds on group calibration error with selective labels and a small random audit.|

Count a paper only after the [promotion checks](publication.md#promotion-criteria) and a complete, independently audited manuscript with a dated handoff. A scoped question, negative study, checked lemma, abstract or empty directory is not a paper. Never count the same central result twice.

## Decision context

- Claim: ICML D1. For every infinite deterministic sequence of finite nonnegative steps there exists one fixed instance with limsup last gap divided by (log(e+n)/n)^(1/4) at least 1/2 almost surely. Written, not independently cleared. No adaptive policies or universal instance.
- Control: Euclidean projected SGD on [0,1]² from (1,0), globally convex 1-Lipschitz nonsmooth objective. Given pre-response history including step, mean response is a subgradient and conditional second moment at most 2. Fixed protocol need not be stationary.
- Venue: ICML 2027. Compare Dec 28, reconstruct closest proof and check author eligibility Dec 31, proof or sharp negative Jan 5, draft Jan 12, abstract and authors lock Jan 14, audit Jan 17, anonymous copy Jan 20, paper Jan 22 AoE. COLT portal Dec 31, ICALP scope Jan 6, UAI Jan 12.
- Lead: [D1](icml-backlog.md) vs Ou, Paudice and Wang arXiv:2611.24151 §3.1, Thms 4.1–4.2, App E and discrete two-weight Hardy. Check versions, exact equations and concurrent results. Use only public concepts in searches.
- Blocker: Reconstruct before comparing. Try to break the finite-energy join first: do arbitrarily late small prefix movements suffice to preselect every time for one fixed staircase? Check branch selection and stochastic clock. Record precise surviving dependency.
- Counterevidence: The movement bound and shock mechanism are inherited. Choosing times before the profile may be a routine consequence. A changed logarithm with weaker quantifiers proves neither novelty nor optimality.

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

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Equal total delay](experiments/colt-equal-delay-graph-implication.md), two experts, known schedules, oblivious losses|[Gatmiry and Schneider](https://proceedings.mlr.press/v247/gatmiry24b.html), Cor. 8 and Thm 15 imply the separation.|[Written application](proofs/equal-delay.md), level 2. At T=m² the delayed prefix costs order m and the batches order m√m. Histograms differ.|The result follows from existing graph bounds, not a new theorem. A common lag is not an arbitrary schedule.|[Related work](paper/colt/equal-delay.md) only. Reopen attribution for a concrete model or proof mismatch.|
|[One learner without advance notice](experiments/colt-arrival-only-adaptation-audit.md), all schedules|Known graph Hedge needs incompatible predictions. The tested causal bounds, even Zimmert and Seldin Thm 3, can be too large.|[Written mismatch](proofs/arrival-only.md), level 2. Equal histograms force at least an order T^(1/6) gap for histogram-only certificates. Existence level 1.|Tighter analysis using placement may suffice. No lower bound on the adaptation cost or priority claim.|[Related work](paper/colt/equal-delay.md#even-the-delay-histogram-can-lose-information). Reject direct transfer only. Revisit on a placement-sensitive comparison or exact contrary theorem.|

### icalp

Working question, not a novelty claim. For a timestamped stream, quantify how bounded lateness changes the space needed to answer approximate rank queries over an event-time window. Specify when a query must be answered, which arrivals are observable and how ties count. Compare the best in-order sketch plus a reorder buffer against a direct sketch and an information lower bound. A mere buffering wrapper is not the intended contribution.

### uai

Working question, not a novelty claim. For a fixed risk score and prespecified groups, characterize which calibration errors are consistent with selectively observed outcomes. Separate population identification from finite-sample uncertainty when an independent audit reveals a subset of missing labels. First compare observationally indistinguishable label laws and audit assumptions against existing bounds. The target is inference about missing outcomes, not regret or streaming memory.

Replace each working question with a claim table like the ICML map as evidence arrives. See the [ledger](experiments/README.md) and [next decision](next.md).
