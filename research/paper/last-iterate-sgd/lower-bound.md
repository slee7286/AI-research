# A summability threshold for the movement argument

No deterministic step schedule guarantees an almost-sure last-iterate gap of order $(\log n/n)^{1/4}$ on every instance in the conditional second-moment model below. Even allowing a finite random constant does not suffice. We prove this by forcing larger gaps infinitely often on **one** instance per schedule. A series test identifies exactly when the finite-energy branch of this argument has the low-movement times it needs. The [companion upper bound](upper-bound.md#theorem) establishes attainability for every strictly larger logarithmic power.

## Theorem

Let $(L_n)_{n\ge1}$ be any positive finite nondecreasing sequence. For an infinite deterministic sequence of finite steps $a_k\ge0$ put

$$
B_n=(L_n/n)^{1/4},\qquad w_n=\frac1{nL_n},\qquad
S_n=\sum_{1\le k<n}a_k,\qquad E=\sum_{k\ge1}(a_k/B_k)^2.
$$

**Movement.** The series $\sum_n w_n$ diverges if and only if every such sequence with $E<\infty$ satisfies $\liminf_n B_nS_n=0$.

**Last-iterate lower bound.** Suppose $\sum_n w_n=\infty$ and $L_n/n$ is eventually nonincreasing to zero. Let $D=[0,1]^2$, $x_1=(1,0)$. For every such step sequence, with no restriction on $E$, there is one convex, nonsmooth, globally 1-Lipschitz $f:\mathbb R^2\to\mathbb R$ and one oracle protocol for which

$$
x_{k+1}=\Pi_D(x_k-a_k g_k),\qquad
\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k),\qquad
\mathbb E[\|g_k\|_2^2\mid\mathcal F_k]\le2,
$$

and, writing $\Delta_n=f(x_n)-\min_D f$,

$$
\mathbb P\left(\Delta_n\ge B_n/2\ \text{infinitely often}\right)=1.
$$

Projection is Euclidean. The oracle can see the current step; $\mathcal F_k$ contains the history before its response. The instance may depend on the entire deterministic schedule but not on a stopping horizon or on the realized trajectory. In particular, this is not one instance against every adaptive policy. We do not require identically distributed sample losses or almost-sure boundedness of the oracle.

## Proof

### The movement criterion

Suppose $E<\infty$ and $W_N=\sum_{n=1}^N w_n\to\infty$. Interchanging finite sums gives

$$
\sum_{n=1}^N w_nB_nS_n
=\sum_{k=1}^{N-1}\frac{a_k}{B_k}\left(B_k\sum_{n=k+1}^N n^{-5/4}L_n^{-3/4}\right)
\le 4\sqrt{E W_N}.
$$

Indeed $L_n$ increases, so the coefficient in parentheses is at most $B_k L_k^{-3/4}\int_k^\infty t^{-5/4}dt=4\sqrt{w_k}$ for every $k$; apply Cauchy–Schwarz. Dividing by $W_N$ rules out any eventual positive lower bound on $B_n S_n$.

Conversely, if $\sum_n w_n<\infty$, take $a_k=1/(k B_k)$. Then $(a_k/B_k)^2=w_k$, so $E<\infty$. For $n\ge2$ and $\lceil n/2\rceil\le k<n$, the ratio $B_n/B_k=(kL_n/(nL_k))^{1/4}$ is at least $2^{-1/4}$. Therefore

$$
B_n S_n\ge 2^{-1/4}\sum_{k=\lceil n/2\rceil}^{n-1}1/k
\ge 2^{-1/4}\frac{\lfloor n/2\rfloor}{n-1}\ge 2^{-5/4}.
$$

This proves the movement equivalence without a decay assumption. The [upper bound by localization](upper-bound.md#sufficiency-by-localization) separately analyzes this same schedule when $L_n/n$ is eventually nonincreasing to zero.

### Finite energy: choose the times before the objective

For the SGD assertion assume divergent mass, $B_n\to0$ and $B_{k+1}\le B_k$ eventually. The energy at **this** scale selects the instance before the first draw. Suppose first that $E<\infty$.

Let $M=\max(1,\sup_k a_k)<\infty$, since $a_k\le\sqrt E B_k$. For $r_j=4^{-j}$, $j\ge1$, choose strictly increasing $n_j$ so that $m_j=B_{n_j}/r_j$ satisfies

$$
M m_j\le r_j/8,\qquad m_j S_{n_j}\le r_j/16,\qquad m_j\le m_{j-1}/2\quad(j>1\text{ for the last inequality}).
$$

At each stage the first and third constraints hold on a whole tail because $B_n\to0$. On that tail choose an index with $B_n S_n\le r_j^2/16$ for the second. This defines the entire sequence before the run.

Set $h(t)=m_j$ on $(r_j/2,2r_j]$, $h(t)=m_1$ above $2r_1$, and $h(t)=0$ for $t\le0$. The bands meet without overlap. This nondecreasing selection takes values in $[0,1]$. Its integral $f(t,s)=\int_0^t h(u)\,du$ is convex and 1-Lipschitz, with a kink at $r_1/2$ and minimum zero on $D$. Monotonicity gives a supporting slope $h(t)$ even at a jump. Use the deterministic oracle $(h(t),0)$, whose squared norm is at most one.

Write $x_k=(t_k,0)$. For every feasible $t$, $a_k h(t)\le t/4$ by the first constraint, so projection is inactive. Fix $j$. If $t_k$ first enters $[0,2r_j]$ by time $n_j$, it enters above $3r_j/2$. Its subsequent displacement through time $n_j$ is at most $m_jS_{n_j}\le r_j/16$. Thus $t_{n_j}>r_j$, also true if no entry occurred. Integrating over $(r_j/2,r_j]$ gives $\Delta_{n_j}\ge m_j r_j/2=B_{n_j}/2$ for every $j$.

### Infinite energy: a single adverse response suffices

Suppose $E=\infty$. Use $f(t,s)=|t|$. This function is convex, globally 1-Lipschitz and nonsmooth at zero. The vector $(1,0)$ is a subgradient on the entire box, including its left face. The second coordinate stays zero; the first coordinate is the gap.

Take a sequence of independent uniform random variables $U_k$ on $[0,1]$, with $\mathcal F_k=\sigma(U_1,\ldots,U_{k-1})$. Set $g_k=(G_k,0)$. For $a_k=0$ take $p_k=0$ and $G_k=1$. Otherwise, abbreviating $r=B_k/a_k$, use

$$
p_k=\frac{1}{1+(1+r)^2},\qquad
G_k=\begin{cases}-r& U_k<p_k,\\ (1+p_k r)/(1-p_k)&U_k\ge p_k.\end{cases}
$$

The iterates are measurable with respect to the pre-response history by induction. With $d=1+r$, the two values are $1-d$ and $1+1/d$, with probabilities $1/(1+d^2)$ and $d^2/(1+d^2)$. Thus the conditional mean is one and the conditional second moment is

$$
\frac{(1-d)^2+(d+1)^2}{1+d^2}=2.
$$

At zero steps the second moment is one. The law is fixed before iteration. Even a convex sample-loss representation is available: $|t|+(G_k-1)t$ has conditional mean $|t|$ at every fixed input and admits the indicated subgradient at the query point.

On $A_k=\{U_k<p_k\}$ the pre-projection first coordinate becomes $t_k+B_k$. Once $B_k\le1$, clipping it to $[0,1]$ leaves at least $B_k$, even at saturation. Also, for all steps,

$$
p_k=\frac{a_k^2}{a_k^2+(a_k+B_k)^2}\ge \frac15\min\{1,(a_k/B_k)^2\},
$$

since the denominator is at most $5\max\{a_k^2,B_k^2\}$. If infinitely many terms are truncated, the truncated sum diverges; otherwise its tail equals the original tail. Thus $\sum_k p_k=\infty$. The events $A_k$ are independent because their thresholds are deterministic. By the second Borel–Cantelli lemma they occur infinitely often almost surely. At these late updates $\Delta_{k+1}\ge B_k\ge B_{k+1}$.

### Passing to the endpoint

This proves the lower bound. For the single-log corollary take $\ell(t)=\log(e+t)$, $q(t)=\log(e+\ell(t))$ and $L(t)=\ell(t)q(t)$. Then $L$ increases, $L(t)=o(t)$ and $tL'(t)/L(t)<2/\ell(t)$, so $L(t)/t$ eventually decreases. The decreasing function $1/(tL(t))$ dominates $(\log q(t))'=1/((e+t)(e+\ell(t))q(t))$. Hence $W_N\ge\log q(N+1)-\log q(1)\to\infty$. On the arbitrarily late indices supplied by the theorem, writing $\ell_n=\ell(n)$ and $q_n=q(n)$,

$$
\frac{\Delta_n}{(\log n/n)^{1/4}}\ge\frac12\left(\frac{\ell_n}{\log n}q_n\right)^{1/4}\longrightarrow+\infty.
$$

The conclusion holds on the same probability-one event for all finite constants.

## Scope and credit

The plateau construction and step-aware shock method build on Ou, Paudice and Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, §3.1 and Appendix E.[1]
Their Theorem 4.1 puts the instance before the predictable policy and excludes negative logarithmic powers at polynomial exponent $-1/4$; Theorem 4.2 gives an upper guarantee with logarithmic power $1/2+\eta$, $\eta>0$.[1]
For deterministic schedules the iterated-log corollary rules out big-O at log power $1/4$. For $L_n=(\log(e+n))^{4p}$ with $p\ge0$, the integral test gives divergent mass exactly when $p\le1/4$. Above that threshold the displayed counter-schedule defeats the movement argument and [achieves little-o](upper-bound.md#logarithmic-consequence).

At its own scale the lower bound alone excludes only little-o. For any admissible divergent scale, the [enlargement lemma](../../proofs/tail-capped-enlargement.md) gives an admissible $M$ with divergent mass and $M_n/L_n\to\infty$. Apply the argument once with $M$ throughout, including in the energy split. Along the resulting witnesses the ratio to $B_n$ is at least $(M_n/L_n)^{1/4}/2$. This proves the infinite-limsup converse in [Theorem 1](README.md) on one fixed instance per schedule.

The low-movement implication also follows from the classical discrete two-weight Hardy inequality with $p=q=2$, input weights $B_k^{-2}$ and output weights $w_n B_n^2$.[2] That operator bound holds even when the mass is finite; the test schedule supplies the converse for the liminf. Finite energy need not give small movement at the prescribed times in (E.1) of [1]. Instead choose the times first and set each plateau height to its target gap scale divided by its radius. See the [single-log reconstruction](../../proofs/fixed-instance-audit.md), [iterated-log audit](../../proofs/iterated-log-transfer.md) and [independent block checks](../../proofs/weighted-movement.md). We do not claim a new Hardy inequality or noise mechanism.

## Sources
[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf (Okpoti, Persson and Wedestig, pp. 237–238, (1.3), (1.5), (1.9); Theorem 1(i) and Remark 1, pp. 240–241.)
