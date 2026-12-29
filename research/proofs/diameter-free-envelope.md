# Finite mass suffices without a diameter bound

29 December 2026 · ICML D4 · [Trial](../experiments/diameter-free-envelope-transfer.md) · Written proof, level 2. **Pass for sufficiency.** The projected distance recursion supplies the integrability that the square supplied before. The shortest proof does not need radius stopping. Section 4 verifies that route separately, including the exit jump. No claim of priority, formal verification or independent specialist review.

## 1. Statement and control

Fix positive finite nondecreasing $L_k$, $k\ge1$, with $L_k/k$ eventually nonincreasing to zero. Suppose $\sum_k 1/(kL_k)<\infty$. Set

$$B_k=(L_k/k)^{1/4},\qquad a_k=1/(kB_k).$$

Use these steps **before choosing any instance**. Let $D$ be any nonempty closed convex set in a finite-dimensional Euclidean space. Let $f$ be real-valued, convex and globally $H$-Lipschitz on the ambient space, with $x_*\in D$ attaining $f_*=\min_D f$. Start at any fixed $x_1\in D$. With pre-response filtration $\mathcal F_k$ containing $x_k,a_k$ and $\mathbb E_k=\mathbb E[\cdot\mid\mathcal F_k]$, suppose $G_k$ is $\mathcal F_{k+1}$-measurable with

$$\mathbb E_k G_k\in\partial f(x_k),\qquad \mathbb E_k\|G_k\|^2\le V,\qquad x_{k+1}=\Pi_D(x_k-a_k G_k).$$

The subgradient is global, the bound is on the **raw** second moment, $H,V$ are arbitrary finite nonnegative instance constants, and projection is Euclidean. The oracle may see time, history and the current step. No independence is required. Then, on an event of probability one for each such instance,

$$\Delta_k/B_k\to0,\qquad \Delta_k=f(x_k)-f_*.$$

This is about the actual last iterate, not the best so far or an average. The deterministic schedule is the same across instances, but neither a common event nor a uniform transient bound is claimed. Necessity remains existential over classes containing the hard square, not on every set: a singleton already rules out the latter reading.

**Control.** [Theorem 1, lines 21–47](https://github.com/slee7286/AI-research/blob/980ebdf9f34fd6d2d4bdb6728681d890731ab583/research/paper/last-iterate-sgd/README.md#L21-L47) and [upper proof, lines 53–84](https://github.com/slee7286/AI-research/blob/980ebdf9f34fd6d2d4bdb6728681d890731ab583/research/paper/last-iterate-sgd/README.md#L53-L84), manuscript SHA-256 `3ed1fac6e45ca083c289369c02bfa92621e5fbb603b6dbded35de92d5773bf26`. Line 53 allows every measurable feasible comparator because the square is bounded. Here we require a square-integrable one and verify it for both actual uses. Line 63 uses compactness; line 77 uses $\Delta_k\le\sqrt2$. Neither can simply be copied. Only elementary finite-dimensional convexity, conditional expectation, series comparisons and the calculations below are required for §§2–4. Section 5 checks inheritance separately.

## 2. Integrability before conditioning

For any $u$, minimization of $\|u-z\|^2$ over $D$ is coercive and strictly convex, hence has a unique solution $p$. Differentiation along segments gives $\langle u-p,z-p\rangle\le0$ for all $z\in D$. Consequently

$$\|p-z\|^2+\|u-p\|^2\le\|u-z\|^2.$$

Applying the segment inequality twice with the opposite projection as comparator gives $\|p-p'\|^2\le\langle u-u',p-p'\rangle$, hence continuity and adaptedness of the recursion. Write $D_k=\|x_k-x_*\|$. First $\mathbb E\|G_k\|^2\le V$ by the tower rule for nonnegative variables. **Before taking any signed conditional expectation**, $D_{k+1}\le D_k+a_k\|G_k\|$ gives $D_k\in L^2$ by finite induction from the deterministic start. Thus $0\le\Delta_k\le H D_k$ is integrable. This induction does not require $\sum a_k<\infty$.

For any $\mathcal F_k$-measurable feasible $z$ with $\mathbb E\|z-x_*\|^2<\infty$, $\langle G_k,x_k-z\rangle$ is integrable by Cauchy–Schwarz and $f(z)$ is integrable. Expand the projection inequality at $u=x_k-a_kG_k$, discard its nonnegative residual, take conditional expectations and use support at **$x_k$**:

$$\mathbb E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(f(x_k)-f(z))+V a_k^2.\tag{A}$$

Taking $z=x_*$ and telescoping through $N$ yields

$$\mathbb E D_{N+1}^2+2\sum_{k=1}^N a_k\mathbb E\Delta_k\le D_1^2+V\sum_{k=1}^N a_k^2\le D_1^2+V\sum_{k\ge1}k^{-3/2}/\sqrt{L_1}<\infty.\tag{B}$$

For $\lambda>0$, let $w=w_\lambda(x)$ minimize $f(z)-f_*+\|x-z\|^2/(2\lambda)$ on $D$, and $Y_\lambda(x)$ be the minimum. Nonnegative gap, closedness, continuity and the quadratic give existence by bounded sublevels; strict convexity gives uniqueness. Comparison with $x_*$ gives $\|x-w\|\le\|x-x_*\|$. Thus for $x_i\to x$ the minimizers stay bounded, and passing their optimality inequalities against each fixed feasible competitor to a convergent subsequence identifies every cluster point with $w_\lambda(x)$. Both maps are continuous at fixed $\lambda$. With $x=x_k,\lambda=B_k$, the old $w$ is known at step $k$ and $\|w-x_*\|\le2D_k$. This verifies the remaining use of (A) without assuming the domain bounded. For every fixed positive scale at a feasible iterate, $0\le Y_\lambda(x_k)\le\Delta_k$, so these envelope values are integrable too.

## 3. The normalized drift and the last gap

Write $\lambda=B_k$, $\mu=B_{k+1}$, $d=\|x_k-w\|$. Use the same $w$ at the new point and parameter. Subtract the old minimum and apply (A):

$$\begin{aligned}
\mathbb E_kY_\mu(x_{k+1})-Y_\lambda(x_k)
&\le (1/(2\mu)-1/(2\lambda))d^2-(a_k/\mu)(f(x_k)-f(w))+V a_k^2/(2\mu)\\
&\le (\lambda-\mu-a_k)d^2/(2\lambda\mu)+V a_k^2/(2\mu).
\end{aligned}$$

The second inequality tests the old problem at $x_k$, retaining $d^2/(2\lambda)$ in the gap. Eventually $1\le q=\lambda/\mu\le(1+1/k)^{1/4}\le1+1/(4k)$ by the two monotonicities and concavity. Hence $\lambda-\mu\le\lambda/(4k)\le a_k$ once $B_k^2\le4$. This includes arbitrarily late ties. Let $r_k=1/B_k$, $Z_k=r_kY_{B_k}(x_k)$. Dividing by **$\mu$** and paying the change of normalizer gives, on this deterministic tail,

$$\mathbb E_k Z_{k+1}-Z_k\le(r_{k+1}-r_k)Y_\lambda(x_k)+\frac{V a_k^2}{2\mu^2}\le \frac{a_k\Delta_k}{4}+\frac{V\sqrt2}{2 k L_k}=:C_k.\tag{C}$$

Indeed $r_{k+1}-r_k=(q-1)r_k$ and $a_k^2/\mu^2=q^2/(kL_k)$. By (B) and finite mass, $\sum \mathbb E C_k<\infty$ and $\sum\mathbb E Z_k/k\le\sum a_k\mathbb E\Delta_k<\infty$. All $Z_k$ are nonnegative and integrable at each index; **no uniform bound on $Z_k$** is invoked.

Harmonic divergence gives deterministic $n_j\to\infty$ with $\mathbb E Z_{n_j}\to0$. For $n$ on the drift tail take $\tau_n=\inf\{k\ge n:Z_k\ge\varepsilon\}$, with empty infimum infinity. For $N\ge n$ telescope the stopped increments $1_{\{\tau_n>k\}}(Z_{k+1}-Z_k)$ from $n$ to $N-1$. The indicator is known at $k$. Integrability at a bounded stopping time follows by a finite sum, even with overshoot. Thus

$$\varepsilon\Pr(\tau_n\le N)\le\mathbb E Z_{\tau_n\wedge N}\le\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k.\tag{D}$$

Let $N\to\infty$ on the probabilities and bounds, not inside the stopped value. Infinitely many hits require a hit after every $n_j$, so have probability zero. Intersecting over $\varepsilon=1/m$, $m\ge1$, gives $Z_k\to0$ a.s. At the **same** iterate, $f(w)-f_*\le Y_\lambda(x_k)$ and $d^2\le2\lambda Y_\lambda(x_k)$, hence

$$0\le\Delta_k/B_k\le Z_k+H\sqrt{2Z_k}\longrightarrow0.\tag{E}$$

A fixed additive smoothing bias of order $B_k$ alone would not give this implication.

## 4. Independent checks, including localization

These checks are alternate calculations by the integrator, not a second reviewer.

**Distance.** Put $h=x_{k+1}-x_k$. Testing the projection optimality condition at $x_*$ gives $\langle h+a_kG_k,x_{k+1}-x_*\rangle\le0$. Expand the distance difference about the **new** point:

$$D_{k+1}^2-D_k^2\le-2a_k\langle G_k,x_k-x_*\rangle+a_k^2\|G_k\|^2-\|h+a_kG_k\|^2.$$

Completing the square before conditioning leaves the same drift as (A); substituting the conditional mean in a product with $h$ would be unjustified. The residual is integrable by §2. Thus $U_k=D_k^2+V\sum_{i\ge k}a_i^2$ is a nonnegative integrable supermartingale. For integer $R\ge1$ let $\sigma_R=\inf\{k\ge1:D_k\ge R\}$. Summing with $1_{\{\sigma_R>k\}}$ gives $R^2\Pr(\sigma_R\le N)\le\mathbb E U_{\sigma_R\wedge N}\le U_1$. It covers exit at entry. Letting $N$ increase and then $R$ increase proves $\Pr(\bigcup_R\{\sigma_R=\infty\})=1$.

**Exit split.** Fix deterministic $R,n,N$ and write $\sigma=\sigma_R$, $\rho=\tau_n\wedge\sigma$. Run the stopped process only on the initial event $\{\sigma>n\}$, known at time $n$. On this event it starts at $Z_n$ and terminates at $Z_{\rho\wedge N}$; on the complement use zero throughout. At step $k\ge n$:

- If already stopped there is no change; a hit at entry has already been counted.
- Before stopping, surviving the update contributes $Z_{k+1}$ to the new value. Stopping **at** $k+1$, by exit, hit or both, also contributes $Z_{k+1}$ once. The indicators $1_{\{\rho>k+1\}}+1_{\{\rho=k+1\}}=1_{\{\rho>k\}}$ must be reunited **before** conditioning. The increment is $1_{\{\rho>k\}}(Z_{k+1}-Z_k)$, including the crossing jump.
- On $\{\rho>k\}$ the input distance is below $R$, but the output is only bounded by $R+a_k\|G_k\|$. Thus even the crossing value is integrable at each fixed index. The old comparator has distance at most $2R$ from the minimizer there. One cannot in general condition the drift on $\{\sigma=\infty\}$.

Sum (C) with this pre-response indicator. The analogue of (D) bounds $\varepsilon\Pr(n<\sigma,\ \tau_n\le N,\ \tau_n\le\sigma)$ by the same right side. In particular the bound holds for $\Pr(\sigma=\infty,\ \tau_n\le N)$ times $\varepsilon$. Pass to $N\to\infty$ then $n=n_j\to\infty$. Union over integer radii and intersect over reciprocal thresholds. This recovers all-index convergence without conditioning on a future bound. Radius stopping works, but (D) already applies directly.

**Can the exit value be bounded by the radius? No.** Take $L_k=\sqrt{k}$ (finite mass), $D=[0,\infty)$, $x_1=0$, $f(x)=x$, so $a_1=1$. At the first response draw $s=2^j$ with probability $2^{-j}$, $j\ge1$, then use $1+s$ or $1-s$ with probability $1/(2s^2)$ each and 1 otherwise. The mixture is fresh; conditional on $s$ the mean is 1 and the raw second moment 2. Later return 1. For arbitrarily large $s$, $x_2=s-1$ occurs with positive probability, crossing any fixed radius. This defeats a deterministic exit cap, not (C) or the rate: $a_k=k^{-7/8}$ has divergent sum, so every such path reaches zero in finite time and stays there.

**Last gap, reverse check.** If $\Delta_k\ge\varepsilon B_k$ with $H>0$, then every $z\in D$ either has gap at least $\varepsilon B_k/2$ or is at distance at least $\varepsilon B_k/(2H)$ from $x_k$. Thus $Z_k\ge\min(\varepsilon/2,\varepsilon^2/(8H^2))$. This rules out infinitely many such gaps without using (E). If $H=0$ the gap vanishes identically. No division by $V$ was made. With $H=1,V=2$ and the original square and start, (A), (C), (D), (E) recover the control at lines 56, 73–74, 80–81 and 84 exactly.

## 5. What to credit

Ou, Paudice and Wang (OPW), v1, Assumptions 1–2 p. 3, (2.1) p. 4 and Assumption 6 p. 10 already permit closed convex constraints with an attained minimum, a fixed feasible start and the conditional oracle in a separable Hilbert space.[1]
Their Theorem 4.2 p. 10 and proof p. 11 use a shifted power/log schedule with logarithmic exponent $1/2+\eta$, $\eta>0$, not the arbitrary finite-mass schedule by statement.[1]
For example $L_k=\log(e+k)^{3/2}$ has finite mass by the integral test, and $L_k/k$ eventually decreases to zero by differentiation. The target has log power $3/8$. An upper bound at a larger power alone cannot give this conclusion.

**Short implication, not a new domain result.** At $\Gamma_k=a_k$ the projected square, integrability and distance sum are already in (4.1)–(4.3), pp. 11–12; use any $\sigma>0$ with $\sigma^2\ge V$, and the square summability in (B).[1]
For continuous $f$, their closed objective is $f+\iota_D$ and their envelope minus $f_*$ is ours (Lemmas B.4–B.5, p. 19).[1]
Our §2 verifies the integrability hypotheses at every fixed parameter, including the next iterate and the step-weighted squared response. Instead of the old competitor in §3, combine the support display in the proof of (B.9) with (B.10), both p. 20, at the **smaller** parameter $\mu$ before passing to (B.11).[1]
The residual coefficient is $(\lambda-\mu)/2-a_k\le0$ eventually; the remaining one-step error is $V a_k^2/(2\mu)$ using the actual conditional bound, even if $V=0$. In OPW Lemma B.3, (B.3) p. 18, restricted to the deterministic tail, take the process to be the unnormalized envelope gap, multiplicative error zero, additive error as just given, $r_k=1/B_k$ and $\theta_k=a_k$.[1]
Then (B) pays the weighted process, (C) pays the normalized error, $r_{k+1}-r_k\le a_k/4$ eventually and $\sum\theta_k/r_k=\sum1/k=\infty$. The lemma gives $Z_k\to0$ a.s.; (E) finishes. Thus the broader scope needs no new estimate beyond that earlier proof. Priority of the combined characterization remains a separate question.

**Boundary.** Retain this candidate upper statement for the evidence freeze, subject to external review. Reopen for a specific defect in conditioning, the old comparator, the stopped increment, the scale transfer or an eligible contrary example. This check does not remove attainment, change target regularity or certify feedback policies.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
