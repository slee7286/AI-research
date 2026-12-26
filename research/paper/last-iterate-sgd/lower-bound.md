# A pathwise obstruction for deterministic step sizes

No deterministic step schedule guarantees an almost-sure last-iterate gap of order $(\log n/n)^{1/4}$ on every instance in the conditional second-moment model below. Even allowing a finite random constant does not suffice. The key is to force gaps at a larger scale infinitely often on **one** instance, rather than to choose a new instance each time the constant increases.

## Theorem

Let $D=[0,1]^2$, $x_1=(1,0)$. For $k\ge1$ put

$$
\ell_k=\log(e+k),\qquad q_k=\log(e+\ell_k),\qquad L_k=\ell_k q_k,\qquad B_k=(L_k/k)^{1/4}.
$$

Fix any infinite deterministic sequence of finite real steps $a_k\ge0$. There is one convex, nonsmooth, globally 1-Lipschitz $f:\mathbb R^2\to\mathbb R$ and one oracle protocol for which

$$
x_{k+1}=\Pi_D(x_k-a_k g_k),\qquad
\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k),\qquad
\mathbb E[\|g_k\|_2^2\mid\mathcal F_k]\le2,
$$

and, writing $\Delta_n=f(x_n)-\min_D f$,

$$
\mathbb P\left(\Delta_n\ge B_n/2\ \text{infinitely often}\right)=1,
\qquad
\mathbb P\left(\limsup_{n\to\infty}\frac{\Delta_n}{(\log n/n)^{1/4}}=+\infty\right)=1.
$$

Projection is Euclidean. The oracle can see the current step; $\mathcal F_k$ contains the history before its response. The instance may depend on the entire deterministic schedule but not on a stopping horizon or on the realized trajectory. In particular, this is not one instance against every adaptive policy. We do not require identically distributed sample losses or almost-sure boundedness of the oracle.

## Proof

Set $E=\sum_{k\ge1}(a_k/B_k)^2$. This deterministic quantity selects the instance before the first draw. Extending the scales to real $t\ge1$, we have $L(t)\sim\log t\log\log t=o(t)$ and

$$
\frac{tL'(t)}{L(t)}=\frac{t}{e+t}\left(\frac{1}{\ell(t)}+\frac{1}{(e+\ell(t))q(t)}\right)<\frac{2}{\ell(t)}.
$$

Thus $B_k\to0$ and $B_{k+1}\le B_k$ eventually.

### Finite energy: choose the times before the objective

Suppose $E<\infty$. We need times when the total step length $S_n=\sum_{1\le k<n}a_k$ is small compared to $1/B_n$. Let $w_n=1/(nL_n)$ and $W_N=\sum_{n=1}^N w_n$. The decreasing function $w(t)$ dominates $(\log q(t))'=1/((e+t)(e+\ell(t))q(t))$. Hence $W_N\ge\log q(N+1)-\log q(1)\to\infty$. Interchanging finite sums gives

$$
\sum_{n=1}^N w_nB_nS_n
=\sum_{k=1}^{N-1}\frac{a_k}{B_k}\left(B_k\sum_{n=k+1}^N n^{-5/4}L_n^{-3/4}\right)
\le 4\sqrt{E W_N}.
$$

Indeed $L_n$ increases, so the coefficient in parentheses is at most $B_k L_k^{-3/4}\int_k^\infty t^{-5/4}dt=4\sqrt{w_k}$ for every $k$; apply Cauchy–Schwarz. Dividing by $W_N$ rules out any eventual positive lower bound on $B_n S_n$.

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

In either case the chosen instance yields $\Delta_n\ge B_n/2$ at arbitrarily late indices almost surely. At those indices

$$
\frac{\Delta_n}{(\log n/n)^{1/4}}\ge\frac12\left(\frac{\ell_n}{\log n}q_n\right)^{1/4}\longrightarrow+\infty.
$$

The conclusion holds on the same event for all finite constants. This completes the proof.

## Scope and credit

The plateau construction and step-aware shock method build on Ou, Paudice and Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, §3.1 and Appendix E.[1]
Their Theorem 4.1 puts the instance before the predictable policy and excludes negative logarithmic powers at polynomial exponent $-1/4$; Theorem 4.2 gives an upper guarantee with logarithmic power $1/2+\eta$, $\eta>0$.[1]
For deterministic schedules the additional iterated logarithm rules out big-O at positive log power $1/4$. At the larger scale $B_n$ we exclude only little-o. We do not settle any fixed power above $1/4$ or claim optimality.

The low-movement implication also follows from the classical discrete two-weight Hardy inequality with $p=q=2$, input weights $B_k^{-2}$ and output weights $w_n B_n^2$.[2] The schedule matters at the next step. Finite energy need not give small movement at the prescribed times in (E.1) of [1]. Instead, choose the times first and set each plateau height to its target gap scale divided by its radius. The [single-log reconstruction](../../proofs/fixed-instance-audit.md) isolates this order of choices. The [iterated-log audit](../../proofs/iterated-log-transfer.md) checks the new weights, the changed energy split and both branches. We do not claim a new Hardy inequality or noise mechanism.

## Sources
[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf (Okpoti, Persson and Wedestig, pp. 237–238, (1.3), (1.5), (1.9); Theorem 1(i) and Remark 1, pp. 240–241.)
