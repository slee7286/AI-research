# Research overview

## Paper portfolio

Produce **exactly four distinct, submission-ready manuscripts** for 2027, one per row. The existing ICML paper counts. Keep these IDs even when a direction fails or a paper finishes; neither frees a fifth slot. Explore additional topics only as named contributions to one of these papers. The decision context covers the next selected paper(s), not the whole portfolio. See the [deadline calendar](publication.md) and [switching rules](agent-lab.md#choose-papers-and-stop-dead-ends).

|Paper ID and claim map|Status and venue|Last progress|Next internal milestone (AoE) or reopening trigger|
|---|---|---|---|
|[last-iterate-sgd](#last-iterate-sgd)|Active · ICML 2027, pre-abstract|[D3 written proof](proofs/weighted-movement.md) characterizes low movement and gives a one-way last-iterate lower bound|Dec 28 comparison done; [D4 upper bound](icml-backlog.md#d4-matching-upper-bound) next before Jan 5 evidence freeze. Dec 31: review closest proof, human profiles, contributions and reviewer eligibility. Priority still open.|
|[colt](#colt)|Scoping · COLT 2027, no separate abstract date listed|[Arrival-only comparison](proofs/arrival-only.md): the tested transfers fail; existence unresolved|Dec 31: recheck portal and closest work. A placement-sensitive bound or a lower bound for every learner is needed by Jan 12; neither is established.|
|[icalp](#icalp)|Scoping · ICALP 2027 Track A|No result yet|Jan 6: compare memory bounds for sliding-window quantiles with bounded out-of-order arrivals.|
|[uai](#uai)|Scoping · UAI 2027|No result yet|Jan 12: compare bounds on group calibration error with selective labels and a small random audit.|

Count a paper only after the [promotion checks](publication.md#promotion-criteria) and a complete, independently audited manuscript with a dated handoff. A scoped question, negative study, checked lemma, abstract or empty directory is not a paper. Never count the same central result twice.

## Decision context

- Claim: ICML D4 conjecture. For positive nondecreasing L with L(n)/n eventually nonincreasing to zero and finite sum 1/(n L(n)), can one deterministic horizon-free schedule per L guarantee last gap O(B_n) almost surely on every instance, B_n=(L(n)/n)^(1/4)?
- Control: Euclidean projected SGD on the unit square from (1,0), globally convex 1-Lipschitz nonsmooth objective. Given pre-response history including step, mean response is a subgradient and conditional second moment at most 2. Fixed protocol need not be stationary.
- Venue: ICML 2027. Dec 28 comparison done, closest proof and author eligibility Dec 31, evidence Jan 5, dependencies Jan 10, draft Jan 12, abstract and authors lock Jan 14, audit Jan 17, anonymous copy Jan 20, paper Jan 22 AoE. COLT portal Dec 31, ICALP scope Jan 6, UAI Jan 12.
- Lead: Reconstruct Ou, Paudice and Wang arXiv:2611.24151 Theorem 4.2 from the primary proof. Locate every logarithmic loss and check the index shift. Search only public concepts.
- Blocker: D4 only. Test D3 steps 1/(k B_k) as a candidate, especially log power 1/4 plus any positive epsilon. Require control at every sufficiently late iterate, with explicit exceptional events, random constants and burn-in. Spell out inequalities without angle brackets.
- Counterevidence: D2 excludes log power 1/4. D3 shows why the movement proof stops above it, not that a schedule works. Neither averages nor fixed-time bounds settle the almost-sure question. Novelty open.

## Paper map

Maintain one row per claim, including failures, with a link to its trial, evidence, contrary result and paper section. Never promote a pilot by editing its label.

### last-iterate-sgd

|Claim and scope|Nearest work and difference|Evidence and limits|Reviewer objection|Section / decision|
|---|---|---|---|---|
|[Summability threshold](experiments/weighted-movement-threshold.md), positive nondecreasing L|Discrete Hardy suffices for the forward estimate; Ou et al. supply the underlying mechanisms, not this threshold.|[Written proof](proofs/weighted-movement.md), level 2. Divergence characterizes arbitrarily low normalized movement for every finite-energy schedule. With B eventually nonincreasing to zero it suffices for recurrent gaps of at least B/2 almost surely, one fixed instance per deterministic schedule.|The converse schedule is elementary. It defeats the proof, not the optimization lower bound; no upper guarantee or priority established.|[Theorem](paper/last-iterate-sgd/lower-bound.md#theorem): separate the movement equivalence from the one-way SGD implication.|
|[Single-log endpoint exclusion](experiments/iterated-log-staircase-transfer.md), deterministic schedules only|Ou et al. 4.1 has broader policies but negative log powers. D1 does not exclude big-O. D2 changes the weight and energy split.|[Written proof](proofs/iterated-log-transfer.md), level 2. One fixed instance per schedule has gaps at least half the iterated-log scale infinitely often almost surely. No stationary oracle requirement.|The rescaling may be routine. No priority, sharpness or complete formal verification.|[Endpoint corollary](paper/last-iterate-sgd/lower-bound.md#passing-to-the-endpoint): infinite single-log limsup, not an exclusion at the larger scale. Retain with attribution.|
|[Deterministic last-iterate lower bound](experiments/recurrent-projected-shock-certificate.md), all finite nonnegative step sequences fixed in advance|[D1 audit](experiments/deterministic-staircase-implication-audit.md): stronger logarithmic scale, weaker quantifiers than Ou et al. 4.1. Hardy and their proof machinery suffice with retuned heights.|[Both cases](proofs/fixed-instance-audit.md), level 2. One instance per schedule gives limsup of the gap divided by (log(e+n)/n)^(1/4) at least 1/2 almost surely.|The [fixed-time shortcut fails](proofs/fixed-instance-audit.md#falsifying-the-fixed-clock-shortcut), but matching heights to selected times may be routine. No priority or human sign-off.|Retain as attributed baseline; by itself it does not rule out big-O.|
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
