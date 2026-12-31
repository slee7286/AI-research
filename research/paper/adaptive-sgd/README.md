# Can feedback improve the last iterate of projected SGD?

`adaptive-sgd` · ICML 2027 · Working manuscript and claim map. This is the only ICML project. Its target, evidence and disclosure must stand on their own. No inherited abstract, approved PDF, author consent or submission receipt. See the [calendar](../../publication.md), [research backlog](../../icml-backlog.md) and [historical exploration record](../../unassigned/adaptive-sgd.md). AS01–AS12 closed the exploratory allocation; new work uses the normal project cadence and ordinary scientific stops, not another slot or approval gate.

## Question and model

A schedule drawn before the first observation can randomize but cannot react to the realized trajectory. Does responding to past gradients change the almost-sure rate one can guarantee for the actual last iterate, rather than a selected or averaged output?

Use $D=[0,1]^2$, $x_1=(1,0)$, a globally convex Euclidean 1-Lipschitz objective $F$, and gap $h(x)=F(x)-\min_D F$. At update $i$ the learner commits to a finite nonnegative scalar $a_i$ before seeing $G_i$, then sets $x_{i+1}=\Pi_D(x_i-a_iG_i)$. Given the past and the committed step, the response has a global subgradient as conditional mean and raw conditional second moment at most two. The fixed protocol may adapt to that history, not future private coins. Count every response, including zero-step probes. No function values, resets, clipping or extra oracle. Distinguish deterministic **feedback** from a deterministic **sequence**.

## Working result, not a priority claim

**How to account for a failed test.** The algorithm never sees a proximal iterate. For each dyadic block compare it, starting from its actual position, to exact proximal moves with the very same predictable steps. The conditional comparison uses one committed step at a time. Fixing the entire step sequence in advance in that calculation would condition on future noise. The [proof and falsification](../../proofs/feedback-geometry.md) distinguish the stopped tracking error $R_j$ from the largest observed excursion $D_j$. The former has summable expectation already from ordinary energy. The latter satisfies $D_j\le 8W_j+9R_j$, where $W_j$ sums increases of eight directional minima of the **actual** future path. These telescope even though the shadows restart. The last successful prefix pays for all but at most one chunk, so the expected sum of $\sqrt i\,a_i^2$ is finite. This is the input to the endpoint argument, not by itself a last-gap estimate.

**Which tests can be paid for?** Let $M$ be a dyadic start, $P=M/2$, $m=\lceil M^{5/8}\rceil$. Opening uses the strict probe inequality. In slot $l$ the active indicator is opening times the product of successes **through slot $l-1$**. A tie on motion passes. Thus even the last reply of a failing slot gets the old step. Stopping a shadow comparison at its first exit similarly keeps the edge into that exit. Masking by survival after the edge can change a zero conditional mean to $-1/128$ in the [two-sign example](../../proofs/paid-prefix.md#stress-test).

At a cut with $K>0$ active calls there have been at least $q=\lfloor(K-1)/m\rfloor$ fully successful slots; charge $1\le K-qm\le m$ more calls, not merely $K\bmod m$. With zero active calls there is nothing to charge. Pay the $P$ probes and every idle call in calendar time regardless. The [ledger](../../proofs/paid-prefix.md) proves equality of the observable decisions on equal paid prefixes, not equality of the analysis paths for different objectives.

**Every paid destination.** Index the actual state after $t$ calls by $X_t=x_{t+1}$. Holding a point costs time even when the last move is very old. Renew the comparison instead of using the date of that move. For a dyadic $N$ put $b=N^{-1/4}$ and start a shadow from $x_N$. Its uniform forward error $R_N$ is $o(b)$ almost surely: stop at the first strict exit, **including** the crossing step, and sum the resulting maximal bounds using the weighted energy above. Take the event of simultaneous prefix control before choosing a last success or failure. Closed, failed and exhausted blocks all give the [same bound](../../proofs/paid-destinations.md) for every sufficiently large dyadic $N$, with $S$ the constrained minimizers:

$$
\max_{2N\le t<4N} t^{1/4} h(X_t)
\le (4-1/N)^{1/4}\left(R_N/b+\tfrac38\operatorname{dist}(x_N,S)\right).
$$

First use the diameter bound. The windows cover all late calls, so the unscaled gaps tend to zero. Only now use compactness: any subsequence staying away from $S$ would have an optimal limit point outside $S$. Thus the same display tends to zero, with no assumed rate of return and no common null set over instances.

The geometric step is inherited in substance from the proof of Theorem 3.3 of Daniilidis et al. The observed path can even reverse, violating the relative triple test of Durand Cartagena and Tyson for every constant below one. The remaining contribution to assess is how noisy observations pay for motion without assuming relative tracking.

The [independent reconstruction](../../proofs/adaptive-separation-review.md) records one horizon-free predictable rule with $h(x_n)=o(n^{-1/4})$ almost surely for each fixed admissible instance. In contrast, for each pre-play schedule law, including point laws, there is a fixed instance on which the normalized gap has infinite limsup almost surely at that scale. The witness may depend on the law, not the realized draw. Replacing the law by the marginal steps of a feedback policy on a yet-to-be-chosen objective is circular.

For every prescribed deterministic positive $c_n\to0$, the recorded converse gives an instance depending on that sequence on which $\limsup_n n^{1/4}h(x_n)/c_n=\infty$ almost surely for each policy separately. There is no common event across all policies here. Instancewise little-o supplies no uniform vanishing multiplier. Neither claim establishes a larger polynomial exponent.

## Claim map and attribution

| Claim | Evidence and contribution | Reversal or limit |
|---|---|---|
| Paid prefix, D2 | [Ledger and stopped coefficient](../../proofs/paid-prefix.md), written 2. Li and Orabona (2019), (2), already exclude the current response. Here prove the reach mask, failed-slot charge and actual-tail budget, not priority for predictability. | Reopen for a legal differing execution on identical observations, invalid stopped mask, uncovered debit or prior stochastic implication. |
| Cost of observable motion | [Clock](../../proofs/feedback-clock.md), [clock audit](../../proofs/clock-audit.md), [shadow excursions](../../proofs/shadow-excursions.md), [comparison and reconstruction](../../proofs/feedback-geometry.md). Credit exact tail contraction to Daniilidis et al.; test the transfer and spending rule, not a claim of new geometry. | Reopen for an unpaid call, noncausal coefficient, failed charge or direct prior stochastic implication. |
| Last-iterate endpoint | [Earlier argument](../../proofs/adaptive-endpoint.md); [paid destinations](../../proofs/paid-destinations.md), [review](../../experiments/paid-destination-tail-transfer.md#review-adaptive-sgd). Li and Orabona (2), Theorems 1 and 3 avoid current-sample scaling, not this conclusion. | Renew a stopped noisy comparison by calendar block even on holds. The all-late implication passes at written level 2; not another endpoint theorem. Dependency review remains. |
| Smaller prescribed factors | Same endpoint proof, adapting Ou–Paudice–Wang, Appendix E. | Audit witness selection, quantifier order and every policy cost. Not a lower bound at the constant factor. |
| Pre-play comparison | [Random schedules](../../proofs/randomized-schedules.md) and [fixed-law frontier](../../proofs/fixed-law-frontier.md) belong to `last-iterate-sgd`. Cite the control; do not count it again. | A schedule selected before play is not a predictable strategy using observations. No transfer to a different oracle or domain without proof. |

## Readiness

The evidence is written, not formal, external or human verification. Preserve the [reassessment and failures](../../unassigned/adaptive-sgd.md#claim-map-and-allocation-log). The [primary comparison](../../proofs/feedback-geometry.md) narrows the claim. The [paid-prefix audit](../../experiments/square-paid-prefix-certificate.md#review-adaptive-sgd) closes the spending dependency. The all-late audit passes. Hold headline promotion until the January 10 dependency review. Next test the converse against private feedback. Hermes developed the inverse coverage proof; the AI integrator independently tracked two live comparisons and checked the stopped sums. Hermes derived the ledger and negative controls; the AI integrator checked the coefficient and rebuilt the payment count. Keep an independent contribution and AI-use record: the comparison and reconstruction record AI-assisted reasoning, comparison and drafting; human proof, attribution, authorship and disclosure review are outstanding. Do not repurpose the earlier project's submission materials. Proposed work remains unstarted until registration.
