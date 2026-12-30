# A hidden bias against randomized routing

30 December 2026 · COLT · [Trial](../experiments/colt-selected-view-hazard.md) · [Primary checks](../experiments/colt-selected-view-hazard-sources.json) · [Manuscript](../paper/colt/chain-retirement.md#a-test-for-randomized-routing)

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

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[10] https://proceedings.mlr.press/v28/joulani13.pdf
