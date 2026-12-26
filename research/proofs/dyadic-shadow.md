# Every late iterate from a blockwise comparison

[ICML D4 trial](../experiments/dyadic-noiseless-shadow-transfer.md) · [Source checks](../experiments/dyadic-noiseless-shadow-transfer-sources.json) · Written argument, not a formal certificate or priority claim.

## 1. Claim and strongest objection

Fix a positive finite nondecreasing sequence $L_k$ on the positive integers. Suppose $L_k/k$ is eventually nonincreasing to zero. Set

$$
 B_k=(L_k/k)^{1/4},\qquad w_k=1/(k L_k),\qquad a_k=1/(k B_k).
$$

**Claim.** If $\sum_k w_k<\infty$, this one deterministic, horizon-free schedule, fixed before the instance, gives for every admissible instance

$$
 \mathbb P\left(\lim_{n\to\infty}\frac{f(x_n)-f_*}{B_n}=0\right)=1.
$$

In particular the proposed big-O guarantee holds. The probability-one event need not be common to different instances or different targets. The proof first gives a deterministic eventual multiplier with a random burn-in, then removes that multiplier using the path's finite total weighted gap.

Here $D=[0,1]^2$, $x_1=(1,0)$, $f:\mathbb R^2\to\mathbb R$ is convex and globally 1-Lipschitz, $f_*=\min_D f$, and $\Delta(z)=f(z)-f_*$. All norms and projections are Euclidean. Let $x_k$ be measurable before the response, with respect to $\mathcal F_k$; $G_k$ is $\mathcal F_{k+1}$-measurable and

$$
 x_{k+1}=\Pi_D(x_k-a_kG_k),\quad
 s_k:=\mathbb E_k G_k\in\partial f(x_k),\quad
 \mathbb E_k\|G_k\|^2\le 2,\qquad \mathbb E_k=\mathbb E[\,\cdot\mid\mathcal F_k].
$$

The subdifferential is global. The fixed protocol may use history, time and step. No almost-sure bound on $G_k$, IID samples, smoothness or unique minimizer is assumed. A minimizer exists by compactness. The comparison path is a proof device: the learner neither queries it nor restarts SGD.

**Objection.** The closest preprint might already contain enough to prove the rate. Indeed, the global summation in §2 does not yield the target just by substituting a log power, but the fixed-parameter inequality in that same work suffices with the block argument of §6. The proof below does not establish originality.

## 2. Where the earlier log enters

Ou, Paudice and Wang (OPW), v1, Assumptions 1–2 and (2.1), Definitions 2.1–2.2, pp. 3–4, and Assumption 6 and Theorem 4.2, p. 10, use the same pre-response timing, second-moment model and projected **last point** $X_k$ (response $k$ produces $X_{k+1}$). Their Hilbert-space setting does not require our bounded box or globally Lipschitz objective. Their upper theorem gives almost-sure little-o, not just big-O; their proof selects deterministic steps.[1]

For $t=k+t_0$, $p=1/2+\eta$, $\eta>0$, they use $\log(1+t_0)>4p$ with $t_0\ge2$ and

$$
 \Gamma_k=\gamma_0 t^{-3/4}(\log t)^{-p},\quad
 \lambda_k=\lambda_0 t^{-1/4}(\log t)^{-p},\quad
 r_k=t^{1/4}(\log t)^{-p}
$$

with fixed positive prefactors. The shift guarantees monotonicity, not a logarithmic loss (pp. 11–12 and Lemma B.11, p. 22, (B.19)–(B.22)).[1]

- Projection and the conditional first moment give (4.1)–(4.3), pp. 11–12: $\sum\Gamma_k\mathbb E\Delta(X_k)<\infty$. Square summability already follows from the polynomial power. In Lemma B.3, p. 18, (B.3), $r_{k+1}-r_k\le\Gamma_k/(4\gamma_0)$ and $\Gamma_k/r_k=\gamma_0/t$ provide the normalization and divergent clock. Neither forces $p>1/2$.[1]
- Let $Y_k$ be the gap of the constrained Moreau envelope at scale $\lambda_k$. Lemmas B.4–B.7, pp. 19–20, (B.4)–(B.11), give $0\le Y_k\le\Delta(X_k)$ and (4.4), p. 12. The drift cost before simplification is $\Gamma_k^2\mathbb E_k\|G_k\|^2/(2\lambda_{k+1})+(\lambda_k-\lambda_{k+1})\|s_k\|^2/2$. The second term pays for changing the envelope; the negative descent term in (B.10) is dropped.[1]
- With the uniform moment bound, the two deterministic coefficients after multiplying by $r_{k+1}$ are **each** of order $1/[t(\log t)^{2p}]$. In fact the first, without the factor $1/2$, is $(\gamma_0^2/\lambda_0)\sqrt{1+1/t}/[t(\log t)^{2p}]$; for the second differentiate $\lambda_0 t^{-1/4}(\log t)^{-p}$, obtaining a negative derivative of magnitude $\lambda_0 t^{-5/4}(\log t)^{-p}(1/4+p/\log t)$. Thus (B.22) needs $2p>1$ for this deterministic majorant, even before replacing shifted quantities by constants. This is not a necessity statement about the true state-dependent errors.[1]
- By (B.3) the normalized envelope tends to zero. The final bias estimate (B.8), p. 19, times $r_k$, costs at most $\sigma^2\lambda_0(\log t)^{-2p}/2$, which vanishes for every $p>0$. There is no union over times in this loss and no averaging-to-last step in their upper proof.[1]

Consequently their stated theorem already suffices for a target log power strictly above $1/2$ if a schedule may be chosen for that power. It is not a statement about the exact unshifted schedule here. The interval $1/4<p\le1/2$ is nonempty and not covered by this substitution. Theorem 4.1 has a stronger policy quantifier but different lower scales.[1]

## 3. Restart a comparison, not the algorithm

Take $m=2^r$, $r\ge0$, past the onset of monotonicity of $B$. Throughout $m\le i\le4m$,

$$
 1/\sqrt2\le(m/i)^{1/4}\le B_i/B_m\le1,\qquad
 1/4\le m/i\le a_i/a_m\le1,\qquad (a_i/B_i)^2=w_i.
$$

The first lower estimate uses $L_i\ge L_m$, the second uses $B_i\le B_m$, and the step upper bound follows from $a_i=i^{-3/4}L_i^{-1/4}$. No slow variation is needed.

Choose a Borel map $h(y)\in\partial f(y)$ on $D$. Here are details to avoid a predictability assumption. The supporting hyperplane theorem at $(y,f(y))$ for the closed convex epigraph gives a subgradient: the vertical coefficient of the support cannot be zero since the domain is all of $\mathbb R^2$. Every such vector has norm at most one by applying support and Lipschitzness in its own direction. The graph over $D$ is closed by the defining inequalities and compact since the values are bounded. Subdivide $[-1,1]^2$ recursively into four closed squares with fixed tie order. At each level take the first child of the previous choice meeting the fiber at $y$. For a fixed square the hit set is the projection of a compact graph slice, hence closed. The selected centers are therefore Borel, and their limit belongs to the closed fiber by nestedness and shrinking diameter. This also handles kinks on the boundary.

Within this block write $y_m=x_m$ and $y_{k+1}=\Pi_D(y_k-a_k h(y_k))$ for $m\le k<4m$. The whole comparison path is $\mathcal F_m$-measurable. Set $Z_k=\|x_k-y_k\|^2$. Nonexpansiveness (coordinate clipping), expansion and the two subgradient inequalities give

$$
 \mathbb E_k Z_{k+1}\le Z_k-2a_k\langle x_k-y_k,s_k-h(y_k)\rangle
       +a_k^2\mathbb E_k\|G_k-h(y_k)\|^2\le Z_k+6a_k^2.
$$

Indeed the bracket is nonnegative, and the last conditional moment is at most $2\mathbb E_k\|G_k\|^2+2\|h(y_k)\|^2\le6$. The noise need not be independent of either iterate. All squared distances are bounded by 2.

For $d>0$ let $\tau$ be the first $k\in[m,4m]$ with $Z_k\ge d^2 B_m^2$, or $+\infty$ on a miss. For the stopped process, an increment is zero on $\{\tau\le k\}$ and otherwise has conditional mean at most $6a_k^2$. Since $Z_m=0$, nonnegativity at a miss gives

$$
 \mathbb P\{\max_{m\le k\le4m}\|x_k-y_k\|\ge dB_m\}
 \le\frac{6}{d^2B_m^2}\sum_{k=m}^{4m-1}a_k^2
 \le\frac{6}{d^2}\sum_{k=m}^{4m-1}w_k. \tag{1}
$$

The second inequality uses $B_k\le B_m$, not the reverse. Each positive index belongs to at most two half-open dyadic blocks $[m,4m)$. Hence the sum of the probabilities in (1) is at most $12\sum w_k/d^2$ over the eligible blocks. A union bound over the tail tending to zero (first Borel–Cantelli) gives finitely many exceptions. Intersect over $d=1,1/2,1/3,\ldots$ to obtain on one event of probability one

$$
 R_m:=\max_{m\le k\le4m}\|x_k-y_k\|=o(B_m)
$$

along these dyadic starts. Reusing the same trajectory across overlapping blocks is allowed.

## 4. A uniform deterministic last-point bound

Fix any $2m\le n<4m$ and put $j_0=\lfloor n/2\rfloor$. Write $u_i=\Delta(y_i)$, $A_j=\sum_{i=j}^n a_i$, $M_j=\sum_{i=j}^n a_i u_i/A_j$. This adapts the first-point comparison and telescoping of suffix means in Shamir and Zhang, ICML 2013, Theorem 2, (5)–(6), PDF pp. 4–5 (proceedings pp. 74–75). Their conclusion is in expectation for steps $c/\sqrt t$; here the suffix weights are the actual steps and the comparison is pathwise.[14]

For each $z\in D$, expanding the projected update, using support at $y_i$ and summing gives

$$
 2\sum_{i=j}^n a_i(f(y_i)-f(z))
 \le \|y_j-z\|^2-\|y_{n+1}-z\|^2+\sum_{i=j}^n a_i^2. \tag{2}
$$

The extra point $y_{n+1}$ is available even for $n=4m-1$. With a minimizer, diameter squared 2 and $A_{j_0}\ge m a_m/4$, (2) gives $M_{j_0}\le 4/(ma_m)+a_m/2$. With $z=y_j$, the initial distance is **zero**, so $M_j-u_j\le a_m/2$ since $\sum_{i=j}^n a_i^2\le a_m A_j$. This cancellation prevents the diameter cost from acquiring a harmonic multiplier.

For $j<n$ remove the first term from $A_j M_j$:

$$
 M_{j+1}-M_j=\frac{a_j}{A_{j+1}}(M_j-u_j)
 \le \frac{2a_m}{n-j}.
$$

There is no division by $A_{n+1}$: $M_n=u_n$ is the singleton. Since $m\le n-j_0\le2m$, summing, with $H_q=\sum_{i=1}^q 1/i\le1+\log q$, gives

$$
 u_n\le M_{j_0}+2a_mH_{n-j_0}
 \le 4B_m+a_m(5/2+2\log(2m)). \tag{3}
$$

This bound is uniform over all initial points, choices of subgradients and endpoints in the indicated ranges. The additive term divided by $B_m$ tends to zero because $a_m/B_m=1/\sqrt{m L_m}$ and $L_m\ge L_1>0$.

## 5. Transfer to the actual last iterate

First use (1) at $d=1$. Let $M$ be the first dyadic start past the last exceptional eligible start and at or beyond both the monotonicity onset and a deterministic cutoff after which the additive term in (3) is at most $B_m$. Take the exceptional maximum as zero if empty. This is finite almost surely; it need not be a stopping time. The intervals $[2m,4m)$ for dyadic $m\ge M$ partition all integer times starting at $2M$. In particular $4m$ is covered at start $2m$, not lost to an endpoint convention. By Lipschitzness,

$$
 \Delta(x_n)\le u_n+R_m\le6B_m\le6\sqrt2 B_n\quad(n\ge2M).
$$

**Why even little-o holds.** Fix a minimizer $z_*$. As in OPW (4.2)–(4.3), pp. 11–12,[1] projection and support give

$$
 2a_k\Delta(x_k)\le\|x_k-z_*\|^2-\mathbb E_k\|x_{k+1}-z_*\|^2+2a_k^2.
$$

Here $\sum a_k^2<\infty$ since $a_k^2\le k^{-3/2}/\sqrt{L_1}$. Taking expectations and telescoping bounds $\sum a_k\mathbb E\Delta(x_k)$ by $1+\sum a_k^2$. Thus the nonnegative series is finite almost surely before expectation as well. On that event let $T_m=\sum_{i\ge m}a_i\Delta(x_i)\to0$. Intersect with the single event of §3. Comparing the suffix mean with the actual path gives

$$
 M_{j_0}\le T_m/A_{j_0}+R_m\le4B_m T_m+R_m.
$$

Use the **first** inequality in (3), not the diameter estimate. Uniformly throughout each output interval,

$$
 \frac{\Delta(x_n)}{B_n}\le \sqrt2\left(4T_m+2R_m/B_m+2a_m H_{2m}/B_m\right)\to0. \tag{4}
$$

The two occurrences of $R_m$ pay separately for the suffix comparison and for the final point. The averages are internal inequalities only. The conclusion is for $x_n$ at every sufficiently late time, and even multiplier 1 works eventually with random burn-in. No new schedule or change of model is used.

## 6. Independent implication check using the earlier envelope

How much of this rate is already implicit in OPW? On the **same** dyadic intervals take a fixed $\lambda=d B_m$ per block, $d>0$, instead of (B.19). For $x\in D$ let

$$
 Y(x)=\min_{z\in D}\{\Delta(z)+\|z-x\|^2/(2\lambda)\}.
$$

OPW Lemmas B.5–B.7, pp. 19–20, (B.6), (B.8), (B.10), supply the ingredients.[1] Direct check: the minimizer $z(x)$ is unique by strict convexity and continuous by compactness and uniqueness (every subsequential limit minimizes at the limit point). Using $z=x$ and Lipschitzness gives $0\le Y(x)\le\Delta(x)\le Y(x)+\lambda/2$ by maximizing $r-r^2/(2\lambda)$. Test $z(x_k)$ at the next iterate. Projection and $\langle s_k,x_k-z(x_k)\rangle\ge f(x_k)-f(z(x_k))\ge0$ give

$$
 \mathbb E_k Y(x_{k+1})\le Y(x_k)+a_k^2/\lambda.
$$

The variables are bounded on $D$. Choose a **deterministic analysis index** $j$ minimizing $\mathbb E\Delta(x_i)$ on $m\le i<2m$. Since $a_i\ge a_m/2$ there, $\mathbb E Y(x_j)\le 2B_m\sum_{i=m}^{2m-1}a_i\mathbb E\Delta(x_i)$. This choice neither changes the algorithm nor selects an iterate to return. If some output gap is at least $2dB_m$, the envelope hits $dB_m$ between $j$ and $4m-1$. Stop as in §3, allowing a hit at $j$ and keeping its initial value. Then

$$
 \mathbb P\{\max_{2m\le n<4m}\Delta(x_n)\ge2dB_m\}
 \le \frac2d\sum_{i=m}^{2m-1}a_i\mathbb E\Delta(x_i)
     +\frac1{d^2}\sum_{i=m}^{4m-1}w_i.
$$

The first intervals are disjoint and (4.3) applies by the calculation in §5. The second intervals overlap at most twice. Again sum and intersect over countably many $d$ to recover (4)'s conclusion. This argument needs neither noiseless subgradients nor a suffix inequality. It pinpoints the modest additional step beyond the cited estimates: choose a low-cost entrance in expectation, then keep the smoothing fixed until the end of the block. No change-of-smoothing term is charged across blocks. Treat the rate as a short consequence of earlier estimates **with this localization**, not as stated by OPW or as a cleared novelty claim.

## 7. Adversarial checks and scope

- **Stopped expansion.** Independently write $Z_{4m\wedge\tau}=Z_m+\sum_{k=m}^{4m-1}\mathbf1_{\{\max_{m\le i\le k}Z_i<d^2B_m^2\}}(Z_{k+1}-Z_k)$. The multiplier is known before $G_k$. The sum includes the increment that first crosses, even at $4m$ or with overshoot. Conditioning on no crossing **through the next step** instead would be invalid. This check works for the nonzero starting value in §6 as well.
- **Suffix signs.** Weights $a,b$ and losses $u,v$ give difference $a(v-u)/(a+b)$. With a third weight $c$ and loss $w$, differences are $a[b(v-u)+c(w-u)]/[(b+c)(a+b+c)]$ and $b(w-v)/(b+c)$. Adding them to the full mean returns $w$. Negative differences need no lower bound. At $2m$ the first suffix starts at $m$; at $4m-1$ it starts at $2m-1$. Early irregular steps affect only the starting point.
- **Log powers.** Put $L_n=\log(e+n)^{4p}$, meaning the $4p$ power of the logarithm. For $p=1/4+\epsilon$ with any fixed $\epsilon>0$, the derivative of $\log(e+t)^{4p}/t$ has the sign of $4pt/(e+t)-\log(e+t)$, eventually negative. The ratio tends to zero; the mass is finite by comparison with $1/[n(\log n)^{4p}]$ and the integral test. Since $\log(e+n)/\log n\to1$, the result is little-o at the requested scale. At $p=1/4$ the mass diverges and [D2](iterated-log-transfer.md) actually excludes big-O, also excluding every smaller power by comparison. Thus the attainable log powers for deterministic schedules in this model have infimum $1/4$ and no minimum. This does not select one schedule for all $\epsilon$.
- **General targets.** With [D3](weighted-movement.md), this class has a necessary and sufficient condition for a schedule guaranteeing almost-sure **little-o** on all instances: finite mass. The divergent side gives a recurrent positive normalized gap, not necessarily an infinite limsup at that very scale. No general big-O converse, adaptive lower bound, universal hard instance or fixed IID lower construction is claimed.

The two derivations are by the same integrator; they share the projection estimate and dyadic summability, not independent referees. No Lean theorem for this implication. Reopen for a broken comparison, nonadapted selection, suffix or seam error, an admissible conflicting example, or prior work subsuming the localization.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[14] https://proceedings.mlr.press/v28/shamir13.pdf
