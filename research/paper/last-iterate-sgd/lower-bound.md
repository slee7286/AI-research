# A pathwise obstruction for deterministic step sizes

A deterministic schedule faces two different obstacles. If its steps carry too little normalized energy, a fixed convex function can make progress arbitrarily slow at selected times. Otherwise, a bounded second moment still permits deviations large enough to spoil the last iterate infinitely often. The distinction is made **before** running the algorithm.

## Theorem

Let $D=[0,1]^2$, $x_1=(1,0)$, $L_k=\log(e+k)$ and $b_k=(L_k/k)^{1/4}$, for $k\ge1$. Fix any infinite deterministic sequence of finite real steps $a_k\ge0$. There is one convex, nonsmooth, globally 1-Lipschitz $f:\mathbb R^2\to\mathbb R$ and one oracle protocol for which

$$
x_{k+1}=\Pi_D(x_k-a_k g_k),\qquad
\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k),\qquad
\mathbb E[\|g_k\|_2^2\mid\mathcal F_k]\le2,
$$

and, writing $\Delta_n=f(x_n)-\min_D f$,

$$
\mathbb P\left(\limsup_{n\to\infty}\frac{\Delta_n}{b_n}\ge\frac12\right)=1.
$$

Projection is Euclidean. The oracle can see the current step; $\mathcal F_k$ contains the history before its response. The instance may depend on the entire deterministic schedule but not on a stopping horizon or on the realized trajectory. In particular, this is not one instance against every adaptive policy. We do not require identically distributed sample losses or almost-sure boundedness of the oracle.

## Proof

Set $E=\sum_{k\ge1}(a_k/b_k)^2$. The scale decreases to zero: the derivative of $\log(e+t)/t$ has the sign of $t/(e+t)-\log(e+t)<0$ for $t>0$.

### Finite energy: choose the times before the objective

Suppose $E<\infty$. We recall the movement estimate with the strict prefix $S_n=\sum_{1\le k<n}a_k$. For $w_n=1/(nL_n)$, $W_N=\sum_{n=1}^N w_n\to\infty$ by the integral test. Interchanging finite sums gives

$$
\sum_{n=1}^N w_nb_nS_n
=\sum_{k=1}^{N-1}\frac{a_k}{b_k}\left(b_k\sum_{n=k+1}^N n^{-5/4}L_n^{-3/4}\right)
\le 4\sqrt{E W_N}.
$$

Indeed the coefficient in parentheses is at most $b_k L_k^{-3/4}\int_k^\infty t^{-5/4}dt=4\sqrt{w_k}$; apply Cauchy–Schwarz. Dividing by $W_N$ rules out any eventual positive lower bound on $b_n S_n$.

Let $M=\max(1,\sup_k a_k)<\infty$, since $a_k\le\sqrt E b_k$. For $r_j=4^{-j}$, $j\ge1$, choose strictly increasing $n_j$ so that $m_j=b_{n_j}/r_j$ satisfies

$$
M m_j\le r_j/8,\qquad m_j S_{n_j}\le r_j/16,\qquad m_j\le m_{j-1}/2\quad(j>1\text{ for the last inequality}).
$$

This is possible because the scale is eventually as small as desired and the product $b_n S_n$ is arbitrarily small beyond every cutoff. Set $h(t)=m_j$ on $(r_j/2,2r_j]$, $h(t)=m_1$ above $2r_1$, and $h(t)=0$ for $t\le0$. The bands meet without overlap. This nondecreasing selection takes values in $[0,1]$. Its integral $f(t,s)=\int_0^t h(u)\,du$ is convex and 1-Lipschitz, with a kink at $r_1/2$ and minimum zero on $D$. Monotonicity gives a supporting slope $h(t)$ even at a jump. Use the deterministic oracle $(h(t),0)$, whose squared norm is at most one.

Write $x_k=(t_k,0)$. For every feasible $t$, $a_k h(t)\le t/4$ by the first constraint, so projection is inactive. Fix $j$. If $t_k$ first enters $[0,2r_j]$ by time $n_j$, it enters above $3r_j/2$. Its subsequent displacement through time $n_j$ is at most $m_jS_{n_j}\le r_j/16$. Thus $t_{n_j}>r_j$, also true if no entry occurred. Integrating over $(r_j/2,r_j]$ gives $\Delta_{n_j}\ge m_j r_j/2=b_{n_j}/2$ for every $j$.

### Infinite energy: a single adverse response suffices

Suppose $E=\infty$. Use $f(t,s)=|t|$. This function is convex, globally 1-Lipschitz and nonsmooth at zero. The vector $(1,0)$ is a subgradient on the entire box, including its left face. The second coordinate stays zero; the first coordinate is the gap.

Take a sequence of independent uniform random variables $U_k$ on $[0,1]$, with $\mathcal F_k=\sigma(U_1,\ldots,U_{k-1})$. Set $g_k=(G_k,0)$. For $a_k=0$ take $p_k=0$ and $G_k=1$. Otherwise, abbreviating $r=b_k/a_k$, use

$$
p_k=\frac{1}{1+(1+r)^2},\qquad
G_k=\begin{cases}-r& U_k<p_k,\\ (1+p_k r)/(1-p_k)&U_k\ge p_k.\end{cases}
$$

The iterates are measurable with respect to the pre-response history by induction. With $d=1+r$, the two values are $1-d$ and $1+1/d$, with probabilities $1/(1+d^2)$ and $d^2/(1+d^2)$. Thus the conditional mean is one and the conditional second moment is

$$
\frac{(1-d)^2+(d+1)^2}{1+d^2}=2.
$$

At zero steps the second moment is one. The law is fixed before iteration. Even a convex sample-loss representation is available: $|t|+(G_k-1)t$ has conditional mean $|t|$ at every fixed input and admits the indicated subgradient at the query point.

On $A_k=\{U_k<p_k\}$ the pre-projection first coordinate becomes $t_k+b_k$. Once $b_k\le1$, clipping it to $[0,1]$ leaves at least $b_k$, even at saturation. Also, for all steps,

$$
p_k=\frac{a_k^2}{a_k^2+(a_k+b_k)^2}\ge \frac15\min\{1,(a_k/b_k)^2\},
$$

since the denominator is at most $5\max\{a_k^2,b_k^2\}$. If infinitely many terms are truncated, the truncated sum diverges; otherwise its tail equals the original tail. Thus $\sum_k p_k=\infty$. The events $A_k$ are independent because their thresholds are deterministic. By the second Borel–Cantelli lemma they occur infinitely often almost surely. At these late updates $\Delta_{k+1}\ge b_k\ge b_{k+1}$, proving a lower bound of one in this case. This completes the proof.

## Scope and credit

The plateau construction and step-aware shock method build on Ou, Paudice and Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, §3.1 and Appendix E.[1]
Their Theorem 4.1 puts the instance before the predictable policy and excludes negative logarithmic powers at polynomial exponent $-1/4$; Theorem 4.2 gives an upper guarantee with logarithmic power $1/2+\eta$, $\eta>0$.[1]
The present lower bound at positive power $1/4$ concerns only deterministic schedules. It leaves a logarithmic gap and does not establish optimality. In particular, a positive limsup rules out little-o, not big-O at this scale.

The movement estimate follows from the classical discrete two-weight Hardy inequality with $p=q=2$, input weights $b_k^{-2}$ and output weights $w_n b_n^2$.[2] The schedule matters at the next step. Finite energy need not give small movement at the prescribed times in (E.1) of [1]. Instead, choose the times first and set each plateau height to its target gap scale divided by its radius. With this change, even the continuous interpolation of §3.1 and the clock bound (B.13) of [1] suffice. Rescaling their symmetric shocks around a kink at the center of the box also gives the divergent case. The [alternative proof and fixed-time counterexample](../../proofs/fixed-instance-audit.md) isolate this dependence on the order of choices. We do not claim a new Hardy inequality or noise mechanism.

## Sources
[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf (Okpoti, Persson and Wedestig, pp. 237–238, (1.3), (1.5), (1.9); Theorem 1(i) and Remark 1, pp. 240–241.)
