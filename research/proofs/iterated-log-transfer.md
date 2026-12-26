# The endpoint fails on a single trajectory

ICML · `last-iterate-sgd` · [D2 trial](../experiments/iterated-log-staircase-transfer.md) · 2026-12-26. Written proof (level 2), not a formal or human certification.

## 1. Claim and comparison

Use positive integer indices. Set

$$
\ell_n=\log(e+n),\quad q_n=\log(e+\ell_n),\quad L_n=\ell_n q_n,\quad
B_n=(L_n/n)^{1/4},\quad b_n=(\ell_n/n)^{1/4},\quad w_n=1/(nL_n).
$$

For **each** infinite deterministic schedule of finite $a_k\ge0$ there is **one** globally convex, nonsmooth, 1-Lipschitz $f:\mathbb R^2\to\mathbb R$ and one oracle protocol, both fixed before iteration. For $D=[0,1]^2$, $X_1=(1,0)$, Euclidean projection $X_{k+1}=\Pi_D(X_k-a_k g_k)$, and $\Delta_n=f(X_n)-\min_D f$, they satisfy

$$
\mathbb E[g_k\mid\mathcal F_k]\in\partial f(X_k),\qquad
\mathbb E[\|g_k\|_2^2\mid\mathcal F_k]\le2,\qquad
\Pr\{\Delta_n\ge B_n/2\text{ infinitely often}\}=1.
$$

Here $\mathcal F_k$ is pre-response information including the step and iterate. Consequently $\limsup_n\Delta_n/(\log(n)/n)^{1/4}=+\infty$ almost surely (ratio for $n\ge2$). Even an almost surely finite random big-O constant and random burn-in at the single-log endpoint are impossible on this instance.

**What is inherited.** Ou, Paudice and Wang (OPW), arXiv:2611.24151v1, pp. 3–4, (2.1), Definitions 2.1–2.2 and p. 10, Assumption 6 and Theorems 4.1–4.2, use the same pre-response timing and projected last-iterate criterion.[1] Their lower result puts the instance **before** every finite predictable policy, including randomized policies, on a different box. Their proof gives infinite limsup at $n^{-1/4}\ell_n^{-p}$ for each $p>0$; their deterministic upper guarantee uses log power $1/2+\eta$, $\eta>0$, with shifted time. The scalar sequence $b_n$ satisfies both those rate envelopes and the [D1](fixed-instance-audit.md) lower envelope, but has bounded ratio to our single-log denominator. This separates **statements**, not SGD instances. Nor can this proof infer OPW's policy order.

OPW §3.1 p. 7 and Appendix E pp. 35–38 fix the profile and times in (E.1)–(E.3); the step-aware variance allocation and recurrence are (E.4)–(E.11), the finite-case clock and area (E.12)–(E.13).[1] In particular, (E.10) assumes finite $\sum\sqrt{k}\,a_k^2$, and (E.13) gives a lower estimate for the polynomially normalized gap at prescribed times with a factor tending to zero. Neither supplies the new scale. Even the diverging factor on p. 37 has no stated lower growth relative to $\ell_k^{1/4}$. The version check showed v1 only.[3] This is a bounded implication check, not priority clearance.

**Split anew.** Put $S_n=\sum_{1\le k<n} a_k$ and $E=\sum_{k\ge1}(a_k/B_k)^2$. This number is deterministic. We cannot assume [D1's split](fixed-instance-audit.md#1-the-energy-split-and-a-direct-hardy-substitution) stays the same. For example set $a_{2^j}=b_{2^j}/\sqrt{j\log j}$ for $j\ge2$ and all other steps zero. The old energy diverges. The new terms are $1/(j\log j\sqrt{q_{2^j}})$, summable since $q_{2^j}\sim\log j$. Applying the old divergent-branch conclusion would not settle the new finite case.

## 2. Clock, mass and strict tail

Extend the displayed functions to real $t\ge1$. Both factors of $L$ are positive and increasing. Since $\ell(t)=\log t+o(1)$ and $q(t)=\log\ell(t)+o(1)$, we have $L(t)\sim\log t\log\log t=o(t)$. Thus $B$ is positive, bounded and tends to zero. Moreover

$$
\frac{tL'(t)}{L(t)}=\frac{t}{e+t}\left(\frac1{\ell(t)}+\frac1{(e+\ell(t))q(t)}\right)<\frac2{\ell(t)}.
$$

Once $\ell(t)\ge2$, $L(t)/t$ decreases, so eventually $B_{k+1}\le B_k\le1$. We do not need such a cap at early indices. The decreasing integrand $w(t)$ dominates

$$
\frac{d}{dt}\log q(t)=\frac1{(e+t)(e+\ell(t))q(t)}\le\frac1{t\ell(t)q(t)}.
$$

Hence $W_N=\sum_{n=1}^N w_n\ge\int_1^{N+1}w(t)dt\ge\log q(N+1)-\log q(1)\to\infty$. No unshifted logarithm is evaluated at the origin.

For **every** $k\ge1$, including the initial indices,

$$
B_k\sum_{n>k} w_n B_n
=B_k\sum_{n>k} n^{-5/4}L_n^{-3/4}
\le B_k L_k^{-3/4}\int_k^\infty t^{-5/4}dt
=4k^{-1/2}L_k^{-1/2}=4\sqrt{w_k}.
$$

The lower integration limit is $k$, not $k+1$. Independently, shell $2^i k<n\le2^{i+1}k$ contains $2^i k$ terms. Bounding each by $(2^i k)^{-5/4}L_k^{-3/4}$, including the outer $B_k$, costs at most $2^{-i/4}\sqrt{w_k}$ per shell. Summing gives the same scale with constant $(1-2^{-1/4})^{-1}$, not a claim that this constant equals 4.

## 3. Finite energy: low movement at times we can choose

If $E<\infty$, all steps are bounded by $M=\max(1,\sqrt E\sup_k B_k)$. For every finite cutoff, even $N=1$ with empty right sum,

$$
0\le\sum_{n=1}^N w_n B_n S_n
=\sum_{k=1}^{N-1}\frac{a_k}{B_k}\left(B_k\sum_{n=k+1}^N w_n B_n\right)
\le4\sqrt{E W_N}.
$$

This uses §2 and Cauchy–Schwarz, with no interchange of infinite sums. The weighted average tends to zero. If $B_n S_n\ge\epsilon>0$ beyond any cutoff, its average would have lower limit at least $\epsilon$, a contradiction. Beyond **each** cutoff there is therefore a witness with $B_n S_n<\epsilon$; $B_n$ itself is small on a whole tail.

**Independent check.** Okpoti, Persson and Wedestig, printed pp. 237–238, (1.3), (1.5), (1.9), and pp. 239–241, (2.1), Theorem 1(i), Remark 1(i)* at $s=p$, give the classical inclusive two-weight Hardy test.[2] Here $p=q=p'=2$ (exponents, not the sequence $q_n$), input $v_k=B_k^{-2}$, output $u_n=w_n B_n^2=n^{-3/2}L_n^{-1/2}$. For nonnegative inputs, monotonicity of $L$ and first-term plus integral bounds give

$$
\sum_{n\ge m}u_n\le3/\sqrt{mL_m},\qquad
\sum_{k\le m}v_k^{-1}\le 2\sqrt{mL_m}.
$$

The squared test constant is at most 6, the norm at most twice its square root. Thus $\sum_n w_n(B_n S_n)^2\le\sum_n u_n S_{n+1}^2\le24E$. Cauchy–Schwarz against the weights again gives a vanishing average. The strict prefix is **dominated by** the inclusive prefix, not identified with it. This check is not needed for the direct proof.

**Obstruction retained.** The [block counterexample](fixed-instance-audit.md#falsifying-the-fixed-clock-shortcut) still has finite $E$ since $B_k\ge b_k$. Its $S_{T_j}/R_j\ge j$ still defeats the prescribed-time inference. This does not contradict the existence of arbitrarily late *other* times. No uniform cutoff or rate of divergence of $W_N$ is required.

## 4. One staircase, not a sequence of problems

Let $r_j=4^{-j}$, $j\ge1$, $n_0=0$. Recursively take the first $n_j>n_{j-1}$ with

$$
B_{n_j}\le r_j^2/(8M),\qquad
B_{n_j}\le B_{n_{j-1}}/8\quad(j>1),\qquad
B_{n_j}S_{n_j}\le r_j^2/16.
$$

The first two constraints hold eventually for each fixed stage; use §3 after that common cutoff for the third. Thus $m_j=B_{n_j}/r_j$ is positive, $m_{j+1}\le m_j/2$, $M m_j\le r_j/8$ and $m_jS_{n_j}\le r_j/16$. All choices use the schedule alone. This includes the identically zero schedule and arbitrary bounded early spikes.

Set $h=0$ on the nonpositive half-line, $h=m_j$ on $(r_j/2,2r_j]$, and $h=m_1$ above $2r_1$. Since $2r_{j+1}=r_j/2$, these bands cover without overlap and the inner band owns the common endpoint. This is a nondecreasing Borel function in $[0,1]$. Put $f(t,s)=\int_0^t h(u)du$. It is globally 1-Lipschitz in Euclidean norm, with minimum zero on the box. Integrating the monotonicity inequality on either side of $t$ gives $f(y,z)\ge f(t,s)+h(t)(y-t)$ for every point, even at a jump. Hence $f$ is convex and the response $(h(t),0)$ is a deterministic subgradient of squared norm at most one. Distinct adjacent heights give an interior kink at $r_1/2$.

Writing $X_k=(t_k,0)$, on band $i$ we have $a_k h(t)\le r_i/8\le t/4$, and the same displacement bound holds above the top band and at zero. Projection is inactive: $3t_k/4\le t_{k+1}\le t_k$. Fix $j$. If $t_k$ enters $[0,2r_j]$ by $n_j$, its first entry at $\tau$ is from above since $t_1=1>2r_j$. Thus $t_\tau>3r_j/2$. Thereafter $h(t_k)\le m_j$, so

$$
t_{n_j}\ge t_\tau-m_j\sum_{\tau\le k<n_j}a_k>3r_j/2-r_j/16=23r_j/16>r_j.
$$

Entry exactly at $n_j$ costs no later steps; without entry the conclusion is immediate. Integrating over $(r_j/2,r_j]$ gives $\Delta_{n_j}\ge m_j r_j/2=B_{n_j}/2$ for all $j$ on this same trajectory.

## 5. Infinite energy: from a fresh draw to the next gap

If $E=\infty$, instead set $f(t,s)=|t|$ on the plane. It is convex, nonsmooth and 1-Lipschitz with minimum zero on $D$. The vector $(1,0)$ supports it throughout $D$, including the face $t=0$. Use independent uniform coordinates $U_k$ on the countable product of unit intervals with product probability; $\mathcal F_k=\sigma(U_i:i<k)$ includes all deterministic data. The update is measurable, so induction makes $X_k$ pre-response measurable. The protocol below is fixed in advance, not a fixed IID loss law.

For $a_k=0$ take $p_k=0$, $G_k=1$. Otherwise let $d=1+B_k/a_k$, $p_k=1/(1+d^2)$ and take $G_k=1-d$ on $A_k=\{U_k<p_k\}$, $G_k=1+1/d$ otherwise. Use $g_k=(G_k,0)$ and the same event definition for zero steps (empty). Freshness gives $\Pr(A_k\mid\mathcal F_k)=p_k$. At a positive step the conditional centered mean and second centered moment about one are

$$
\frac{-d+d^2/d}{1+d^2}=0,\qquad \frac{d^2+d^2/d^2}{1+d^2}=1.
$$

Thus the conditional mean is the required subgradient and the raw second moment is 2 (1 at zero). Explicitly the adverse response is $-B_k/a_k$ and the ordinary one $1+a_k/(a_k+B_k)$, finite for every positive finite step. Tiny steps need not give bounded responses.

At every step

$$
p_k=\frac{a_k^2}{a_k^2+(a_k+B_k)^2}\ge\tfrac15\min\{1,(a_k/B_k)^2\},
$$

because the denominator is at most $5\max(a_k^2,B_k^2)$. Infinitely many capped terms already force divergence; otherwise truncation changes only a finite prefix. Thus $\sum p_k=\infty$. For every $m\le N$, conditioning on $\mathcal F_N$ and iterating (the earlier misses are measurable, the thresholds deterministic) gives

$$
\Pr\left(\bigcap_{k=m}^N A_k^c\right)=\prod_{k=m}^N(1-p_k)\le\exp\left(-\sum_{k=m}^N p_k\right).
$$

The event of no more shocks from $m$ has probability zero. Take a countable union over $m$; shocks recur almost surely. Only designated draws, not gaps, are independent. There is no conditioning on a future random energy branch.

On a shock at a late step $k$, $\Delta_{k+1}=\min(1,t_k+B_k)\ge B_k\ge B_{k+1}$ by §2. This holds even at saturation and regardless of all previous updates. An independent discrete clock check: $\ell_{k+1}-\ell_k\le1/(e+k)$ and $q_{k+1}-q_k\le(\ell_{k+1}-\ell_k)/(e+\ell_k)$ by $\log(1+x)\le x$. When $\ell_k\ge3$, each successive factor ratio is at most $1+1/(3k)$, so $L_{k+1}/L_k\le(1+1/(3k))^2<1+1/k$. Taking fourth roots after the time division verifies the shift without differentiation.

## 6. Conclusion and audit boundary

For a fixed schedule exactly one branch is used. On its one probability-one event the actual gaps exceed or equal $B_n/2$ for an unbounded set of indices, namely $n_j$ or successful $k+1$. Along **every** such subsequence,

$$
\frac{\Delta_n}{(\log n/n)^{1/4}}\ge\frac12\left(\frac{\ell_n}{\log n}q_n\right)^{1/4}\longrightarrow+\infty.
$$

No intersection across instances, constants or schedules is needed. This rules out a rate guarantee for all instances at the single-log endpoint, not convergence itself, nor big-O at $B_n$. It gives no verdict at a larger logarithmic power.

**Dependency audit.** §§2–5 supply the argument directly. Hardy is a second check, not an original inequality. The plateau and shock mechanisms come from the cited work via D1. Relative to D1 the mathematical change is a new divergent mass with a matching tail bound, a different energy partition and a diverging ratio on the resulting single trajectory. This is an elementary extension of the method, not a priority claim. Its value is the endpoint exclusion; a reviewer could reasonably find the proof change routine.

[CriticalMovement](CriticalMovement/Statement.lean) hardcodes $b$, not $B$. [StaircaseBarrier](StaircaseBarrier/Statement.lean) needs the common-cutoff property and uniform step bound of §3; [ProjectedShock](ProjectedShock/Statement.lean) needs §2's shifted clock and §5's independent events with event $i$ at step $i+1$ and output time $i+2$. Those parametric scalar statements do not formally construct this full implication. This proof says nothing about predictable schedules, one instance against all schedules, or stationary sample losses. Reopen on a broken bound or index, an admissibility failure, a same-model contrary upper theorem or a closer prior implication.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[3] https://arxiv.org/abs/2611.24151
