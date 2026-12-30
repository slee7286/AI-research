# The cost of a pending decision

30 December 2026 · COLT · [Trial](../experiments/colt-pending-width-certificate.md) · [Source checks](../experiments/colt-pending-width-certificate-sources.json) · [Manuscript](../paper/colt/chain-retirement.md)

**Claim (written, level 2).** For each horizon $T$ there is one causal isolated learner such that on **every** fixed table of two binary losses per round and delivery times $s\le b_s\le T$,

$$
 \mathbb E R_T\le\sqrt{TW}\le\sqrt{T\,UB(S)},\qquad
 W=\max_{1\le t\le T}\big(1+|\{s<t:b_s\ge t\}|\big).
$$

The learner needs neither the graph nor its cost. Each labeled pair arrives at the **end** of its delivery round. Losses and times may be related but are fixed before the private tape. Regret is cumulative loss minus the smaller of the two complete expert totals. Expectation is over the learner alone. A mixture incurs its mean loss; sampling gives the same expectation. Neither action changes delivery.

## 1. A certificate on the physical graph

Write $S_t=\{s:b_s<t\}$, the entire set visible before decision $t$, irrespective of assignments. Order labels by $r\prec s$ when $r\in S_s$. The relation is transitive: $b_r<s\le b_s<t$ implies $b_r<t$. Taking reachability adds no pair.

Set $A_t=\{t\}\cup\{s<t:b_s\ge t\}$. For any $r<s$ in $A_t$, we have $b_r\ge t\ge s$; the reverse direction is impossible by time. Thus $A_t$ is an antichain. Conversely, every nonempty antichain with largest label $t$ lies in $A_t$. In particular $W$ is the width, including the current assignment, not just the maximum number of missing reports.

Gatmiry and Schneider (COLT 2024, §3.2, p. 6) require **all** earlier members of an order to be visible to each later member. Their dual (7), Theorem 4, p. 8 maximizes the sum of nonnegative coordinates subject to squared mass at most one on each maximal order; the optimum is $UB(S)$.[2]

Take the indicator of $A_t$. Every order meets it at most once. This feasible vector has value $|A_t|$, so $W\le UB(S)$ after maximizing over $t$.

**Direct check without duality.** In their primal (3), each nonnegative row $\lambda_C$ is supported on a maximal order $C$, and each column sums to one.[2]
For *any* feasible matrix, not only an optimum,

$$
 |A_t|=\sum_C\sum_{s\in A_t}\lambda_{C,s}
       =\sum_C\|\lambda_C|_{A_t}\|_2
       \le\sum_C\|\lambda_C\|_2.
$$

The middle equality holds row by row because the restriction has at most one nonzero. No rounding or assumption about a cheapest integral partition enters. The minimum exists: there are finitely many orders, each singleton extends to a maximal order, and the feasible weights form a nonempty compact set.

## 2. Attaining the width without seeing endpoints

Use Algorithm 1 of Joulani, György and Szepesvári (ICML 2013, p. 4), breaking ties by creation index.[10]
Initially there are no copies. Select the first free copy, creating one only if all are busy. Mark it busy, predict, and only then forward each report in that round's batch to its issuer and free that copy. The router reads labels, not losses or predictions.

Before decision $t$, busy copies correspond bijectively to the $G_t=|A_t|-1$ still pending labels. This holds initially. Assignment adds one distinct last label on a previously free or new copy; the batch removes exactly the labels due now, including the new one if immediate. A busy copy cannot get a second label, so releases cannot collide on it. This proves the invariant by induction. If no copy is free, the old copies' last labels together with $t$ are exactly $A_t$.

For $M_t$ copies created through decision $t$ we thus have

$$
 M_0=0,\qquad M_t=\max\{M_{t-1},1+G_t\},\qquad M_T=W.
$$

In fact every legal route needs at least $W$ copies: the closed occupancy intervals $[s,b_s]$ for labels in a maximizing set all contain its decision time. This says nothing about minimizing the sum of square roots of list lengths.

**Index check.** BOLD (1) continues at the top of p. 5 with $\max_{1\le s\le t}G_t$ in print. The Table 1 caption (p. 3) and creation rule (p. 4) give the running peak, i.e. the maximand must be $G_s$.[10]
The recurrence above does not rely on that correction.

- If $b_s=s$ throughout, the current pair is still unseen on prediction. One copy suffices and $UB=\sqrt T$ by the single full order.
- At $T=m^2$, $m\ge16$, take $b_1=b_2=b_3=3$, $b_{T-1}=b_T=T$ and all other pairs immediate. The first four backlog counts are $0,1,2,0$; use copies $1,2,3,1$. All three free **after** prediction 3. We still have three copies at 4, not one. Copy 1 is busy at the last decision, so use copy 2 and release both at the end. This is inside the cap: the immediate chain plus the three other singletons gives $UB\le\sqrt{T-3}+3\le2\sqrt T$ by extending parts to maximal orders and merging coincident rows by triangle inequality.
- If all labels wait until the end of $T$, all $T$ copies are needed and the only maximal orders are singletons. This has $UB=T$, outside the cap for these square horizons. The uncapped inequality still applies.

## 3. Local rule and global comparator

Fix the entire input. The router's lists now depend only on delivery times. On the $j$th use of a copy let $D_{j-1}$ be the sum of its previous local differences $d_i=\ell_{i1}-\ell_{i2}$, indexing by **local** position. All are known. Start with $D_0=0$ and use probability

$$
 p_j=\tfrac12\left(1-\frac{D_{j-1}}{\sqrt{D_{j-1}^2+j}}\right)
$$

for expert one. This lies in the unit interval. For sampling, index independent uniforms by copy and use number on the input-independent tape. No clock, common random cursor, other copy's action, loss, or future list length enters this rule. Update only upon receipt. For a last use we can include its difference in the analysis even without another prediction; this virtual update reveals nothing early.

Set $F_j=\sqrt{D_j^2+j+1}$, $F_0=1$. By the tangent inequality for the square root,

$$
 F_j-F_{j-1}\le\frac{D_{j-1}d_j}{F_{j-1}}+
 \frac{1+d_j^2}{2F_{j-1}}
 \le\frac{D_{j-1}d_j}{F_{j-1}}+j^{-1/2}.
$$

Indeed, multiplying the first gap (right minus left) by $2F_{j-1}$ gives $(F_j-F_{j-1})^2$, and $|d_j|\le1$. Expected loss is the midpoint of the pair minus $D_{j-1}d_j/(2F_{j-1})$. The better local total is the sum of midpoints minus $|D_n|/2$. Hence for any nonempty list of length $n$, expected regret to either fixed expert is at most

$$
 \tfrac12\left(|D_n|-\sum_{j=1}^n D_{j-1}d_j/F_{j-1}\right)
 \le\tfrac12\left(1+\sum_{j=1}^n j^{-1/2}\right)\le\sqrt n.
$$

Here $F_n\ge |D_n|$. Moving $F_n-F_0$ to the other side leaves **plus** $F_0=1$, and the sum is at most $1+\int_1^n x^{-1/2}\,dx=2\sqrt n-1$. A minus sign would give zero at $n=1$ even though $(1,0)$ costs $1/2$. Equal losses contribute zero difference. The empty-list bound is zero.

Choose one hindsight expert on the fixed table, breaking ties by index, **before** averaging over the tape. Sum the bound against that same expert across the $W$ lists of sizes $n_c$. Cauchy–Schwarz gives $\sum_c\sqrt{n_c}\le\sqrt{WT}$ since every decision is assigned once. As a sign check, expanding the global regret directly replaces the sum of the local absolute differences of totals by the absolute value of their sum, which can only decrease it. This is not a pathwise guarantee for sampled actions.

## 4. What follows from the literature?

**Independent derivation of the aggregation.** Use rewards $1-\ell$, a constant context, both static experts and full labeled feedback. The comparator and end timing are those of Joulani et al., §2, p. 2. Their §3.1 and Theorem 1 with proof note 2 (pp. 4–5) require a concave nondecreasing base bound vanishing at zero, and delays independent of predictions for the transfer.[10]
Fixed delays and the specified tie rule give exactly the prediction-independent lists used there. Take $\tau_s=b_s-s$ and $f(x)=\sqrt x$ by §3 above. Their first bound becomes $W f(T/W)=\sqrt{TW}$ with no random-delay averaging. No i.i.d. delay estimate is needed.

The added substitution is the pending-set indicator in the graph dual. Together the two published results and a square-root base learner give the rate directly. This is **not** an independently new upper-bound algorithm. The graph algorithm itself uses the graph and combines weighted orders (Algorithm 1 and Theorem 3, pp. 7–8); its $O(UB(S)\sqrt{\log K})$ guarantee is not a guarantee for this implementation.[2]

Three nearby comparisons do not replace that transfer:

- Epstein and Levy, author text pp. 1–2 and Theorem 5 pp. 8–9, compare color count with offline optimum on arriving intervals. Their unit-interval lower bound starts with identical requests. We have one new left endpoint per decision, hidden ends and a loss comparator, not their competitive ratio.[3]
- Li and Li (v1, pp. 1–2, (1)) prescribe a known directed graph of observations, not a choice of causal assignment policy with unknown endpoints.[9]
- Ryabchenko, Attias and Roy (v2, §5.1 p. 8, Algorithm 1 and Corollary 5.3) feed gradients in observation order to one base state. Even though the sum of delays here is $\sum_t G_t\le T(W-1)$, a total-delay rate for a shared state does not prove an isolated guarantee.[13]

## 5. Matching the lower bound

Restrict to $T=m^2$ for integer $m\ge16$ and the pointwise cap $UB(S)\le2\sqrt T$. Let $v_T$ be the infimum over legal randomized isolated learners of the supremum over these fixed inputs of expected regret. The [selected-history proof](selected-view-hazard.md) gives a single law on these inputs per horizon with mean regret at least $T^{3/4}/320$ against each learner. Averaging gives a possibly **different** fixed input for each learner. The upper rule is one member of that same class and works uniformly. Thus

$$
 T^{3/4}/320\le v_T\le\sqrt{2}\,T^{3/4}.
$$

This settles the worst-case order under the cap, not the optimal constant, a matching lower bound on each graph, or the minimax rate with pooled feedback. The two checks of width and aggregation are by the same integrator, not independent peer review or a formal verification. Priority for the restricted lower bound remains open.

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[3] https://math.haifa.ac.il/lea/cibbsr.pdf
[9] https://arxiv.org/pdf/2612.33697v1
[10] https://proceedings.mlr.press/v28/joulani13.pdf
[13] https://arxiv.org/pdf/2602.02634v2
