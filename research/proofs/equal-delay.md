# Equal delay, different regret: audit of a prior implication

COLT comparison, 25 December 2026. [Trial](../experiments/colt-equal-delay-graph-implication.md) · [source versions and digests](../experiments/colt-equal-delay-graph-implication-sources.json). Written specialization (level 2), not a new theorem or a Lean certificate.

**Decision.** Retire the separation as a standalone contribution. The fixed-graph bounds of Gatmiry and Schneider suffice; they need not have printed this particular pair side by side.[1][2]

## 1. Match the games

Let $m\ge 2$ be even, $T=m^2$, $K=2$. Fix the integer schedule $0\le d_s\le T-s$ **before** taking either extremum. All times run from 1 to $T$. For $r_s=s+d_s$ and $S_t=\{s:r_s<t\}$, let

$$
R(d)=\inf_{\pi\text{ told }d}\sup_{\ell\in([0,1]^2)^T}
\left(\mathbb E_\pi\sum_{t=1}^T\ell_{t,I_t}-\min_{i\in\{1,2\}}\sum_{t=1}^T\ell_{t,i}\right).
$$

The learner predicts $I_t$ **before** all arrivals at the end of $t$. Only labeled full vectors are revealed, no immediate side channel for a pending loss. Losses are oblivious; the expectation is over private coins. We are not taking a worst case over schedules of cost $D$.

Gatmiry and Schneider specify the graph in advance, allow a simplex action based on the visible losses and use worst-case linear regret against one fixed action (v1 pp. 1, 4, §§2.1–2.2, (1); proceedings PDF pp. 1, 4–5).[1][2]
An edge points from $s$ to $t$ when $s\in S_t$. All edges point forward and visibility persists: if $u\in S_s$ and $s\in S_t$ then $r_u<s<t$. Thus both graphs are transitive even if arrivals are out of order. The learner can reconstruct all earlier observations and their timing from $d,S_t,\ell_{S_t}$. Integrating out its random tape therefore gives a function of these data into the simplex, with the same expected loss separately on every fixed sequence. Conversely sample each simplex action; linearity and the fixed loss sequence preserve the value. The best simplex comparator is attained at a vertex. We do not need the supremum to be attained. Both directions of the published comparison apply to the same information model.

## 2. Two schedules

Write $h=m/2$, $L=m(m-1)$ and $N=T-h$.

- **A, delayed prefix:** $d_s=L$ for $s\le h$, zero otherwise. The last prefix arrival is $L+h=T-h$. Total delay is $hL$. At the start of $h+1$ all $h$ prefix vectors are missing since $L+1\ge h+1$; an immediate suffix vector is never pending at a later prediction. Peak $h$.
- **B, batches:** $r_s=m\lceil s/m\rceil$. No arrival exceeds $T$. Each block contributes $(m-1)+\cdots+0$, hence total delay $m^2(m-1)/2=hL$. The $i$th prediction in a block lacks precisely the previous $i-1$ vectors in that block. Peak $m-1$.

At $m=2$ the peaks coincide and both budgets are 2. Different peaks are not needed for any finite-size inference and occur for even $m\ge4$. The ratio claim is asymptotic.

## 3. What is imported

Use natural logarithms. An order is a sequence in which every later node sees every earlier node. Let $U(S)$ be the minimum of $\sum_C\|\lambda_C\|_2$ over nonnegative weights supported on maximal orders $C$, summing to one at each node. Its dual maximizes $\sum_t\mu_t$ for nonnegative $\mu$ with $\sum_{t\in C}\mu_t^2\le1$ for every order (v1 pp. 5, 7, (3), (7), Theorem 2; proceedings pp. 6, 8, Theorem 4).[1][2]
Only weak duality is needed: expand $\sum_t\mu_t=\sum_C\langle\mu,\lambda_C\rangle$ and apply Cauchy–Schwarz in each order. Any partition into orders is a primal certificate: extend each to a maximal order, assign unit mass only on original nodes, and merge coincident extensions using the triangle inequality. A singleton need not itself be maximal.

- **Upper, existence.** Theorem 1's proof and Corollary 1 (v1 pp. 6, 8; proceedings Theorem 3, pp. 7–8 and Corollary 8, p. 10) give an upper rate $O(U(S)\sqrt{\log K})$ for any given graph. The proof uses coefficient 2 and the weighted Hedge guarantee of Lemma 1.[1][2]
- **Lower, transitive graphs.** Theorem 7 (v1 pp. 12–13; proceedings Theorem 15, pp. 17–18) gives at least $U(S)/50$ for **every** learner on **each** transitive graph. It uses two coordinates, with a loss law independent of learner actions. There is no growing expert pool or extra horizon logarithm here.[1][2]

**Specialization.** On A the suffix is an order. Use it and $h$ singleton orders, so $U_A\le h+\sqrt N\le3m/2$. Uniform dual weight $1/m$ gives $U_A\ge m$. On B, $S_t$ comprises exactly blocks strictly before block $\lceil t/m\rceil$. Every order contains at most one vertex per block, so $\mu_t=1/\sqrt m$ is feasible and sums to $m^{3/2}$. This is the batch witness in the proof of v1 Theorem 8 (p. 15; proceedings Theorem 17, p. 19), checked here with explicit one-based endpoints. That theorem compares two programs on one graph; it is **not** the regret lower bound.[1][2]
Partitioning by position within a block gives $m$ orders of size $m$, so $U_B=m^{3/2}$. Consequently

$$
R(A)\le 3m\sqrt{\log 2},\qquad R(B)\ge m^{3/2}/50,\qquad
\frac{R(B)}{R(A)}\ge\frac{\sqrt m}{150\sqrt{\log 2}}.
$$

In fact $R(A)=\Theta(m)$ and $R(B)=\Theta(m^{3/2})$ by the reverse bounds. This uses **one upper and one lower** for the separation, not merely unequal upper bounds.

## 4. Check the proof details that affect the implication

**Upper.** Algorithm 1 line 2 prints $\sqrt{Q\log K}$ for $Q=\sum_t\lambda_{C,t}^2$, whereas Lemma 1 and the proof require inverse scaling in $\sqrt Q$ (v1 pp. 4, 6; proceedings pp. 5, 7–8).[1][2]
Use the existence bound, not that literal pseudocode. For each nonzero row take $\eta=\sqrt{\log K/Q}$. On that order, exponential weights sees all earlier scaled losses $z_t=\lambda_{C,t}\ell_t$. For its weights $w$ and normalized action $x$, $\log(\sum_i x_i e^{-\eta z_{t,i}})\le-\eta\langle x,z_t\rangle+\eta^2\lambda_{C,t}^2/2$ by $e^{-u}\le1-u+u^2/2$ for $u\ge0$. Telescope the log total weight from equal unit weights and lower-bound final weight by the term of any fixed expert. Its regret bound is $\log K/\eta+\eta Q/2\le2\sqrt{Q\log K}$. Mixing the order predictions by $\lambda_{C,t}$ sums these bounds against the **same** comparator. Unavailable vectors need never be read. This recovers the published existence inequality, with no assumption about literal line 2.

**Lower.** Check the constant directly rather than inferring a linear bound on a Gaussian CDF for all shifts from v1 Lemma 9. Theorem 7's construction uses intervals of length $\mu_t^2$ and drift of magnitude $1/4$ (v1 pp. 12–13, 16; proceedings pp. 17–18, 20).[1][2]
For B and the displayed dual witness, each block $j$ uses the same interval $((j-1)/m,j/m]$ throughout, taking the maximum over no predecessors to be zero. Conditional on a uniform hidden bit $b\in\{-1,1\}$, the standardized increments $Z_j$ are independent normals of variance one and mean $b/(4\sqrt m)$. The two losses throughout block $j$ are $(\mathbf{1}\{Z_j\ge0\},1/2)$. Independence of the current increment from visible data holds **given the bit**, not necessarily marginally.

Compare to the single expert chosen by the bit: expert two for $b=1$, one otherwise. Even a test given all $m$ real increments cannot have error below $\Phi(-1/4)>1/4$: the log likelihood ratio is $\sum_j Z_j/(2\sqrt m)$, so the optimal equal-prior test takes the sign of that sum. Any learner's choice at time $t$ is a randomized test with less information. Its expected excess over that bit comparator is its error probability times $\Phi(1/(4\sqrt m))-1/2$, by conditional independence. This bias is at least $\phi(1/4)/(4\sqrt m)>1/(12\sqrt m)$, since the standard normal density decreases on the positive half-line and $e^{-1/32}\ge31/32$. Thus total regret exceeds $m^{3/2}/48$ in expectation. Hindsight only improves the comparator, and averaging selects an oblivious sequence at least this hard for each learner. This verifies the required $1/50$ direction using the source's construction without relying on its final Gaussian constant calculation. The rates need no additional schedule-specific learning theorem.

## 5. Independent checks, not priority evidence

1. **Count missing edges by prediction time.** On A the pending counts rise from 1 to $h-1$ at times 2 through $h$, stay at $h$ for $h+1$ through $L+1$, then fall from $h-1$ to 1 through $L+h$. Both ramps and the plateau give $h(h-1)+h(L+1-h)=hL$. On B, missing pairs are exactly the unordered pairs within each block, oriented earlier to later: $m\binom m2=hL$. The first prediction after a block sees the whole block; its last prediction sees none of it.
2. **A without a graph program.** Ignore the prefix at cost at most $h$ against any one expert. On the suffix predict with first-expert probability $p$ and update by projecting $p-\eta(\ell_1-\ell_2)$ onto the unit interval after receiving each immediate vector. For either comparator $u\in\{0,1\}$ and $g=\ell_1-\ell_2$, projection gives $2\eta g(p-u)\le(p-u)^2-(p_{\rm next}-u)^2+\eta^2$. Sum with $\eta=1/\sqrt N$ to get at most $\sqrt N$ suffix regret.
3. **B without a biased adversary.** Draw independent fair signs $\sigma_j$ before play and repeat $((1+\sigma_j)/2,(1-\sigma_j)/2)$ within block $j$. Each learner pays $T/2$ in expectation; the best expert pays $T/2-m|X|/2$ for $X=\sum_j\sigma_j$. Independence gives $\mathbb E X^2=m$ and $\mathbb E X^4=m+6\binom m2\le3m^2$. Hölder gives $\mathbb E|X|\ge(\mathbb E X^2)^{3/2}/\sqrt{\mathbb E X^4}\ge\sqrt{m/3}$. Some fixed loss sequence therefore forces regret at least $m^{3/2}/(2\sqrt3)$. The same calculation with $T$ independent one-round signs yields a positive $\Omega(m)$ floor on A. No adaptive adversary was used.

**Scope.** These are checks by the integrator, not an independent human audit. The two schedules also differ in maximum individual lag and in delay histogram, so this does not isolate peak overlap as the cause. No conclusion follows about a single strategy not told the schedule, a new optimal algorithm, or the whole literature. See the trial for the budget-bound comparison and reopening rule.

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
