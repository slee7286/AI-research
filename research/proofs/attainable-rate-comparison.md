# A step-size test is not a test of attainable last-gap rates

27 December 2026 · ICML D1 · [Trial](../experiments/attainable-rate-series-priority.md) · [Source log](../experiments/attainable-rate-series-priority-sources.json) · [Manuscript](../paper/last-iterate-sgd/README.md)

**Decision.** Nguyen, Nguyen, Nguyen and Maguluri give a noise versus step-size threshold for convergence.[2] Their proofs go further than their statements for this comparison. Normalizing (44) gives the candidate upper rate under a **multiplicative drift toward a point**. Rescaling the jumps in Appendix C.2 gives a fixed projected example against every schedule of **infinite target energy**. Neither inference covers the complementary case it would need for the full criterion. This is a comparison with one work, not a claim of priority.

## 1. Objects being quantified

Use arXiv:2602.10580v3, revised 24 October 2026.[1] The PDF title includes “Nonlinear”; the abstract page title omits it. Use the PDF's printed pages, including its appendices.[2]

For each positive finite nondecreasing $L_k$ with $L_k/k$ eventually nonincreasing to zero put $B_k=(L_k/k)^{1/4}$, $S=\sum 1/(kL_k)$. In the manuscript $a$ ranges over all deterministic horizon-free sequences of finite nonnegative steps. On $D=[0,1]^2$, $x_1=(1,0)$, $x_{k+1}=\Pi_D(x_k-a_kG_k)$, $\Delta_k=f(x_k)-\min_D f$. The globally convex 1-Lipschitz objective can be nonsmooth. Given history $\mathcal F_k$ including point and step, $s_k=E_kG_k\in\partial f(x_k)$ globally and $E_k\|G_k\|^2\le2$; $G_k$ is measurable by the next history. The protocol can use time and step. The question is

$$
 S<\infty\iff \exists a\ \forall I:\ \Delta_k=o(B_k)\ \text{a.s.}\iff \exists a\ \forall I:\ \Delta_k=O(B_k)\ \text{a.s.}
$$

Events are per instance $I$. The strengthened converse fixes $I$ after $a$ but before randomness and requires infinite normalized limsup almost surely.

**Source alignment.** Source index $k-1$ corresponds to step $k$. Equation (1) p. 2 updates $x$ by $\alpha(H(x)-x+w)$ without projection; (3) p. 4 seeks a fixed point. Equations (8)–(10) p. 6 impose conditional zero mean, a conditional noise moment bounded by $A_p+B_p\|x-x^*\|^p$, and Lipschitz $H$ (the source's $B_p$ is not a target). Use pre-draw history as made explicit on p. 43 in C.2; no independence for the upper bounds.[2]

- If projection is inactive and $s_k=s(x_k)$, the direct translation is $H(x)=x-s(x)$, $w_k=s_k-G_k$, $\alpha_{k-1}=a_k$. Take $p=2,A_2=2,B_2=0$ since $E_k\|w_k\|^2\le2-\|s_k\|^2$. In reverse, even a constant centered bound of 2 need not give raw 2: add $\|s_k\|^2$. No higher moment is available uniformly. Both explicit deterministic tests below use the prescribed start and zero noise.
- D1 allows different selections at the same point. Even a fixed selection for $f(t,u)=|t-1/2|$ jumps across the kink, precluding a Lipschitz $H$ in that translation. Projection cannot generally be absorbed into centered noise either. For constant $f$ take the second-coordinate response to be a fair sign at step one, zero thereafter, and both initial steps equal to $a\in(0,1)$. The mean displacement in that coordinate at the start is $a/2$. With probability $1/2$ the same state recurs at step two and the conditional mean displacement is zero. No single $H$ in (1) on that state can do both. The interval projection in Remark A.1 p. 34 concerns a proof variable for higher moments, not this update.[2]

## 2. What substituting the attaining steps does

At $p=2$, (2) p. 2 requires $\sum a_k=\infty$, $\sum a_k^2<\infty$; Theorems 2.1 and 2.3 additionally use nonincreasing steps.[2] Set $a_k=1/(kB_k)=k^{-3/4}L_k^{-1/4}$. These steps are positive nonincreasing, eventually at least $1/k$. In order of increasing normalization,

$$
 a_k^2=k^{-3/2}L_k^{-1/2},\qquad a_k^2/B_k=k^{-5/4}L_k^{-3/4},\qquad a_k^2/B_k^2=1/(kL_k).
$$

Only the third sum can diverge, since $L_k\ge L_1>0$. **The step test accepts every target here.** Allowing $p<2$ does not produce the missing second-moment necessity: a witness with only that moment need not have the required variance. For instance C.2 at $\xi=3/4$, $p=4/3$ has second moment proportional to $(n+K)^{1/2}$.[2]

**What transfers even with projection.** For $d_k=\operatorname{dist}(x_k,\arg\min_D f)$ choose the nearest minimizer, a continuous projection onto a nonempty compact convex set. Expand the update around it and use the subgradient inequality:

$$
 E_k d_{k+1}^2\le d_k^2-2a_k\Delta_k+2a_k^2.
$$

By the almost-supermartingale theorem as stated in Theorem 3.1 p. 13, $d_k^2$ converges and $\sum a_k\Delta_k<\infty$ a.s. (adapted bounded variables, nonnegative loss and summable error).[2] Thus $\liminf\Delta_k=0$; compactness gives a minimizing subsequence, hence $d_k\to0$ and $\Delta_k\le d_k\to0$. This works on **both** sides of the threshold. It gives no all-time normalized conclusion by itself; §4 exhibits actual convergent trajectories with unbounded ratio.

**Stronger transfer from the proof.** Theorem 2.1 p. 6 states convergence to a unique solution under Assumption 1 (4)–(6) p. 5 (negative drift, smooth upper estimate and quadratic comparability), (8)–(10) and the step conditions. The SGD specialization (13)–(14) p. 9 and Corollary 2.6, (15)–(17) p. 10 uses smooth strong convexity, not just Lipschitz loss. The proof outline (24)–(25) p. 14 and Lemma A.2 (44) p. 27 at exponent 2 give, eventually, for $V_k=\Phi(x_k-x^*)\ge c_1\|x_k-x^*\|^2$,

$$
 E_kV_{k+1}\le(1-c a_k)V_k+C a_k^2,\qquad c=\eta_2/2>0,\quad C=L_2 A_2.
$$

Page 28 concludes unscaled convergence via Theorem 3.1.[2] Here is an extra inference. Divide by $B_{k+1}^2$. Since $B_k^2/B_{k+1}^2\le\sqrt{1+1/k}\le1+1/(2k)$ and $1/k=B_k a_k=o(a_k)$, the coefficient on $V_k/B_k^2$ is at most $1-c a_k/2$ eventually. The error is at most $2C/(kL_k)$. At finite mass, Theorem 3.1 gives convergence of this nonnegative adapted ratio and summability of $a_k V_k/B_k^2$, so its limit is zero. When the iterates match and $x^*$ minimizes the 1-Lipschitz objective on the box, this implies $\Delta_k=o(B_k)$. This is an immediate restricted deduction, not stated in the paper. The general projected inequality above has a **gap** in the drift, not a fixed positive multiple of squared distance. The manuscript uses the normalized moving envelope instead.

## 3. Does the weaker fixed-point theorem remove that restriction?

Theorem 2.3 p. 12 replaces strong drift by Euclidean nonexpansiveness (22) and a nonempty bounded fixed set $X$ (Assumption 6); at $p=2$ multiplicative noise is allowed. It concludes $\operatorname{dist}(x_k,X)\to0$ a.s. In B.1, (72)–(74) pp. 36–37 give a negative term $-a_k\|H(x_k)-x_k\|^2$ at exponent 2, not $-c a_k d_k^2$. Lemma B.1 pp. 34–35 and (75) p. 37 separate the residual from zero **outside each fixed neighborhood**. They give no uniform linear lower bound as that neighborhood shrinks.[2]

**Check at the registered steps, even at finite mass.** Set $L_k=\log^2(e k)$ and

$$
 f(x)=\int_0^{\|x\|}\min(t^3,1)\,dt/4,\qquad H=I-\nabla f.
$$

This is convex (nondecreasing convex radial profile), globally $1/4$-Lipschitz, with unique minimizer zero. Inside the unit ball the radial and tangential Hessian eigenvalues are $3r^2/4,r^2/4$; outside they are $0,1/(4r)$. The gradient is continuous at the join and zero at zero. Integrating the derivative of $H$ along segment pieces gives Lipschitz constant at most one. Thus $X=\{0\}$, $D$ need not clip, and $x_k=(u_k,0)$ with $u_1=1$, $u_{k+1}=u_k(1-a_k u_k^2/4)>0$. Here $a_k\le1$; the residual divided by distance is $u_k^2/4\to0$ by §2. For $t=a_ku_k^2/4\le1/4$, $(1-t)^{-2}-1\le4t$, so

$$
 u_n^{-2}\le1+\sum_{k<n} a_k=O(n^{1/4}),\qquad u_n/B_n\to\infty.
$$

The **distance** shortcut is false even on a common trajectory. The **gap** $u_n^4/16$ is nonincreasing, so the tail of $\sum a_k\Delta_k$ over $\lceil n/2\rceil\le k<n$ dominates a constant times $\Delta_n/B_n$ by monotonicity of $a_k$. Thus this gap is little-o, not a counterexample to the manuscript.

**Check of (2) alone.** Even under strong drift take $a_k=1/k$, $c=1/16$, $H(x)=(1-c)x$, $\Phi(x)=\|x\|^2$ (drift $2c$, smoothness 2, both growth constants one). Use the globally convex objective with radial derivative $c\min(r,2)$ and value zero at zero; its gradient is $cx$ everywhere on the square and it is $2c$-Lipschitz globally. With zero noise the common trajectory never clips. The first coordinate is $\prod_{k<n}(1-c/k)=\Theta(n^{-c})$ by summing log factors with summable quadratic remainder. Thus the gap is $\Theta(n^{-1/8})$, not even big-O at $L_n=\log^2(e n)$. This rejects an inference for arbitrary passing steps, **not** the existence of a better schedule.

## 4. What the necessity proof actually supplies

The tightness statement after (2) p. 2, Corollary 2.1 and Theorem 2.2 p. 7 concern powers $\alpha_n=\alpha(n+K)^{-\xi}$. At $\xi\le1/p$, C.2 p. 43 takes $K\ge1$, $H=0$ and independent jumps $\pm4/\alpha_n$ each with probability $c(n+K)^{-\xi p}$, $0<c\le1/2$. The conditional $p$-moment is $2c(4/\alpha)^p$. Events of displacement at least 4 recur almost surely, so the unprojected iterate does not converge. This is one law before draws, not IID. At $p=2$ the decisive series is proportional to $\sum a_k^2$, finite at the proposed steps even for divergent $S$.[2] Displacements of size 4 are themselves impossible in this box. Proposition 2.4 pp. 12–13 instead uses $p>2$ and multiplicative noise: C.3 (104), (107)–(113), (119)–(121) pp. 44–46 uses an unbounded trajectory, conditional noise second moment $\sigma^2\|x_k\|^2$ and nonsummable squared steps. That is not the missing bounded-moment argument.[2]

**Give the transfer its strongest reading.** The symmetric jumps in C.2 can be retuned, much like the [OPW shock mechanism](criterion-implication.md). Let $E_B=\sum (a_k/B_k)^2=\infty$, even allowing zero, irregular or large steps. For $f(t,u)=t$ sample an independent integer $m\ge1$ with probability $2^{-m}$ at each step. For $a_k>0$ put $d=1+mB_k/a_k$ and draw $Z=\pm d$ each with probability $1/(2d^2)$ conditional on $m$; otherwise take $Z=0$ (also for a zero step). Use fresh independent randomness per step, with the past draws as pre-response history. Return $G_k=(1+Z,0)$. This law is fixed in advance. Its mean is the global gradient and its raw second moment is 2 for positive steps, 1 otherwise.

For each fixed $m$, the event of selecting that $m$ and its negative jump has probability at least

$$
 2^{-m}\tfrac18\min\{1,(a_k/(mB_k))^2\}.
$$

Indeed $r^2/(2(1+r)^2)\ge\min(1,r^2)/8$ for $r=a_k/(mB_k)$. Truncation preserves divergence (infinitely many units or an unchanged tail). These events are independent across time for deterministic steps. On each late hit, projection leaves $\Delta_{k+1}\ge m B_k\ge m B_{k+1}$ since $mB_k\le1$. Borel–Cantelli and a countable intersection give infinite normalized limsup a.s. **on the same instance**, not a different law for each constant. At the registered $a_k$, $E_B=S$, so for divergent mass the gap here converges to zero by §2 yet violates every eventual normalized bound almost surely.

**First missing branch.** Divergence of $S$ does not force $E_B=\infty$ for every schedule. With $a_k=1/k$, $E_B=\sum k^{-3/2}/\sqrt{L_k}<\infty$; even the rescaled jump probabilities above are summable (bound them by $(a_k/B_k)^2/2$ after averaging). The lower proof in C.2 ends at recurrence of large jumps, not selection of times with small weighted movement.[2] To handle **every** finite-energy schedule one still needs e.g. the [strict-prefix estimate and subsequent profile construction](criterion-implication.md#6-shortest-repair-found-and-its-price). The harmonic example alone cannot replace this step.

## 5. Reverse check and limits

Start with the negation of attainable big-O. For each schedule one needs some instance with **positive** probability of infinite limsup; the manuscript strengthens this to one. Nonconvergence of points alone need not imply failure of a gap rate (all points may minimize), and failure of a sufficient step condition is not a trajectory. Conversely D1 does not establish the source theorem for arbitrary fixed-point maps, multiplicative moments or prescribed power steps. The common scalar examples above test logical inferences, not the validity of the source.

|$L_n$|$a_n$ in §2|Source (2) at $p=2$|$S=E_B$ for these steps|$E_B$ for harmonic steps|
|---|---|---|---|---|
|$1$|$n^{-3/4}$|passes|infinite|finite|
|$\log(e n)$|$n^{-3/4}\log^{-1/4}(e n)$|passes|infinite|finite|
|$\log^2(e n)$|$n^{-3/4}\log^{-1/2}(e n)$|passes|finite|finite|

Each is admissible by eventual decay of $L_n/n$. Independently, grouping $2^j\le n<2^{j+1}$ gives mass comparable to $(1+j)^{-q}$ for log powers $q=0,1,2$. This separates the two tests without using a rate theorem. In particular the universal quantifier over schedules cannot be discharged by choosing the attaining formula on the wrong side of the threshold.

Written comparison and calculations by the integrator. The cited statements, proof lines and the almost-supermartingale principle are imported; §§2–5 give the translations and separation checks. No new priority claim for normalization, the examples or the shock variant. Reopen for a different reduction covering both the general projected upper and finite-energy converse, or a defect in a specific inference. A single missing implication is not evidence against other proofs or combinations of sources.

## Sources

[1] https://arxiv.org/abs/2602.10580
[2] https://arxiv.org/pdf/2602.10580v3
