# A projected step is not a proximal step on the loss

30 December 2026 · [ICML D1 trial](../experiments/projected-envelope-proof-credit.md) · [editions and checks](../experiments/projected-envelope-proof-credit-sources.json) · [Theorem 1, upper direction](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass). Written proof, maturity 2. This is a comparison of proofs, not a priority claim.

**Decision.** Condat and Richtárik (CR), Lemma 3.5, give a pointwise inequality for a different update.[44] It does yield the required drift by a short reduction: replace the objective for one step by a supporting plane chosen **before** the response, use their inequality without centering the new error, then pay for using the true objective at the output. The last comparison is necessary for this argument. Even at an optimum the original noise coefficient can be too small for the true envelope. Keep the shorter projected-square proof in the manuscript.

## 1. Claim and notation

Fix any finite positive nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero and $\sum_{n\ge1}1/(nL_n)<\infty$. Set $B_n=(L_n/n)^{1/4}$ and $a_n=1/(nB_n)$ **before** choosing the instance. In every finite dimension let $D$ be nonempty, closed and convex, $f$ globally convex and $H$-Lipschitz, $x_*$ a minimizer on $D$, and $x_1$ any fixed feasible point. Write $g=f-f(x_*)$, $F=g+\iota_D$ with the extended-valued indicator, and

$$
 Y_b(x)=\min_y\{F(y)+\|x-y\|^2/(2b)\},\qquad P_b(x)=\arg\min_y\{F(y)+\|x-y\|^2/(2b)\}.
$$

For $b>0$ this is the trial's $E_b$; $Z_n=Y_{B_n}(x_n)/B_n$ is its $V_n$. Use $V$ for the uniform moment bound. At round $n$, with $x=x_n$ known in $\mathcal F_n$, $G=G_n$ revealed by $\mathcal F_{n+1}$, and $\mathbb E_n$ conditional on $\mathcal F_n$, require

$$
 s=\mathbb E_n G\in\partial f(x),\qquad \mathbb E_n\|G\|^2\le V,\qquad q=x_{n+1}=\Pi_D(x-aG),\qquad a=a_n.
$$

Here $H,V$ are finite nonnegative constants, the subgradient is global, and responses can depend on history. We prove $g(x_n)/B_n\to0$ almost surely **per instance**, without IID, bounded responses, a diameter bound or stopping at an optimizer.

Put $\lambda=B_n$, $\mu=B_{n+1}$, $p=P_\lambda(x)$, $v=(x-p)/\lambda$. Coercivity on $D$ and strict convexity give a unique $p$. Proximal optimality gives $v\in\partial F(p)$ (equivalently, test points on each segment from $p$ and let the fraction tend to zero). Monotonicity for two input points gives nonexpansiveness of $P_\lambda$, hence measurability. Testing $x_*$ gives $\|x-p\|\le\|x-x_*\|$. Since $\|q-x_*\|\le\|x-x_*\|+a\|G\|$, finite induction gives square integrability of all iterates and these comparators. Also $0\le Y_\lambda(x)\le g(x)\le H\|x-x_*\|$.

As $s\in\partial F(x)$, adding the two support inequalities yields

$$
 \langle v,s-v\rangle\ge0,\quad \|v\|\le\|s\|\le\min(H,\sqrt V),\quad
 \mathbb E_n\|G-v\|^2\le V-\|v\|^2. \tag{A}
$$

The first inequality and the comparison with $\|s\|$ are exactly OPW (B.7), p. 19.[1] Expand the square and use conditional Jensen for the moment bounds. These are pre-response facts. On a deterministic tail, writing $r=\lambda/\mu$,

$$
 1\le r\le(1+1/n)^{1/4}\le1+1/(4n),\qquad
 0\le\lambda-\mu\le\lambda/(4n)\le a,\qquad a/\lambda=1/\sqrt{nL_n}\to0. \tag{B}
$$

Use both monotonicities, concavity and eventually $\lambda^2\le4$. We can also require $a\le1$, $\rho:=\lambda-2a\ge\lambda/2>0$. No tail condition is used to define or change the initial updates.

## 2. What the primary lines say

The revision records checked on Dec 30 list only v1 for CR (Nov 24) and Ou, Paudice and Wang (OPW, Nov 18).[43][2] The secondary search lead 2611.24151 is OPW, not CR. The unversioned PDF returned the same bytes as OPW v1.[1]

| Locator in CR v1 | Translation and decision |
|---|---|
| Assumption 1.1 p. 2; (1)–(2) p. 3; Theorem 1.2(i), (9) p. 5.[44] | Write $u$ for the convex smooth forward function, $\ell>0$ for its gradient Lipschitz bound, $R$ for the proper closed convex proximal term. Attained minimum, fixed start at finite distance. Step $t=n-1$ takes $x$ to $\operatorname{prox}_{\gamma R}(x-\gamma(\nabla u(x)+e))$. In the stochastic theorem $e$ is centered given iterate history with an **unconditional** second-moment bound, not necessarily IID. Expected terminal gap for an admissible predetermined finite schedule does not give the claimed event. |
| (16)–(18) p. 9; §3.4 (30)–(31) p. 13.[44] | $\Psi_b$ smooths the **whole** $\Psi=u+R$ with divisor $2b$, $\Psi_0=\Psi$. The example cautions against smoothing just the noise after a noiseless prox. Use the whole-step inequality. |
| Lemma 3.5 (32) p. 13 and proof p. 14.[44] | For $\gamma>0,\ \tau\ge2\gamma,\ \theta=\gamma/\tau,\ \theta+\ell\gamma\le2$, put $\tau'=\tau-2\gamma$. For every input and error, $\Psi_{\tau'}(q)\le\Psi_\tau(x)+\langle B_{\rm CR}(x),e\rangle+c\lVert e\rVert^2$ with the stated prox output. No noise law in this step. In particular an output scale **at least** $\tau'$ also works for that objective by monotonicity. |
| (33) p. 13.[44] | $c=\gamma^2/(2d)$ with $d=\tau-\ell\gamma^2$ if $\ell\gamma\le1$, $d=\tau'+1/\ell$ if $\ell\gamma\ge1$. These agree at equality. It is the price for that update, not a comparison of successive target scales. |
| Appendix A (102)–(103) p. 34, (104)–(110) p. 35, (112)–(115) pp. 36–37.[44] | In the short regime $B_{\rm CR}=-\gamma(x-p_{\rm CR})/\tau-K(\nabla u(p_{\rm CR})-\nabla u(x))$, $K=\gamma^2(\tau-\gamma)/(\tau d)$, $p_{\rm CR}=\operatorname{prox}_{\tau\Psi}(x)$. The long-step correction vanishes. Smooth interpolation (104) and convex support (105) use the prox inclusions (106) and displacements (108). Identity (114) gives six weighted residuals and four squares. The long branch (122) is unnecessary. |

**Two failed direct readings.** With $D=[-1,1]$, $f(y)=|y|$, and $R=\iota_D$, setting $u=f$ lacks smoothness even away from the question of selecting a derivative at zero. With $y=\varepsilon,z=-\varepsilon$, (104) would give a nonnegative residual $2\varepsilon-2/\ell$, false for $0<\varepsilon<\min(1,1/\ell)$.[44]

Moving the loss to $R=F$ changes the step. Take $L_n=256\sqrt n$ (mass $\sum n^{-3/2}/256$), $x_1=1/8$, deterministic sign oracle (zero at zero), $H=V=1$. Then $\lambda=4$, $a=1/4$, $q=-1/8$. With $u=0$, $\ell=1$, zero noise, $\gamma=a$, $\tau=\lambda$, (32) uses soft thresholding and returns zero. Treating the entire response as the error still returns zero and is not centered. The example satisfies the CR step restrictions. Also $\mu=4\cdot2^{-1/8}\ne7/2=\rho$: the profile need not give equality of the two output scales. These are failures of substitutions, not of either theorem.

## 3. A one-step reduction that preserves the projection

**Input.** Freeze the history. Take the affine support $u(y)=g(p)+\langle v,y-p\rangle$, not a smoothness assumption on $f$. It supports $F$ on $D$, even when $v$ includes a constraint normal. To meet attainment on unbounded domains, for each integer $j>\|p-x\|$ use $C=D\cap\overline B(p,j)$ and $R=\iota_C$. The proxy $\Psi=u+R$ has a minimum on this nonempty compact set; for this deterministic comparison take start $x$ with a finite distance bound to a minimizer. Its minimum need not be zero: (32) compares unshifted envelopes, equivalently the same constant cancels on both sides.[44]

Take $\ell=1$, $\gamma=a$, $\tau=\lambda$, $\tau'=\rho$, $e=G-v$. By (B) we are in the short regime and $a/\lambda+a\le2$. The proxy proximal point at the input is $x-\lambda v=p\in C$, so $\Psi_\lambda(x)=Y_\lambda(x)$. Its forward gradient is constant. Thus (104) is identically zero, (105) is normal-cone support, and (103) reduces to $-a v$.[44]

For every response the proxy step is $\Pi_C(x-aG)$, which equals $q$ for all sufficiently large $j$ because then $q\in C\subseteq D$. The inequality holds pointwise for every such test set and response. The proxy need not coincide with the original function even on the smaller set. No radius is used by the algorithm, no conditioning on a future radius and no stochastic theorem for a changing loss. From (32) and (33), since $a^2\le\lambda/2$,

$$
 \Psi_\rho(q)\le Y_\lambda(x)-a\langle v,G-v\rangle+c\|G-v\|^2,\qquad
 c=\frac{a^2}{2(\lambda-a^2)}\le\frac{a^2}{\lambda}. \tag{C}
$$

**Output: the first missing comparison.** Support by itself bounds the proxy from **above** by the original on $C$ (not necessarily outside it), the wrong direction for lifting an upper bound. Instead, test the original at $p$ and lower bound the proxy by its unconstrained affine envelope. Completing a square gives

$$
 \begin{aligned}
 Y_\mu(q)-\Psi_\rho(q)
 &\le \frac{\|q-p\|^2}{2\mu}-\langle v,q-p\rangle+\frac{\rho}{2}\|v\|^2\\
 &=\frac{\|q-x+(\lambda-\mu)v\|^2}{2\mu}-\frac{\mu-\rho}{2}\|v\|^2
 \le \frac{a^2}{2\mu}(\|G\|+\|v\|)^2. \tag{D}
 \end{aligned}
$$

Here $\mu\ge\rho$ and $\|q-x\|\le a\|G\|$ by feasibility. Now the proxy has disappeared. Unlike the use after (33) on p. 14, $G-v$ need not be centered. By (A) the linear term has **nonpositive** conditional expectation, not necessarily zero. The quadratic in (C) costs at most $Va^2/\lambda$, (D) at most $2Va^2/\mu$. Thus

$$
 \mathbb E_n Y_\mu(q)\le Y_\lambda(x)+3Va^2/\mu. \tag{E}
$$

This spends slack in the coefficient but none in the summability condition.

**Independent check of (C) in the slice used.** For any fixed admissible $C$ containing $q$, put $N=(x-a(v+e)-q)/a\in N_C(q)$. Completing the affine square *exactly* gives

$$
 \Psi_\rho(q)-\Psi_\lambda(x)=-a\langle v,e+N\rangle+
 \operatorname{dist}(q-\rho v,C)^2/(2\rho).
$$

Use the weight $h=a/(\lambda-a)$ of CR (109), p. 35.[44] The feasible point $z=(1-h)p+hq$ has $q-\rho v-z=-a\rho(e+N)/(\lambda-a)$. Also $\langle N,p-q\rangle\le0$ gives $(\lambda-a)\langle N,v\rangle\ge a\langle N,e+N\rangle$. After adding $a\langle v,e\rangle$ the difference is bounded by $a^2/[2(\lambda-a)^2]$ times

$$
 \rho\|e+N\|^2-2(\lambda-a)\langle N,e+N\rangle
 =\frac{(\lambda-a)^2}{\lambda}\|e\|^2-\lambda\|N+(a/\lambda)e\|^2.
$$

This even gives $a^2/(2\lambda)$ in place of $c$ for this affine case. No assertion about the optimal CR coefficient over their full class.

## 4. Why the output charge cannot just be dropped

Use the same profile, interval and absolute value as in §2 but start at zero. Choose any deterministic round $n\ge65536$. Return zero until then, an equiprobable sign at that round, and the deterministic subgradient thereafter. The conditional mean belongs to the global subdifferential, the raw second moment is at most one, and the minimum is attained. At the test round $x=p=v=0$, $e=G$, $q=-aG$. Both $a<\mu$ and (B) hold. Indeed $\lambda=4n^{-1/8}\le1$, $a/\lambda=1/(16n^{3/4})$, $\mu/\lambda=(n/(n+1))^{1/8}$. By concavity,

$$
 \frac{\lambda-\mu}{\lambda}\ge\frac{1}{8(n+1)}>
 \frac{1}{64n^{13/8}}=\frac{a^2}{\lambda}.
$$

The proxy with $u=0,R=\iota_C$ has zero envelope at $q$. In contrast, the **true** output proximal point at scale $\mu$ is zero, so

$$
 Y_\mu(q)=a^2/(2\mu)>a^2/[2(\lambda-a^2)]=c,\qquad Y_\lambda(x)=0.
$$

Thus even in conditional expectation one cannot copy (C) with its short-step (33) coefficient for $\ell=1$ directly to the true output. Any predictable linear term against this sign averages to zero. This is a family of one-step tests at arbitrarily late rounds, not infinitely many failures on one trajectory. It refutes neither CR nor the rate. At $n=1$ the same sign check also works: $7/2<\mu<63/16$ by taking eighth powers, $c=1/126$. Here $\lambda-\mu>a$ is allowed for this initial coefficient test, which uses neither (B) nor (D). The late test avoids relying on an initial exception.

## 5. Independent projected-square control

**Fixed parameter first.** Test $Y_\lambda(q)$ at the old $p$, measurable before the response. Statistical independence is not required. Expanding the projected square and applying (A) yields

$$
 \mathbb E_nY_\lambda(q)\le Y_\lambda(x)-a\|v\|^2+Va^2/(2\lambda).
$$

This is already OPW Lemma B.7 (B.10), p. 20, with (B.7), p. 19.[1] Their (2.1) p. 4 and Assumption 6 p. 10 use the projected update and conditional raw moment. Their Theorem 4.2 p. 10 and (B.19) p. 22 use a shifted log family, not the general profile substitution.[1]

At the **output** test $Y_\mu(q)$ at $P_\lambda(q)$, now only in a deterministic comparison. Nonnegativity of $g$ on $D$ gives $Y_\mu(q)\le rY_\lambda(q)$. Consequently after normalization the factor is $r^2$, not $r$. Dropping the negative term and using $r^2\le\sqrt{1+1/n}\le1+1/(2n)$ gives

$$
 \mathbb E_n Z_{n+1}-Z_n\le Z_n/(2n)+r^2 Va^2/(2\lambda^2)
 \le a g(x)/2+\sqrt2 V/(2nL_n). \tag{F}
$$

This pays the increase at index $n$, not with an unproved weighted sum of future gaps. One may instead apply (B.10) with $\mu$ and retain the support in the proof of (B.9) at $P_\mu(x)$, not the relaxed estimate (B.11).[1] With $w=(x-P_\mu(x))/\mu$ the affine support gives $Y_\lambda(x)\ge Y_\mu(x)-(\lambda-\mu)\|w\|^2/2$. The resulting drift has coefficient $(\lambda-\mu)/2-a\le0$ on the **same** $\|w\|^2$ and noise remainder $Va^2/(2\mu)$.

**Compare constants directly.** Testing at $p$ in $Y_\mu(q)$ and using $q=\Pi_D(x-a(v+e))$ gives the pointwise alternative

$$
 Y_\mu(q)-Y_\lambda(x)\le
 \frac{(\lambda-a)^2-\lambda\mu}{2\mu}\|v\|^2
 -\frac{a(\lambda-a)}{\mu}\langle v,e\rangle+\frac{a^2}{2\mu}\|e\|^2.
$$

Indeed the competitor's new squared distance is at most $\|(\lambda-a)v-ae\|^2$. The first coefficient is nonpositive by (B), the second term has nonpositive conditional expectation by (A). The replacement quadratic coefficient is attained at the sign test of §4. This is square expansion, not a claim of CR optimality for a new function class.

**Boundary check.** For $f(y)=y$ on $D=[0,1]$ (same affine extension globally), $P_b(t)=(t-b)_+$ for $t\in D$. If $t\le b$, $Y_b(t)=t^2/(2b)$; otherwise $Y_b(t)=t-b/2$. Hence $Y_\mu(t)/\mu=r^2 Y_\lambda(t)/\lambda$ on $0\le t\le\mu$, including positive values. For $\mu<t\le\lambda$ the difference of right and left sides is $(t-\mu)^2/(2\mu^2)$, and for $t>\lambda$ it is $[(\lambda-\mu)(t-\lambda)+(\lambda-\mu)^2/2]/\mu^2$. At a plateau $\mu=\lambda$ there is no charge. Actual ties are legal: set $L_n=n/\sqrt{2j}$ for $n=2j-1,2j$, $j\ge1$. At a seam $(2j+1)^2>2j(2j+2)$ gives monotone $L$, the ratio steps down, and the mass is finite by comparison to $n^{-3/2}$. The [exact arithmetic checks](../experiments/projected-envelope-proof-credit-sources.json) test the algebra, not the asymptotics.

## 6. From either drift to the actual last gap

Apply projection to $x_*$ instead of the envelope minimizer. Support at $x_n$ gives

$$
 2a_n\mathbb E g(x_n)\le \mathbb E\|x_n-x_*\|^2-\mathbb E\|x_{n+1}-x_*\|^2+V a_n^2.
$$

Thus $\sum a_n\mathbb E g(x_n)<\infty$ since $a_n^2\le n^{-3/2}/\sqrt{L_1}$. This argument does not use the envelope drift. By (B) and (E),

$$
 \mathbb E_n Z_{n+1}\le Z_n+C_n,\qquad
 C_n= a_n g(x_n)/4+3\sqrt2 V/(nL_n),
$$

because $(r-1)Z_n\le a_n g(x_n)/4$ and $a_n^2/\mu^2=r^2/(nL_n)$. This $C_n$ or the right side of (F) is nonnegative, adapted and summable in expectation on a deterministic tail. The finite prefix needs no drift bound. Neither inequality bounds the realized increment.

Since $Z_n/n\le a_n g(x_n)$, the harmonic series forces a deterministic subsequence $m\to\infty$ with $\mathbb E Z_m\to0$. For $\varepsilon>0$ let $T$ be the first $j\ge m$ with $Z_j\ge\varepsilon$ or infinity. Summing conditional drifts multiplied by $1_{\{T>n\}}$ (known before response $n$) keeps the crossing increment and gives, for $N\ge m$,

$$
 \varepsilon\Pr(T\le N)\le\mathbb E Z_{T\wedge N}\le\mathbb E Z_m+\sum_{n=m}^{N-1}\mathbb E C_n.
$$

Send $N$ to infinity then $m$ along the subsequence. Infinitely many visits at or above this level have probability zero. Intersect over $\varepsilon=1/j$ for positive integers $j$ to get $Z_n\to0$ almost surely. The old penalty is not discarded: $g(p)\le Y_\lambda(x)$ and $\|x-p\|^2\le2\lambda Y_\lambda(x)$ imply

$$
 0\le g(x_n)/B_n\le Z_n+H\sqrt{2Z_n}\to0
$$

on that same event, including after visits to the solution set.

## 7. Credit and limits

- **Explicit:** CR (32) propagates a full-step envelope with an exact internal decrement and a predictable linear term; (33) prices noise in its own geometry.[44] Neither requires independence for the pointwise bound. The reduction above uses only the short branch.
- **Short deduction:** use (32)–(33) unchanged for the affine proxy. Monotonicity permits a smaller decrement, but does not change the objective. The support choice, sign in (A), output payment (D), scale check (B) and normalized tail argument supply what the citation alone misses. No additional oracle hypothesis. The added output comparison is an elementary proof step, not an established original contribution.
- **Independent route:** OPW already supply the projected square and signed variation.[1] They suffice without CR, as do the [earlier intermediate estimates](pre-opw-envelope-chain.md). Conversely this convergence proof gives neither CR's exact finite-horizon guarantee nor its minimax constants. Keep the [matrix](../paper/last-iterate-sgd/attribution.md) at short recombination for sufficiency and the combined criterion at synthesis, not priority.
- **Reopen** for an aligned prior derivation, a changed source or a defect in the signs, proxy, output witness or normalization. This is an alternate derivation and falsification by the same integrator, not independent peer review, formal verification or an exhaustive search.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
[43] https://arxiv.org/abs/2611.32428
[44] https://arxiv.org/pdf/2611.32428v1
