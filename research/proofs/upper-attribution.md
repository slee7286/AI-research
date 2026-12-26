# What the earlier envelope proof implies

2026-12-26 · ICML `last-iterate-sgd` · [D1 trial](../experiments/finite-mass-upper-attribution.md) · [sources and search limits](../experiments/finite-mass-upper-attribution-sources.json) · Written derivation (level 2), not a human or Lean review.

**Verdict.** The sharper upper bound is a short consequence of two estimates already in Ou, Paudice and Wang (OPW), **not** of their stated rate or just substituting parameters into their final recursion. The proof of (B.9) and (B.10) use the same squared norm, with opposite signs, on p. 20.[1] Keep it in both places. No localization or new stochastic lemma is needed. Credit the estimates, not just the general method. Priority of the resulting implication remains open.

## 1. Target and direct implication

Write $D=[0,1]^2$, $x_1=(1,0)$, $f$ convex and globally 1-Lipschitz on the plane, $f_*=\min_D f$, $\Delta_k=f(x_k)-f_*$. Let $\mathcal F_k$ include the iterate and step before the response, $G_k$ be $\mathcal F_{k+1}$-measurable, $s_k=\mathbb E_k G_k\in\partial f(x_k)$, $Q_k=\mathbb E_k\|G_k\|^2\le2$ a.s. Here $\mathbb E_k$ conditions on that history. Set $x_{k+1}=\Pi_D(x_k-a_kG_k)$ using Euclidean projection.

For **each** positive finite nondecreasing $L_k$ with $L_k/k$ eventually nonincreasing to zero, put

$$
 B_k=(L_k/k)^{1/4},\quad r_k=1/B_k,\quad a_k=r_k/k,\quad W=\sum_k\frac1{kL_k}.
$$

If $W$ is finite, the claim is that these exact deterministic steps, fixed before any instance and without a terminal horizon, give $\mathbb P(\lim_n r_n\Delta_n=0)=1$ for **every instance separately**. Comparison with existence of some schedule is one-way. This is neither a mean nor a subsequence guarantee.

- OPW Assumptions 1–2, pp. 3–4, (2.1), Definitions 2.1–2.2 and Assumption 6, p. 10: real separable Hilbert space, finite convex objective, closed convex feasible set with a minimizer, deterministic feasible start, orthogonal projection with the same indices. They require a conditional global subgradient in mean and conditional **raw** second moment at most $\sigma^2$. Their filtration permits pre-call randomization and history-dependent responses. Their rate means the ratio tends to zero a.s.[1] Our box supplies these assumptions with $\sigma^2=2$; conversely their assumptions do not enforce our box or global Lipschitz constant. There is no missing stationarity or independence assumption. A variance-only bound would not by itself give the raw bound.
- Their $S_\alpha$ requires positive predictable steps at most $\alpha$; $S_{\rm fin}$ allows any finite nonnegative predictable steps.[1] Our $a_k=k^{-3/4}L_k^{-1/4}$ is positive and at most $a_1$, hence eligible. Eligibility does **not** imply a rate for every eligible sequence.
- Theorem 4.2, p. 10, gives, for each $\eta>0$, existence of a cap, shift and predictable sequence with little-o at shifted log power $p=1/2+\eta$. The proof, pp. 11–12 and Lemma B.11 (B.19), p. 22, exhibits for $t=k+t_0$, $t_0\ge2$, $\log(1+t_0)>4p$ and positive constants $\gamma_0,\lambda_0$:
  $\Gamma_k=\gamma_0 t^{-3/4}(\log t)^{-p}$, $\lambda_k=\lambda_0 t^{-1/4}(\log t)^{-p}$ and normalizer $t^{1/4}(\log t)^{-p}$.[1] This witness is deterministic, horizon-free and instance-independent. Rate equivalence removes the shift in the **conclusion**, not the update. It settles existence for powers above one half (also any target dominating such a scale), not the exact unshifted steps by statement alone. The lower Theorem 4.1 does not supply an upper bound.[1]

## 2. Implication ledger: what survives unchanged

All sums below can start on a deterministic late tail. Fix a minimizer $z_*$. OPW (4.1)–(4.3), pp. 11–12, specialize as follows.[1] Jensen and the support inequality bound the gap by distance; nonexpansiveness gives squared-distance descent; taking expectations and telescoping gives the weighted sum:

$$
 0\le\Delta_k\le\langle s_k,x_k-z_*\rangle\le\sqrt2\|x_k-z_*\|,\qquad
 \mathbb E_k\|x_{k+1}-z_*\|^2\le\|x_k-z_*\|^2-2a_k\Delta_k+2a_k^2,
$$
$$
 2\sum_k a_k\mathbb E\Delta_k\le\|x_1-z_*\|^2+2\sum_k a_k^2<\infty,
 \qquad a_k^2\le k^{-3/2}/\sqrt{L_1}.
$$

For OPW (B.4)–(B.6), p. 19, the closed constrained objective $\Phi$ equals $f+\iota_D$ by continuity. Thus $\Phi(x_k)=f(x_k)$ and $s_k\in\partial\Phi(x_k)$. For $\mu>0$, write $z=P_\mu(x)$ for the unique minimizer of $\Phi(y)+\|x-y\|^2/(2\mu)$, $\Phi_\mu(x)$ for the minimum and $v_\mu(x)=(x-z)/\mu\in\partial\Phi(z)$. The proximal map and envelope are continuous.[1] For deterministic positive smoothing $\lambda_k$, $Y_k=\Phi_{\lambda_k}(x_k)-f_*$ is adapted, nonnegative and bounded by $\Delta_k$ using the feasible competitor $x_k$. Gaps are bounded on the box; the response moments also make all the per-step terms integrable.

For $x=x_k$, $s=s_k$ and $0<\mu\le\lambda$, OPW (B.7)–(B.9), p. 19, give alignment, bias and variation, respectively.[1] Monotonicity gives the first bound; minimizing the affine support plus the quadratic gives the second. The final variation estimate uses the **mean subgradient**:

$$
 \langle s,v_\mu(x)\rangle\ge\|v_\mu(x)\|^2,\quad \|v_\mu(x)\|\le\|s\|,\qquad
 0\le f(x)-\Phi_\lambda(x)\le\lambda\|s\|^2/2,\qquad
 0\le\Phi_\mu(x)-\Phi_\lambda(x)\le(\lambda-\mu)\|s\|^2/2.
$$

OPW Lemma B.7, p. 20, (B.10) bounds the next envelope at the **same** smoothing by the old one minus descent plus noise:[1]

$$
 \mathbb E_k[\Phi_\mu(x_{k+1})-f_*]\le\Phi_\mu(x_k)-f_*-a_k\|v_\mu(x_k)\|^2+a_k^2Q_k/(2\mu).
$$

Take $\lambda=\lambda_k$, $\mu=\lambda_{k+1}\le\lambda$. The proof drops the negative term and invokes (B.9) for (B.11), repeated as (4.4), p. 12.[1] The resulting increment is at most

$$
 \mathbb E_kY_{k+1}-Y_k\le a_k^2 Q_k/(2\mu)+(\lambda-\mu)\|s_k\|^2/2
 \le a_k^2/\mu+\lambda-\mu.
$$

**Normalization test.** In Lemma B.3 (B.3), p. 18, use process $Y$, multiplicative error zero, weight $\theta_k=a_k$ and an adapted nonnegative additive bound $c_k$ on this conditional increment.[1] Monotonicity of $L$ gives $r_{k+1}/r_k\le(1+1/k)^{1/4}$; eventual monotonicity of $B$ supplies the other direction. Thus, by concavity,

$$
 0\le\delta r_k:=r_{k+1}-r_k\le r_k/(4k)=a_k/4,\quad
 \sum a_k\mathbb E Y_k\le\sum a_k\mathbb E\Delta_k<\infty,\quad
 \sum a_k/r_k=\sum1/k=\infty.
$$

Only $\sum r_{k+1}\mathbb E c_k<\infty$ remains for $r_kY_k\to0$ a.s. The final bias is at most $r_k\lambda_k$ since $\|s_k\|^2\le Q_k\le2$.

For comparison, in OPW's own shifted notation write $R_k=t^{1/4}(\log t)^{-p}$. Lemma B.11 (B.19)–(B.22), p. 22, gives square summability, $0\le R_{k+1}-R_k\le\Gamma_k/(4\gamma_0)$ and $\Gamma_k/R_k=\gamma_0/t$ with divergent sum. The terminal factor $R_k\lambda_k=\lambda_0(\log t)^{-2p}$ vanishes.[1] The two unnormalized costs are each of order $t^{-5/4}(\log t)^{-p}$: substitute the step for the first; for the second integrate $-\lambda'(t)=\lambda(t)(1/4+p/\log t)/t$ over one step. Adjacent ratios tend to one. Multiplying by $R_{k+1}$ gives **each** order $1/[t(\log t)^{2p}]$, summable exactly above one half. This explains the two losses without treating them as limits of SGD.

## 3. Exact scope of the coarse test

For our **fixed** $a,r$ the deterministic summability and bias test corresponding to (B.21)–(B.22) has a precise threshold. There exists positive nonincreasing tail smoothing with bounded $r_k\lambda_k$ and

$$
 C=\sum r_{k+1}\big(a_k^2/\lambda_{k+1}+\lambda_k-\lambda_{k+1}\big)<\infty
 \quad\Longleftrightarrow\quad J=\sum r_k^2/k^{3/2}=\sum1/(k\sqrt{L_k})<\infty.
$$

Here the existence quantifier applies to the entire left side. In fact one can require vanishing bias. This is our test of the proof, **not** a converse claimed in OPW.

If $J$ is finite, monotonicity forces $L_k\to\infty$. Use $\lambda_k=r_k/\sqrt k=(kL_k)^{-1/4}$, which decreases and gives $r_k\lambda_k=1/\sqrt{L_k}\to0$. The normalized noise majorant equals $\sqrt{k+1}\,a_k^2$, at most $\sqrt2$ times the summand of $J$. For variation use

$$
 \sum_{k=K}^N r_{k+1}(\lambda_k-\lambda_{k+1})
 = r_K\lambda_K-r_{N+1}\lambda_{N+1}+\sum_{k=K}^N\lambda_k\delta r_k.
$$

The last summand is at most $r_k^2/(4k^{3/2})$. Thus the unchanged recursion and normalization suffice, without requiring OPW's specific shift.

Conversely take $C$ finite and $r_k\lambda_k$ bounded. The same identity bounds $\sum\lambda_k\delta r_k$ and hence $\sum\lambda_{k+1}\delta r_k$. Cauchy–Schwarz with the noise sum gives $\sum a_k\sqrt{r_{k+1}\delta r_k}<\infty$. But on this tail

$$
 a_k\sqrt{r_{k+1}\delta r_k}\ge 2r_k\delta r_k/\sqrt{k},\qquad
 r_{k+1}^2-r_k^2\le3r_k\delta r_k.
$$

The first follows by squaring and using $4k\delta r_k\le r_k\le r_{k+1}$, including zero increments. The second uses $r_{k+1}\le2r_k$. Hence the left side below stays bounded:

$$
 \sum_{k=K}^N\frac{r_{k+1}^2-r_k^2}{\sqrt{k}}
 =\frac{r_{N+1}^2}{\sqrt N}-\frac{r_K^2}{\sqrt K}
 +\sum_{i=K+1}^N r_i^2\left(\frac1{\sqrt{i-1}}-\frac1{\sqrt i}\right).
$$

The terminal term is nonnegative, and each difference in parentheses is at least $1/(2i^{3/2})$ by integration. This proves necessity even for irregular increments inside the class.

This tests the displayed **costs**, not just an unlucky upper estimate: for $f(x)=x_1$ (first coordinate), $G_k=(1,0)$ always, $Q_k=\|s_k\|^2=1$ even on the constrained boundary. The normalized additive terms in (4.4) sum to exactly $C/2$, yet the path reaches the minimum since $\sum a_k$ diverges. It is not an algorithmic counterexample. No impossibility for other normalizations or sharper recursions follows.

## 4. Short deduction from the intermediate estimates

At the top of p. 20, **before** replacing $v$ by $s$ in the proof of (B.9), OPW bound $\Phi_\mu(x)-\Phi_\lambda(x)$ by $(\lambda-\mu)\|v_\mu(x)\|^2/2$.[1] Combine this line with (B.10) **before** deleting descent. Both norms are at the old point and the next smoothing, so

$$
 \mathbb E_kY_{k+1}\le Y_k+
 \left(\frac{\lambda_k-\lambda_{k+1}}2-a_k\right)\|v_{\lambda_{k+1}}(x_k)\|^2+
 \frac{a_k^2Q_k}{2\lambda_{k+1}}.
$$

This is the first change, not (B.11). For each fixed $d=1/q$, $q$ a positive integer, use $\lambda_k=dB_k$ on the late tail. Since $B_{k+1}/B_k\ge(1+1/k)^{-1/4}\ge1-1/(4k)$ by convexity, the variation coefficient is eventually dominated by descent:

$$
 0\le\frac{\lambda_k-\lambda_{k+1}}{2a_k}\le\frac{d B_k^2}{8}\to0.
$$

Only the noise remains. Its normalized cost is at most

$$
 r_{k+1}\frac{a_k^2 Q_k}{2\lambda_{k+1}}
 \le\frac{a_k^2}{dB_{k+1}^2}\le\frac{\sqrt2}{d}\frac1{kL_k}.
$$

Indeed $(B_k/B_{k+1})^2\le\sqrt{1+1/k}$ and $a_k^2/B_k^2=1/(kL_k)$. Finite $W$ closes (B.3) by §2. For each $q$, $r_kY_k\to0$ a.s.; **not** $r_k\lambda_k\to0$. Rather $0\le r_k(\Delta_k-Y_k)\le1/q$. Intersect the countably many events for this one process; the limsup is at most every $1/q$, hence zero. No uniform random cutoff in $q$ is required. Neither the output nor the steps depend on smoothing.

## 5. Reverse check and localized alternative

Work backward from all late iterates, without assuming the conclusion of Lemma B.3. For fixed $q$ a finite limit of $r_kY_k$ suffices: a positive limit would contradict $\sum a_kY_k<\infty$ a.s. (Tonelli and §2) since $a_k/r_k=1/k$. The conditional increase of $r_kY_k$ is bounded by $\delta r_kY_k+r_{k+1}c_k$ with summable expectations by §§2 and 4. Apply the nonnegative almost-supermartingale theorem, OPW (B.2), p. 18, with zero multiplicative and descent terms.[1] This supplies the finite limit along **all** indices. Independently recover the needed sign by taking $z=P_\mu(x_k)$ and $v=(x_k-z)/\mu$. Minimizing the affine support at $z$ plus the old penalty gives $\Phi_\lambda(x_k)\ge\Phi(z)+(\mu-\lambda/2)\|v\|^2$. The same $z$ as competitor at the projected next point gives conditional upper bound $\Phi(z)+\mu\|v\|^2/2-a_k\langle s_k,v\rangle+a_k^2 Q_k/(2\mu)$. Subtracting and using alignment reproduces §4. Using $v_\lambda$ or $x_{k+1}$ in just one term would invalidate this check.

The registered [block route](dyadic-shadow.md#6-independent-implication-check-using-the-earlier-envelope) is also licensed by the estimates, but adds an entrance and a stopping argument not used to prove Theorem 4.2.[1] For each sufficiently late dyadic $m$, minimize $\mathbb E\Delta_j$ over $m\le j<2m$ deterministically. Since each step there is at least $1/(2mB_m)$, the minimum is at most $2B_m\sum_{i=m}^{2m-1}a_i\mathbb E\Delta_i$. Fix smoothing $dB_m$ through $4m-1$. By (B.8) the bias is at most $dB_m$; stop the envelope gap at first value at least $dB_m$ from $j$ through $4m-1$, using the last point on a miss. A gap at least $2dB_m$ on the output block forces a hit. Sum (B.10) without descent for updates $j$ through $4m-2$, multiplying each increment by survival **through** its left endpoint. This is predictable, counts the crossing update and handles a hit at $j$ with no updates. The stopped value is nonnegative even on a miss. Dividing its expected bound by $dB_m$ gives

$$
 \mathbb P\{\max_{2m\le n<4m}\Delta_n\ge2dB_m\}
 \le(2/d)\sum_{i=m}^{2m-1}a_i\mathbb E\Delta_i+d^{-2}\sum_{i=m}^{4m-1}1/(iL_i).
$$

Here $B_i\le B_m$ makes $a_i^2/B_m^2\le1/(iL_i)$. Entrance intervals are disjoint and noise intervals overlap at most twice. First Borel–Cantelli, coverage without gaps and $B_n\ge B_m/\sqrt2$ give eventual normalized bound $2\sqrt2 d$ for each tolerance. Intersect as in §4. No independence or endpoints-only inference. Localization is sufficient but not indispensable.

## 6. Separating example and attribution

For $L_k=(\log(ek))^{4p}$, $p=1/4+\epsilon$, $\epsilon>0$, the ratio $L_k/k$ decreases once $\log(ek)>4p$ and tends to zero. The integral test gives finite $W$ exactly for $4p>1$ and finite $J$ exactly for $2p>1$. At $\epsilon=1/8$ the power is $3/8$: $W$ uses $3/2$ but $J$ uses $3/4$. Thus the distinction is real even for smooth scales. The manuscript's $\log(e+k)$ also satisfies the two tests; apply the argument to that sequence itself rather than transferring trajectories.

| Scope | Theorem 4.2 as stated, with its witness [1] | Unchanged cost test, exact steps (§3) | Retained descent (§4) |
|---|---|---|---|
| All admissible finite $W$ | No general implication | Exactly finite $J$ | Exact steps, full class |
| Log power above one half | Existence, shifted steps | Yes | Yes |
| Above one quarter through one half inclusive | Not supplied | No | Yes |

Withdraw any need for an extra argument in the overlapping scope. Elsewhere the small extra inference is to recombine two earlier lines and change the treatment of bias, not to invent a new envelope inequality. The threshold in §3 is for one certificate, not for attainability. The [lower argument](../paper/last-iterate-sgd/lower-bound.md) is separate; this review does not settle the general big-O converse.

**Other leads.** The OPW history lists only v1 at access.[2] Condat and Richtárik, Assumption 1.1 p. 2, (1)–(2) p. 3, Theorem 1.2(i) (9) p. 5, give a fixed-horizon expected bound for a smooth forward term and proximal regularizer. In particular their Lemma 3.5 (32)–(33), p. 13, already decreases the envelope parameter by twice the step.[44] That related idea deserves credit. Placing our nonsmooth loss in the proximal term changes the update; placing it in the forward term lacks smoothness. Hudiani, (1.1)–(1.2) p. 1, Assumption 2.1 pp. 3–4 and Theorem 2.7(2)(b) p. 6, uses unprojected IID sampling with sample gradient regularity and a gap stopped at first optimality, even considering zero momentum.[45] A hit need not be absorbing here. The ICML proximal lead was screened only at abstract level.[6] These are not exhaustive exclusions. Earlier or concurrent derivations, including work behind OPW's own attributions on pp. 19–20, remain a priority risk.[1] Reopen on an aligned source, a sign or measurability defect, or a failed normalization hypothesis; a credit correction alone does not refute the rate.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
[6] https://proceedings.mlr.press/v306/vaidyan26a.html
[44] https://arxiv.org/pdf/2611.32428v1
[45] https://arxiv.org/pdf/2507.07281v4
