# A hidden bias against randomized routing

30 December 2026 · COLT · [Trial](../experiments/colt-selected-view-hazard.md) · [Primary checks](../experiments/colt-selected-view-hazard-sources.json) · [Manuscript](../paper/colt/chain-retirement.md#a-test-for-randomized-routing)

**Result.** For every integer $m\ge16$ the law below gives every legal randomized isolated learner expected regret at least $T^{3/4}/320$ at $T=m^2$, with full graph cost at most $2\sqrt T$ on each input.

A router can store an experienced copy by not using it. The price of using it again is the risk of losing it for the rest of the horizon. Count the observations at risk **when that copy is selected**, not the lengths of the final chains.

## 1. One law, with a graph bound on every input

Fix an integer $m\ge16$ and known horizon $T=m^2$. Draw a uniform size-$m$ subset $U$ of $[T]$. For $t\in U$ deliver the labeled pair at the end of $T$; otherwise deliver it at the end of $t$. Write $X_t=1_{t\in U}$. A mark at $T$ is allowed: it has zero delay. Independently of $U$, draw a fair sign $H$. Given $H$, generate independent signs $D_t$ with

$$
 \Pr(D_t=x\mid H,U)=\frac{1+x\delta H}{2},\quad x\in\{-1,1\},\qquad
 \delta=\frac{1}{16\sqrt m}.
$$

Set $\ell_t=((1+D_t)/2,(1-D_t)/2)$. The entire input is sampled before the learner's coins. Regret subtracts the smaller of the **two total expert losses**, once, including every held label.

Use the [isolated information model](oblivious-routing-dual.md#2-the-learner-and-its-pure-policies). A private tape shared with all copies is independent of the input. The router sees time, assignments and past arrival batches of labels, including empty batches. It does not see values, predictions or the new delay. Assign the current round irrevocably to a fresh copy or one whose last report has arrived. The selected predictor sees the public record, its assignment and **its own** earlier labeled loss pairs. No shared state or tape cursor carries information from another copy's values. A prediction is a mixture or a sampled expert, without effect on feedback. Joulani, György and Szepesvári's Algorithm 1, p. 4 and Theorem 1 proof n. 2, p. 5 motivate the copy model; we permit opening a new copy even when one is free and require isolation explicitly.[10]

For the full physical graph $S_t=\{s:b_s<t\}$ with $b_s$ the delivery round, the unmarked labels form one order. Use each marked label as a singleton. The program of Gatmiry and Schneider, §3.2 (3), p. 6, has one row per maximal order.[2]
Extend each part to a maximal order, padding its indicator by zeros. Merge repeated rows by addition. The columns sum to one and by the triangle inequality the total row norm cannot increase. Conversely the sum of the rows is the all-ones vector. Thus for **every** table,

$$
 \sqrt T\le UB(S)\le\sqrt{T-m}+m\le2\sqrt T.
$$

This is the full graph, not what a predictor sees. The upper guarantee in Corollary 8, p. 10, is for an algorithm tailored to that graph.[2]

## 2. Many selected histories are short in expectation

Fix any realization of the independent tape. Routing is now a deterministic function of public prefixes. Put $n=\lfloor T/2\rfloor$. For $t\le n$ let $K_t$ count the earlier pairs on the copy selected for $t$; all have returned by legality. Let $N_s=\sum_{i\le s} X_i$ with $N_0=0$. Through $t-1$ the marks are revealed by missing immediate reports. All choices, and hence $K_t$, are determined by these past marks. The remaining subset is uniform conditional on this prefix; the assignments add no information. Consequently

$$
 p_t=\Pr(X_t=1\mid X_1,\ldots,X_{t-1})=\frac{m-N_{t-1}}{T-t+1}.
$$

On the predictable event $G_t=\{m-N_{t-1}\ge m/4\}$, this is at least $1/(4m)$. It can be zero off $G_t$.

**Charge.** A mark at $t\le n$ prevents the selected copy from being chosen again, even for prediction $T$. Charge to that mark all $K_t$ earlier labels on that copy. Two marks cannot charge the same label: the copy used at a label cannot change, and a copy can be blocked only once. Fresh choices charge zero. This is pathwise, even with arbitrary switching. Therefore

$$
 \sum_{t\le n} X_t K_t\le n,\qquad
 \sum_{t\le n}\mathbb E[1_{G_t}K_t]
 \le4m\sum_{t\le n}\mathbb E[p_tK_t]
 =4m\,\mathbb E\sum_{t\le n}X_tK_t\le4mn.
$$

This adapts the [current-rank calculation](hidden-departure-priority.md#4-how-much-of-the-long-job-argument-survives) to sampling without replacement. An unconditional chance $1/m$ is **not** an independent hazard. Nor is the set of all assignments to a copy predictable: a later reuse certifies the preceding mark was absent.

**Exceptional prefixes.** If any $G_t$ fails by $n$, then $N_n>3m/4$. View $N_n$ as the count among $m$ distinct uniform positions falling in $[n]$. Its mean is $mp$ for $p=n/T\le1/2$. Two distinct inclusion indicators have covariance $n(n-1)/(T(T-1))-p^2=-p(1-p)/(T-1)$. Thus its variance is $mp(1-p)(T-m)/(T-1)\le m/4$. Chebyshev bounds the probability of any bad prefix by $4/m\le1/4$. We use this bound to count exceptions, **not** to condition the charge on the future.

At most $n/4$ rounds in expectation have $G_t$ and $K_t>16m$, by the charge. At most $n/4$ in expectation fail $G_t$. Hence, for every fixed tape,

$$
 \mathbb E_U\,\#\{t\le n:K_t\le16m\}\ge n/2\ge T/5. \tag{1}
$$

The floor is harmless since $(T-1)/4\ge T/5$ for $T\ge5$. This does not assert a pathwise bound on the number of short histories. If all marks occur first, a surviving copy can acquire a long history. Independently count just holds on long histories: each consumes more than $16m$ distinct earlier labels, so there are at most $n/(16m)$ such holds. The lower hazard on good prefixes then gives the same $n/4$ bound on expected long uses there.

## 3. From the selected histories to regret

**Check the criterion.** Fix a tape, so one causal router $r$ operates on all tables. Let $V_t$ be its prediction view, $u_t\in[-1,1]$ the weight on expert one minus the weight on expert two, and $R_T$ the regret. A realized pure prediction is allowed. The local past actions can be reconstructed from the tape and the successive prefixes of $V_t$. Thus $u_t$ is a function of $V_t$ for this tape. The identity

$$
 2R_T=\left|\sum_t D_t\right|+\sum_t u_t D_t
$$

follows by minimizing the two **total** losses. An optimal rule takes the opposite sign of $\mathbb E[D_t\mid V_t]$ in each nonnull cell, simultaneously possible because actions do not change assignments or observations. The optimum under this law, multiplied by two, is therefore

$$
 B-\max_r A_r,\qquad B=\mathbb E\left|\sum_t D_t\right|,\qquad
 A_r=\sum_t\mathbb E\big|\mathbb E[D_t\mid V_t]\big|.
$$

The maximum is over whole deterministic route functions, not a separate optimum for each table. Mixtures cannot improve the minimum for this law. This checks the direction needed from the [finite game](oblivious-routing-dual.md#4-solve-the-prediction-problem-not-the-routing-problem); no exchange of infimum and supremum is needed. Li and Li (5), p. 6 and (10), p. 15 give the fixed-view calculation for gains. Switching to losses reverses the best response sign.[9]

**What can a selected copy infer?** First $B\ge\mathbb E[H\sum_tD_t]=\delta T$. Conditional on $H$, $D_t$ is fresh and independent of earlier observations and the public schedule, so

$$
 \mathbb E[D_t\mid V_t]=\delta\,\mathbb E[H\mid V_t].
$$

Fix the timing and assignments in a view. The router ignores values, so this condition selects a list of $k=K_t$ earlier indices without revealing anything about $H$ or the signs. The same definition of $K_t$ applies after halfway. Even the entire table could be revealed **for this inference calculation** after fixing the route; this would not give the router that information before its choices. Given $H$ the list carries $k$ independent signs: a full pair is exactly one sign for this law. All copies estimate the same bit, but only this list may be used here.

Let $P_+,P_-$ denote the two product masses on these signs. Under the fair prior the mean absolute posterior, averaged over the list values at this timing, is

$$
 \sum_x \frac{P_+(x)+P_-(x)}{2}
 \left|\frac{P_+(x)-P_-(x)}{P_+(x)+P_-(x)}\right|
 =\operatorname{TV}(P_+,P_-).
$$

This is an average, not a bound on the confidence of every transcript. For the affinity $\rho=\sum_x\sqrt{P_+(x)P_-(x)}$, independence gives $\rho=(1-\delta^2)^{k/2}$. Cauchy–Schwarz on the difference and sum of square roots bounds total variation in terms of the squared Hellinger distance $1-\rho$:

$$
 \operatorname{TV}\le\tfrac12\sqrt{(2-2\rho)(2+2\rho)}
 =\sqrt{1-(1-\delta^2)^k}\le\delta\sqrt k.
$$

For $k=0$ the laws coincide. For $k\le16m$ the bound is $1/4$; use just $1/2$ and bound all other views by one. By (1), uniformly in $r$,

$$
 A_r\le\delta(T-T/10),\qquad
 \mathbb E R_T\ge\frac{\delta T}{20}=\frac{T^{3/4}}{320}. \tag{2}
$$

The count and inference estimates apply for each fixed tape of a legal learner, and the law has not changed. Average (2) over the independent tape. The marginal distribution on inputs is finite. For each randomized learner **some single input** in this support attains at least the displayed lower bound in expectation over its coins. The input can depend on the learner, not its realized tape. We do not assert that a single input works against all learners, or that every sample path suffers this regret.

## 4. Independent check by binary testing

Use neither the conditional-mean optimization nor its total variation bound. Compare directly to playing expert two if $H=+1$ and expert one otherwise. This is one comparator for the entire run. Guess $H$ by the negative of the action sign; for mixtures sample the action with an independent auxiliary coin for this calculation. Conditional on the tape, timing, $H$ and this action, the expected loss excess over that comparator is exactly $\delta$ for a wrong guess and zero otherwise. Thus even on long histories the **expected** excess is nonnegative. The best fixed expert in hindsight can only increase total regret relative to this comparison.

Li and Li Appendix D.1, (19) and “Two experts”, p. 22, already use this fair hidden sign, independent conditional signs, and bias $1/(4\sqrt d)$ for a positive query cap $d$.[9]
Take $d=16m$. At each short view with timing fixed, pad the observations to $d$ with extra independent signs of the same conditional law, ignored by the decision. Under the reference law $Q$ of fair independent signs the likelihood for $H=h$ is $\Lambda_h=\prod_i(1+h\delta x_i)$. Success of any binary test is bounded by

$$
 \tfrac12\mathbb E_Q\max(\Lambda_+,\Lambda_-)
 \le\tfrac12\sqrt{\mathbb E_Q(\Lambda_+^2+\Lambda_-^2)}
 =\sqrt{(1+\delta^2)^d/2}\le\sqrt{8/15}<3/4.
$$

Indeed $d\delta^2=1/16$ and $e^{1/16}\le16/15$ by the geometric series. Each short decision therefore costs at least $\delta/4$ in expectation, which recovers (2) from (1). There is no conditioning on a favorable loss realization or a simultaneous success event for all the tests.

## 5. Which argument is inherited?

- The query test is explicit in Li and Li, not a new information inequality.[9]
  Their uniform query cap cannot be asserted here. For example, for arbitrarily large $m$, if all marked labels are last, a router always reusing its one free copy can see $T-m-1$ pairs before the last unmarked prediction. Instead apply the **per-decision** estimate on the timing-selected short histories, comparing to the same hidden expert everywhere. The additional step is the disjoint charge with the remaining conditional hazard and the exceptional-prefix bound. It gives enough such histories for every route under the same law.
- Gatmiry and Schneider also test a common hidden bit in the proof of Theorem 9, Appendix D.3 pp. 22–23, with Bernoulli observations and a constant second loss.[2]
  A lower bound tailored to one fixed observation graph need not be uniform over routes. Conversely a learner allowed to pool all returned vectors can see more than the selected list. Either changing the table with the seed or passing signs through another copy's public actions defeats the comparison here.
- The search lead, Quanrud and Khashabi, pp. 2–3, Theorem 2.1 and (2) on p. 4, updates **one** projected point by all gradients delivered together. The gradients need not be labeled.[11]
  With expert-one probability in $[0,1]$ and affine loss of slope $D_t$, its comparator can be the same best expert, but no isolated assignment is required. Its delay sum is $T+\sum_{s\in U}(T-s)$, not the graph cost. Holding the first $m$ labels makes this sum of order $mT$ even with the cap in §1. No matching contradiction follows.

Written proof, level 2, including the second calculation by the same integrator. The comparison is bounded, not a claim of priority, an optimal rate or a penalty for arbitrary delayed learning.

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[9] https://arxiv.org/pdf/2612.33697v1
[10] https://proceedings.mlr.press/v28/joulani13.pdf
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
