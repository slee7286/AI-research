# An exact movement test and a one-way implication for SGD

ICML · `last-iterate-sgd` · [D3 trial](../experiments/weighted-movement-threshold.md) · 2026-12-26 · written proof, level 2.

## 1. What is exact?

Let $0<L_1\le L_2\le\cdots$ be finite. For positive integers define

$$
B_n=(L_n/n)^{1/4},\qquad w_n=1/(n L_n),\qquad
S_n=\sum_{1\le k<n}a_k,\qquad E=\sum_{k\ge1}(a_k/B_k)^2.
$$

**Movement theorem.** The following are equivalent:

1. $\sum_n w_n=\infty$.
2. For every infinite deterministic sequence of finite $a_k\ge0$ with $E<\infty$, $\liminf_n B_n S_n=0$.

This part needs neither slow variation nor monotonicity or decay of $B$.

**SGD consequence.** Now require that $L_n/n$ is eventually nonincreasing and tends to zero. If 1 holds, then for every such deterministic step sequence, **including those with infinite energy**, there is one fixed instance, chosen after the steps but before iteration, such that

$$
\Pr\{\Delta_n\ge B_n/2\text{ infinitely often}\}=1.
$$

Here $D=[0,1]^2$, $X_1=(1,0)$, $X_{k+1}=\Pi_D(X_k-a_k g_k)$ with Euclidean projection, and $\Delta_n=f(X_n)-\min_D f$. The objective is globally convex, nonsmooth and 1-Lipschitz on $\mathbb R^2$. The protocol is allowed to depend on time and the step. Given pre-response history $\mathcal F_k$ including the step and iterate, $\mathbb E[g_k\mid\mathcal F_k]\in\partial f(X_k)$ and $\mathbb E[\|g_k\|_2^2\mid\mathcal F_k]\le2$. There is no converse here for the optimization problem.

**Strongest objection: is this just Hardy plus a known lower bound?** Ou, Paudice and Wang (OPW), arXiv:2611.24151v1, pp. 3–4 (2.1), Definitions 2.1–2.2 and p. 10 Assumption 6 use the same pre-response timing, conditional moment convention and projected last gap.[1] The history listed only v1 at inspection.[3] Their Theorem 4.1 fixes a different box, objective and protocol **before** every finite predictable policy and excludes little-o at $n^{-1/4}\log(e+n)^{-p}$ for every $p>0$. The proof gives infinite limsup there. Theorem 4.2 uses deterministic anytime steps for an upper rate with log power $1/2+\eta$, $\eta>0$, and shifted index.[1] Neither statement gives this scale criterion. Even the scalar envelope $n^{-1/4}/\log\log(e^e+n)$ meets both rate comparisons but is little-o at $L=1$; this separates statements, not instances.

OPW §3.1 p. 7 and Appendix E pp. 35–38 (E.1)–(E.3) set the profile and test times first. Their shock is calibrated after step choice in (E.4)–(E.9), (E.11); Lemma E.3 (E.10) controls the strict prefix under finite $\sum_k\sqrt{k}\,a_k^2$, leading to (E.12)–(E.13).[1] For growing $L$ our energy need not imply theirs, and a lower limit of zero need not hold at those times (see the [fixed-clock obstruction](fixed-instance-audit.md#falsifying-the-fixed-clock-shortcut)). The Hardy criterion already supplies the forward estimate (§3). Its operator bound holds on **both** sides of the mass threshold; the converse here tests a different assertion. It needs only an explicit schedule. The SGD mechanisms are inherited via [D2](iterated-log-transfer.md); their combination with this threshold is a candidate synthesis, not a claim of priority.

## 2. Divergence forces late witnesses

Write $W_N=\sum_{n=1}^N w_n$. For every $k\ge1$, monotonicity of $L$ and the decreasing integral comparison give

$$
B_k\sum_{n>k}w_n B_n
\le B_k L_k^{-3/4}\sum_{n>k} n^{-5/4}
\le B_k L_k^{-3/4}\int_k^\infty t^{-5/4}\,dt
=4\sqrt{w_k}.
$$

The tail starts at $k+1$; the integral starts at $k$. At a finite cutoff, interchange the two sums and apply Cauchy–Schwarz:

$$
0\le\sum_{n=1}^N w_n B_n S_n
=\sum_{k=1}^{N-1}\frac{a_k}{B_k}\left(B_k\sum_{n=k+1}^N w_nB_n\right)
\le4\sqrt{E W_N}.
$$

At $N=1$ both sums vanish. For finite $E$ and divergent mass, divide by $W_N$. If $B_n S_n\ge\epsilon>0$ for all $n$ after some index, the average would have lower limit at least $\epsilon$, not zero. Thus there is a strictly later witness below every positive tolerance after every cutoff. This does not assert convergence to zero.

## 3. Independent forward checks

**Dyadic proof, without the integral test or Hardy.** Let $I_i=\{2^i,\ldots,2^{i+1}-1\}$ and $z_i^2=\sum_{k\in I_i}(a_k/B_k)^2$ with $z_i\ge0$. For $i<j$ we have $\sum_{k\in I_i}B_k^2\le 2^{i/2}L_{2^j}^{1/2}$. Blockwise Cauchy–Schwarz gives

$$
\frac{B_{2^j} S_{2^j}}{\sqrt{L_{2^j}}}
\le\sum_{i<j} 2^{-(j-i)/4} z_i.
$$

With $H=\sum_{h\ge1}2^{-h/4}<\infty$, squaring costs at most $H\sum_{i<j}2^{-(j-i)/4}z_i^2$ by weighted Cauchy–Schwarz. Summing first up to a finite $j$ and then taking the limit bounds the sum of the squared left sides by $H^2 E$. Also

$$
\frac{1}{2L_{2^{i+1}}}\le\sum_{k\in I_i} w_k\le\frac1{L_{2^i}}.
$$

Thus divergence makes $\sum_j1/L_{2^j}$ infinite. An eventual positive lower bound for $B_{2^j}S_{2^j}$ is impossible. This gives witnesses among powers of two, not at every prescribed sparse subsequence. As a check on the tail coefficient itself, shells $2^i k<n\le2^{i+1}k$ cost at most $2^{-i/4}\sqrt{w_k}$ each after multiplication by $B_k$.

**Prior implication.** Okpoti, Persson and Wedestig pp. 237–238, (1.3), (1.5), (1.9), and pp. 239–241, (2.1), Theorem 1(i), Remark 1(i)* give the inclusive two-weight Hardy test; take $s=p=q=p'=2$ and the endpoint constant in (1.9).[2] Use positive input weights $v_k=B_k^{-2}$ and output weights $u_n=w_nB_n^2=n^{-3/2}L_n^{-1/2}$. For every $m\ge1$,

$$
\sum_{n\ge m}u_n\le\frac{3}{\sqrt{mL_m}},\qquad
\sum_{k\le m}v_k^{-1}\le 2\sqrt{m L_m},
$$

by taking the first term plus an integral and using monotonicity. Hence $A_2^2\le6$ and the norm is at most $2A_2$. Nonnegative inputs give $S_n\le S_{n+1}$; the **latter** is the inclusive prefix. Thus $\sum_n w_n(B_n S_n)^2\le\sum_n u_n S_{n+1}^2\le24E$. This too forces the liminf when the weight sum diverges. No imported operator estimate is needed in §2.

## 4. Convergence gives a counter-schedule

Suppose $\sum w_k<\infty$. The finite positive steps $a_k=1/(k B_k)$ satisfy

$$
(a_k/B_k)^2=1/(k^2 B_k^4)=1/(k L_k)=w_k.
$$

For every $n\ge2$ and $\lceil n/2\rceil\le k<n$, we have $B_n/B_k=(kL_n/(nL_k))^{1/4}\ge2^{-1/4}$. Consequently

$$
B_n S_n=\sum_{k<n}\frac{B_n}{kB_k}
\ge 2^{-1/4}\frac{\lfloor n/2\rfloor}{n-1}\ge2^{-5/4}.
$$

For odd $n$ the fraction equals $1/2$; for even $n$ it exceeds $1/2$. This covers $n=2$ and does not use the current step.

**Independent block check.** The mass bounds in §3 imply $\sum_i1/L_{2^i}<\infty$ in this case. On $I_i$, $a_k= k^{-3/4} L_k^{-1/4}$, so its energy on that block is at most $1/L_{2^i}$. For $2^j\le n<2^{j+1}$, $j\ge1$, the entire preceding block $I_{j-1}$ belongs to the prefix. There $k/n\ge1/4$ and $\sum_{k\in I_{j-1}}1/k\ge1/2$. This yields $B_n S_n\ge4^{-1/4}/2$ even between dyadic endpoints.

This settles necessity **for movement**. On this schedule the joint smallness required below fails. Also, the specific adverse events of §6 have $p_k\le(a_k/B_k)^2$ and hence summable probabilities: a union bound on each tail rules out their recurrence. Neither observation controls every alternative source of large gaps.

## 5. Finite energy: a single staircase

Assume divergent mass and the clock hypotheses of the SGD consequence. Recompute $E$ for this $B$. If $E<\infty$, set $M=\max(1,\sqrt E\sup_k B_k)$, finite since $B_n\to0$. Each $a_k\le M$. For $r_j=4^{-j}$, $j\ge1$, choose increasing positive $n_j$ with

$$
B_{n_j}\le r_j^2/(8M),\qquad B_{n_j}S_{n_j}\le r_j^2/16,
\qquad B_{n_j}\le B_{n_{j-1}}/8\quad(j>1\text{ for the last constraint}).
$$

The first and last hold on a common tail at each stage, and §2 supplies the middle condition after that cutoff. Define $m_j=B_{n_j}/r_j$. Then $0<m_{j+1}\le m_j/2$, $M m_j\le r_j/8$ and $m_j S_{n_j}\le r_j/16$. The entire infinite profile is now fixed using only deterministic data, even for the zero schedule or one with large early spikes.

Let $h=0$ on $(-\infty,0]$, $h=m_j$ on $(r_j/2,2r_j]$, and $h=m_1$ above $2r_1$. The inner band owns the shared endpoint since $2r_{j+1}=r_j/2$. Thus $h$ is nondecreasing, Borel and lies in $[0,1]$. Put $f(t,s)=\int_0^t h(u)\,du$. Integration on each side of $t$ gives $f(y,z)\ge f(t,s)+h(t)(y-t)$ including at jumps. This proves convexity and validates the deterministic response $(h(t),0)$, whose squared norm is at most one. The objective is globally 1-Lipschitz, has minimum zero on $D$ and unequal one-sided slopes at $r_1/2$.

At each feasible $t$ the displacement $a_k h(t)$ is at most $t/4$: on band $i$ it is at most $r_i/8$; the same conclusion holds above the top band and at zero. Writing $X_k=(t_k,0)$, projection is inactive and $3t_k/4\le t_{k+1}\le t_k$. Fix $j$. If the first entry into $[0,2r_j]$ occurs at $\tau\le n_j$, it is from above since $t_1=1>2r_j$. Thus $t_\tau>3r_j/2$. Every later slope is at most $m_j$, so

$$
t_{n_j}\ge t_\tau-m_j\sum_{\tau\le k<n_j}a_k>3r_j/2-r_j/16=23r_j/16>r_j.
$$

The sum is empty for entry exactly at $n_j$. Without entry $t_{n_j}>2r_j$. Either way the entire interval $(r_j/2,r_j]$ contributes, giving $\Delta_{n_j}\ge m_jr_j/2=B_{n_j}/2$ on this one trajectory.

## 6. Infinite energy: the post-update gap

If $E=\infty$, instead take $f(t,s)=|t|$. It meets the objective requirements, with $(1,0)$ a subgradient throughout $D$, including $t=0$. Take independent uniform coordinates $U_k$ on the countable unit-interval product, $\mathcal F_k=\sigma(U_i:i<k)$ (the schedule is deterministic). The update is measurable, so $X_k$ is pre-response measurable by induction. Use $g_k=(G_k,0)$ with

$$
p_k=\frac{a_k^2}{a_k^2+(a_k+B_k)^2},\qquad A_k=\{U_k<p_k\}.
$$

At $a_k=0$, $A_k$ is empty and $G_k=1$. Otherwise put $d=1+B_k/a_k$, and use $G_k=1-d$ on $A_k$, $1+1/d$ elsewhere. These finite responses are drawn with conditional probabilities $1/(1+d^2)$ and $d^2/(1+d^2)$. The centered mean is $(-d+d^2/d)/(1+d^2)=0$ and the centered second moment is $(d^2+1)/(1+d^2)=1$. Hence conditional mean one and **raw** second moment two (one at zero). Fresh uniforms do not make the sample-loss law stationary.

The denominator of $p_k$ is at most $5\max(a_k^2,B_k^2)$, so $p_k\ge\min(1,(a_k/B_k)^2)/5$. This covers arbitrary large steps. Infinitely many capped terms imply divergence, and otherwise only a finite prefix changes. For any $m\le N$, earlier misses are $\mathcal F_N$-measurable, and the thresholds deterministic. Iterating conditional expectation,

$$
\Pr\left(\bigcap_{k=m}^N A_k^c\right)=\prod_{k=m}^N(1-p_k)\le \exp\left(-\sum_{k=m}^N p_k\right)\to0.
$$

A countable union over $m$ shows recurrence almost surely. It is the draws, not the gaps, that are independent. At a late success, $a_k>0$ and $-a_kG_k=B_k$. The actual gap $\Delta_{k+1}=\min(1,t_k+B_k)\ge B_k\ge B_{k+1}$, including at saturation. Here the last two inequalities use respectively decay and eventual monotonicity, not smooth interpolation. In particular a finite initial increase or $B_1>1$ causes no problem. Only this branch uses monotonicity of the clock.

## 7. Consequences and limits

The schedule fixes the branch once, hence the probability-one event refers to one instance. The conclusion excludes little-o at $B$, **not** big-O there by itself. If a smaller positive target $b$ satisfies $B_n/b_n\to\infty$, the very same witnesses force infinite limsup at $b$. Unboundedness only away from the witnesses would not suffice.

- For $\ell(t)=\log(e+t)$, $q(t)=\log(e+\ell(t))$, take $L(t)=\ell(t)q(t)$. It increases, $L(t)=o(t)$, and $tL'(t)/L(t)<2/\ell(t)$, so the clock eventually decreases. The decreasing mass density $1/(tL(t))$ dominates $(\log q(t))'=1/((e+t)(e+\ell(t))q(t))$. Integration from 1 to $N+1$ proves divergence. Since $L_n/\log n\to\infty$, this recovers D2's infinite single-log limsup without varying the instance.
- For $L_n=(\log(e+n))^{4p}$, $p\ge0$, the ratio $L(t)/t$ tends to zero and eventually decreases since $tL'(t)/L(t)\le4p/\ell(t)$. Comparing with $1/(n(\log n)^{4p})$ on the tail and substituting $u=\log t$ in the integral gives divergence exactly for $p\le1/4$. Above this exponent §4 defeats the universal movement implication, not every SGD lower bound. No matching schedule guarantee follows.

**Dependency check.** §§2 and 4 prove the equivalence; §3 is an alternate derivation, not a necessary import. §§5–6 supply the transfer. The independent checks here are by the integrator, not a separate proof review. [CriticalMovement](CriticalMovement/Statement.lean) uses a specific single-log scale. [StaircaseBarrier](StaircaseBarrier/Statement.lean) assumes the bounded steps and joint witnesses proved above. [ProjectedShock](ProjectedShock/Statement.lean) assumes the late clock and events; event $i$ is $A_{i+1}$ and output time $i+2$. No existing formal receipt establishes this equivalence, constructs the conditional oracle or composes the theorem. The schedule must be deterministic; random-path selection, a common hard instance, irregular scales outside the hypotheses and optimal rates remain open.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[3] https://arxiv.org/abs/2611.24151
