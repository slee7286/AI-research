# A Sharp Summability Criterion for Almost-Sure Last-Iterate Convergence of Projected SGD

Working manuscript · theorem and proof for review · 28 December 2026. Written derivation, not an originality claim, formal verification or independent sign-off.

## Question

How small can the **actual last gap** be along almost every trajectory, if the steps must work at every horizon? A rate bound in expectation does not answer this question. Even a lower bound of a constant times the target infinitely often could rule out little-o while allowing big-O.

For convex nonsmooth problems, Ou, Paudice and Wang (OPW), Theorems 4.1–4.2, p. 10, give a lower obstruction at negative logarithmic powers and an upper guarantee at powers above one half, both at polynomial exponent $-1/4$.[1] Their lower statement allows predictable policies and fixes the instance first.[1] We first ask about deterministic schedules, then allow a private draw of the schedule before play (Corollary 3). We obtain a single series test. Sufficiency follows by combining intermediate OPW estimates. For necessity we replace their pointwise movement bound (E.10) with a weighted liminf, then choose the flat regions **after** the schedule is fixed. This order matters: on their actual hard example a suitable schedule attains $o(n^{-1/4})$ almost surely (Proposition 2). For a private schedule, we apply the same movement argument to a weighted mean of its steps and fix the instance before the draw. We present the criterion as a synthesis of earlier proofs, not as a new lower-bound mechanism; see the [attribution matrix](attribution.md).

A test of step sizes answers a different question. At second moments, Nguyen et al., (2) and Theorems 2.1–2.3, pp. 2, 6–7, 12, study convergence of a prescribed fixed-point iteration.[17] Our steps $1/(kB_k)$ pass their two series conditions even when the target is impossible. Normalizing their (44) gives a rate under stronger drift, and rescaling their Appendix C.2 jumps gives another route to the infinite-energy example.[17] The [comparison](../../proofs/attainable-rate-comparison.md) explains why neither gives the general criterion.

Nor do we claim the finite-energy obstruction as a new slow-convergence principle. The [alternative proof](../../proofs/sparse-clock-priority.md) combines the two-weight Hardy test (Okpoti, Persson and Wedestig, Theorem 1(i) and Remark 1(i)*, pp. 239–241) with the finite-length construction of Siegel and Wojtowytsch (Lemma 2.7 and Example 2.9, pp. 8–11).[20][18] Replacing their rectangular speeds by exponential tails controls the slope of the gradient, so OPW's discrete clock bound (B.13), p. 21, applies even to the largest step.[1] One objective then witnesses all the slow times.

Li, Chen and Wang (Definitions 2.1–2.2 and Theorem 2.3, pp. 3–4) give a series frontier for time-uniform confidence bounds in smooth unconstrained SGD with conditionally norm-sub-Gaussian noise.[19] Their test at $h(n)=\sqrt{L_n}$ matches ours by dyadic grouping, but their gap scale is then $B_n^2$. Matching $B_n$ instead makes their series converge even for $L_n=1$. They use both horizon-dependent quadratics and a fixed Gaussian example (Theorem 4.1, §§4.1–4.3 and Appendix C).[19] Their epoch calculation (proof of Lemma 4.8, p. 28) can replace Hardy after reweighting, though their confidence theorem does not directly transfer.[19] See the [joint derivation](../../proofs/fixed-law-frontier.md).

## Model

On $D=[0,1]^2$, start at $x_1=(1,0)$. Let $f:\mathbb R^2\to\mathbb R$ be convex and globally 1-Lipschitz in Euclidean norm, possibly nonsmooth. Write $f_*=\min_D f$ and $\Delta_n=f(x_n)-f_*$. In Theorem 1 an admissible schedule is an infinite deterministic sequence of finite $a_k\ge0$. With $\mathcal F_k$ the pre-response history including $x_k,a_k$, let $G_k$ be $\mathcal F_{k+1}$-measurable and require almost surely

$$
 s_k:=\mathbb E[G_k\mid\mathcal F_k]\in\partial f(x_k),\qquad
 \mathbb E[\|G_k\|^2\mid\mathcal F_k]\le2,\qquad
 x_{k+1}=\Pi_D(x_k-a_kG_k).
$$

The subgradient is global, the second moment is raw, and projection is Euclidean. The protocol is fixed before the run but may use time, history and the current step. It need not sample a stationary loss distribution.

## Theorem 1. Exact criterion

Let $L_n$ be positive, finite and nondecreasing for positive integers $n$, with $L_n/n$ eventually nonincreasing to zero. Write $B_n=(L_n/n)^{1/4}$. The following are equivalent:

1. $\displaystyle \sum_{n\ge1}\frac1{nL_n}<\infty$.
2. There exists an admissible horizon-free schedule that gives $\Delta_n=o(B_n)$ almost surely on every admissible instance.
3. There exists an admissible horizon-free schedule that gives $\Delta_n=O(B_n)$ almost surely on every admissible instance.

Each schedule may depend on the target, not the instance. The event of probability one is per instance; in (3) both the eventual constant and the starting index may be finite random variables. When (1) holds, take $a_k=1/(kB_k)$. Otherwise **for every schedule there is one fixed instance** such that

$$
 \mathbb P\!\left(\limsup_{n\to\infty}\frac{\Delta_n}{B_n}=+\infty\right)=1.
$$

In terms of the target itself, the same series is $\sum_n1/(n^2 B_n^4)$ because $L_n=n B_n^4$. This is a reparametrization: $n B_n^4$ must still be nondecreasing and $B_n$ eventually nonincreasing to zero. No slow variation is assumed.

## Proof

### 1. A schedule for finite mass

Set $r_k=1/B_k$, $a_k=r_k/k$ and write $\mathbb E_k$ for conditional expectation. Fix a minimizer $z_*$. Projection and the supporting plane at $x_k$ evaluated at $z_*$ give

$$
 2a_k\Delta_k\le\|x_k-z_*\|^2-\mathbb E_k\|x_{k+1}-z_*\|^2+2a_k^2.
$$

Since $a_k^2\le k^{-3/2}/\sqrt{L_1}$, telescoping expectations yields $\sum a_k\mathbb E\Delta_k<\infty$. To pass from this sum to the last iterate, retain the descent term in OPW (B.10) and combine it with the intermediate estimate in their proof of (B.9), p. 20, **before** the relaxation to (B.11).[1]

Define $Y_\mu(x)=\min_{z\in D}(f(z)-f_*+\|x-z\|^2/(2\mu))$ for $\mu>0$. Compactness and strict convexity give a unique minimizer $z$, continuous in $x$ by uniqueness and compactness. With $x=x_k$ and $v=(x-z)/\mu$, optimality gives $f(y)\ge f(z)+\langle v,y-z\rangle$ for $y\in D$: compare with $z+t(y-z)$, use convexity and let $t\downarrow0$. Taking $y=x$ and using the support at $x$ gives $\langle s_k,v\rangle\ge\|v\|^2$. Minimizing the affine lower bound with the penalty of parameter $\lambda\ge\mu$ over the whole plane gives $Y_\lambda(x)\ge Y_\mu(x)-(\lambda-\mu)\|v\|^2/2$. At $x_{k+1}$ use the same $z$ computed at $x_k$. It is $\mathcal F_k$-measurable. After projection, expanding the square gives cross term $-a_k\langle v,s_k\rangle$ in conditional expectation and remainder at most $a_k^2/\mu$. Thus

$$
 \mathbb E_k Y_\mu(x_{k+1})\le Y_\lambda(x_k)
 +\big((\lambda-\mu)/2-a_k\big)\|v\|^2+a_k^2/\mu.
$$

Fix $d>0$, $Y_k=Y_{dB_k}(x_k)$, and take $\lambda=dB_k$, $\mu=dB_{k+1}$ on the nonincreasing tail. Since $B_{k+1}/B_k\ge(1+1/k)^{-1/4}\ge1-1/(4k)$, we have $(\lambda-\mu)/(2a_k)\le d B_k^2/8\to0$. Hence the coefficient is eventually nonpositive. Also $0\le r_{k+1}-r_k\le r_k/(4k)$ eventually, by concavity of the fourth root. Thus $\mathbb E_k[r_{k+1}Y_{k+1}]-r_kY_k$, not necessarily the realized increment, is at most

$$
 (r_{k+1}-r_k)Y_k+\frac{a_k^2}{d B_{k+1}^2}
 \le a_k\Delta_k/4+\frac{\sqrt2}{d kL_k}.
$$

The two terms have summable expectations by the distance estimate and (1), respectively. The processes are nonnegative, adapted and integrable at each index since $Y_k\le\Delta_k\le\sqrt2$. Robbins–Siegmund in the form of OPW Theorem B.2, (B.2) p. 18, with zero multiplicative error and zero decrease, gives a finite almost-sure limit of $r_kY_k$.[1] The limit must be zero: $\sum_k (r_kY_k)/k=\sum_k a_kY_k<\infty$ almost surely by Tonelli and the distance estimate, whereas $\sum_k 1/k=\infty$. By Lipschitzness $0\le\Delta_k-Y_k\le d B_k/2$ (maximize $u-u^2/(2dB_k)$ for $u\ge0$). Intersect the events for $d=1/q$ over positive integers $q$ on the **same** trajectory. This proves (2), and (2) implies (3).

### 2. Enlarge the scale without losing divergence

Suppose (1) fails. We need a larger admissible sequence $M$ whose mass still diverges. On a tail $n\ge N$ let $t_n=n/L_n\ge1$ be nondecreasing. Set $w_n=1/(nL_n)$, $S_n=1+\sum_{i=N}^n w_i$, $h_n=1$ through $N$, and

$$
 h_n=\min\{S_n,\sqrt{t_n},h_{n-1}t_n/t_{n-1}\}\quad(n>N),\qquad M_n=L_n h_n.
$$

At $N$ both external caps are at least one. For $n>N$ each candidate is at least $h_{n-1}$ by induction. Thus $M$ is positive, finite and nondecreasing while $M_n/n=h_n/t_n$ is nonincreasing on the tail and at most $1/\sqrt{t_n}\to0$. For any $C>0$, choose $m\ge N$ with both external caps at least $C$. Induction gives $h_n\ge\min(C,h_m t_n/t_m)$ for $n\ge m$, hence $h_n\to\infty$ even through arbitrarily long plateaus.

The mass comparison $\sum w_n/S_n=\infty$ is classical (Niculescu and Prăjitură, §2, Lemma 2, p. 2).[16] Indeed, each successive doubling of $S$ from index $i$ to $j$ contributes at least $(S_j-S_i)/S_j\ge1/2$. Thus $\sum1/(nM_n)=\sum w_n/h_n=\infty$. The extra cap on relative growth matters: using $S_n$ alone would increase $M_n/n$ at every tie of $t_n$.

### 3. One fixed instance at the enlarged scale

Set $T_n=(M_n/n)^{1/4}$, $u_n=1/(nM_n)$, $A_n=\sum_{k<n}a_k$ and $E=\sum(a_k/T_k)^2$. The following two mechanisms adapt the plateau and step-aware shock arguments of OPW §3.1 and Appendix E, pp. 35–38.[1] Unlike their policy-uniform construction, we choose the branch and all deterministic data **after** the schedule is fixed, **before** any randomness.

**Finite energy.** Let $W_m=\sum_{n\le m}u_n$. Interchange finite sums and apply Cauchy–Schwarz:

$$
 \sum_{n\le m}u_nT_n A_n=\sum_{k<m}(a_k/T_k)\left(T_k\sum_{k<n\le m}n^{-5/4}M_n^{-3/4}\right)\le4\sqrt{E W_m}.
$$

Indeed, the coefficient in parentheses is at most $4T_k M_k^{-3/4}k^{-1/4}=4\sqrt{u_k}$ by integration from $k$. Since $W_m\to\infty$, any eventual positive lower bound on $T_n A_n$ contradicts this inequality. Also $H=\max(1,\sup a_k)<\infty$ since $a_k\le\sqrt E T_k$.

For $b_j=4^{-j}$, $j\ge1$, choose increasing $n_j$ with $m_j=T_{n_j}/b_j$ satisfying $H m_j\le b_j/8$, $m_j A_{n_j}\le b_j/16$ and $m_j\le m_{j-1}/2$ for $j>1$ (last condition only). Decay gives the first and third on a common tail; take $T_n A_n\le b_j^2/16$ there. Define $g=m_j$ on $(b_j/2,2b_j]$, $g=m_1$ above $2b_1$ and $g=0$ on the nonpositive half-line. The bands meet, and the monotone function $g$ takes values in $[0,1]$. Its integral $f(t,s)=\int_0^t g(v)\,dv$ is convex, globally 1-Lipschitz and minimized at zero. The deterministic response $(g(t),0)$ is a global supporting slope even at jumps.

Writing $x_k=(y_k,0)$, we have $a_k g(y_k)\le y_k/4$ by construction, so projection is inactive. If $e\le n_j$ is the first index with $y_e\le2b_j$, then $e>1$ and $y_e\ge3y_{e-1}/4>3b_j/2$. From entry onward the slope is at most $m_j$, so $y_e-y_{n_j}\le m_j\sum_{k=e}^{n_j-1}a_k\le b_j/16$, including the empty sum. Hence $y_{n_j}>b_j$, also if there was no entry. Integrating just over $(b_j/2,b_j]$ gives $\Delta_{n_j}\ge T_{n_j}/2$.

**Infinite energy.** Take $f(t,s)=|t|$ and independent uniforms $U_k$ on $[0,1]$, with $\mathcal F_k=\sigma(U_i:i<k)$. At a zero step return $(1,0)$ and set $p_k=0$. Otherwise set $d_k=1+T_k/a_k$, $p_k=1/(1+d_k^2)$ and return $(1-d_k,0)$ when $U_k<p_k$, $(1+1/d_k,0)$ otherwise. By induction $x_k$ is $\mathcal F_k$-measurable, while $G_k$ and $x_{k+1}$ are $\mathcal F_{k+1}$-measurable. The conditional mean is $(1,0)$, a subgradient on the whole box. The raw second moment at positive steps is $((1-d_k)^2+(d_k+1)^2)/(1+d_k^2)=2$ and at zero steps it is one. Since

$$
 p_k=\frac{a_k^2}{a_k^2+(a_k+T_k)^2}\ge\tfrac15\min\{1,(a_k/T_k)^2\},
$$

the probabilities have divergent sum. The events $U_k<p_k$ are independent because the thresholds are deterministic. They recur almost surely by Borel–Cantelli. Each late event pushes the first coordinate up by $T_k$ before clipping, leaving $\Delta_{k+1}\ge T_k\ge T_{k+1}$ since eventually $T_k\le1$ and $T$ does not increase.

**Conclusion.** In either case on one probability-one event there are arbitrarily late iterate indices $n$ ($n_j$ or $k+1$, respectively) with $\Delta_n/B_n\ge T_n/(2B_n)=h_n^{1/4}/2$. For any integer $q\ge1$, the whole tail eventually satisfies $h_n\ge [2(q+1)]^4$. Thus the same instance and event witness every threshold $q$ arbitrarily late, excluding even random eventual constants. This proves (3) implies (1).

## Corollary. No smallest attainable logarithmic exponent

For $p\ge0$ set $L_n=(\log(e+n))^{4p}$. Then $L_n/n$ decreases eventually to zero, since $4pn/((e+n)\log(e+n))\to0$. The integral test gives finite mass exactly for $4p>1$. Negative powers are smaller still and are excluded by comparison with the endpoint, not by assuming their $L$ is nondecreasing. Thus the attainable powers in $n^{-1/4}(\log n)^p$ for either guarantee are exactly $p>1/4$. Each target may use its own schedule. The infimum is not attained.

## Proposition 2. Why the fixed example cannot just be reused

On the specific OPW instance (E.3)–(E.5), p. 35, there is a deterministic schedule with $\sum_k\sqrt k\,a_k^2<\infty$ and $\Delta_n=o(n^{-1/4})$ almost surely.[1] This does not contradict their lower bound at smaller, negative-log targets.

**Proof.** On $[-1,1]\times[-2,2]$ from $(0,2)$ the gap is $(|u|+\phi(v))/2$ with $\phi(v)=\int_0^{|v|}\psi(t)\,dt$, $0<\psi(t)\le\min(t,1)$ for $t>0$ and $0\le\psi'\le1$ by OPW (B.14)–(B.15).[1] Precompute the steps from the profile:

$$
 y_1=2,\quad g_k=\phi(y_k),\quad a_k=\frac{g_k}{2\sqrt k},\quad
 \eta_k=a_k/8,\quad y_{k+1}=y_k-\eta_k\psi(y_k).
$$

Inductively $0<y_k\le2$ and $0<a_k\le k^{-1/2}$. By (E.5) the flat coordinate subtracts $a_k\xi_k\psi(v_k)/2$ with $1/2\le\xi_k\le3/2$, so stays positive without clipping.[1] Since $x\mapsto x-\eta_k\psi(x)$ is increasing and $a_k\xi_k/2\ge\eta_k$, we have $v_k\le y_k$ throughout.

The one-step distance estimate of Siegel and Wojtowytsch (proof of Lemma 3.1, Step 2, p. 14), **before** summing with a constant step, gives[18]

$$
 y_k^2-y_{k+1}^2\ge 2\eta_k g_k-\eta_k^2\psi(y_k)^2\ge\eta_k g_k=\sqrt k\,a_k^2/4.
$$

Thus $e_k=\sqrt k\,a_k^2=g_k^2/(4\sqrt k)$ is decreasing and summable. Hence $ke_k\to0$ by summing over the last half of each prefix, so $k^{1/4}\phi(v_k)\le2\sqrt{ke_k}\to0$. Also $y_k\to0$, forcing $\sum a_k=\infty$ since $y_{k+1}\ge(1-a_k/8)y_k$.

In (E.4), $h_k\ge k^{-1/4}$ for $k\ge16$, so shock probabilities are at most $e_k/2$.[1] Almost surely shocks cease. As $g_{k+1}\ge g_k-\eta_k\ge15g_k/16$, we have $a_{k+1}\ge a_k/2$. Thereafter, if $|u_k|>a_k$, its magnitude decreases by $a_k/2$. Divergent total steps force entry into $|u_k|\le a_k$, whence $|u_{k+1}|\le a_k/2\le a_{k+1}$. Thus $k^{1/4}|u_k|\to0$. This [short deduction](../../proofs/opw-escape-credit.md) explains the change of witness; we claim no separate novelty.

## Corollary 3. Private randomization before play

Theorem 1 and its logarithmic threshold still hold if the learner can choose any Borel law $\mu$ on infinite sequences of finite nonnegative steps, then draw the schedule privately before play, independently of oracle innovations. On divergence **for each law there is one instance, fixed before the draw**, with infinite normalized limsup almost surely jointly over the schedule and oracle. The oracle observes the current step, not the seed or future steps.

**Proof.** A point mass suffices on convergence. On divergence a hard instance for each realized schedule would put the choices in the wrong order. Instead write $S_n(a)=\sum_{k<n}a_k$, $E(a)=\sum_k(a_k/B_k)^2$ and set $t(a)=(1+E(a))^{-1/2}$, zero at infinity. Form the deterministic sequence $b_k=\int t(a)a_k\,d\mu(a)$. Since $0\le t(a)a_k\le B_k$, each integral exists even if the first step has infinite mean. Jensen and Tonelli give $E(b)\le\int\sum_k(t(a)a_k/B_k)^2\,d\mu(a)\le1$. Thus $\liminf_n B_nS_n(b)=0$ by the finite-prefix estimate in §3 of the proof of Theorem 1 with $M=L$ (no enlargement). For $\delta_j=2^{-4j}$ choose increasing $n_j$ with $B_{n_j}S_{n_j}(b)\le 2^{-j}\delta_j$ and $T_j=\delta_j/B_{n_j}\ge j$, possible since $B_n\to0$. Then

$$
 \int\sum_j t(a)\frac{S_{n_j}(a)}{T_j}\,d\mu(a)=\sum_j\frac{S_{n_j}(b)}{T_j}\le\sum_j2^{-j}<\infty.
$$

Since $t>0$ on finite energy, $S_{n_j}(a)=o(T_j)$ there almost surely. Only the law entered the choice of times. No moment bound on the schedule was needed.

Smooth the sparse speeds of Siegel and Wojtowytsch (Lemma 2.7, Example 2.9)[18] using exponentials: set $R_j=4T_j$ and $z(t)=\sum_{j\ge1}2^{-j-1}e^{-t/R_j}$ for $t\ge0$. Let $q=-z'$, and define $F(z(t))=\int_t^\infty q(s)^2ds$ and $F(0)=0$. The series and two derivatives converge uniformly, $z$ decreases from $1/2$ to zero, $0<q\le1/8$ and $0\le-q'\le q/4$. Thus $F'(z(t))=q(t)$ and $0\le F''(z(t))\le1/4$ in the interior. Since $F(z(t))\le q(t)z(t)$, $F'(0)=0$ on extending evenly. Extend by tangents outside $[-1/2,1/2]$. The resulting function is convex. Keeping the $j$th squared term gives $F(z(R_j))\ge4^j B_{n_j}/(32e^2)$.

Take $f(u,v)=F(u-1/2)+v/2$, with minimum zero on $D$ and Lipschitz constant at most $\sqrt{17}/8$. Return $(\xi F'(u-1/2),1/2+Z)$ at each round, with fresh independent $\xi$ uniform on $[1/2,3/2]$ and mark $m\ge1$ of mass $2^{-m}$. For $a_k>0$, set $A=1+mB_{k+1}/a_k$ and take $Z=\pm A$ with probability $1/(4A^2)$ each, zero otherwise; at zero steps set $Z=0$. Use independent fresh draws for this last choice. Even given the schedule and past innovations the mean is the gradient and the raw second moment is at most $13/(12\cdot64)+1/4+1/2<2$. Conditioning on the realized schedule is for analysis only: the Borel kernel reads just $k,x_k,a_k$. The tower property gives the same bounds for the observed pre-response history. Both components are always present, as in OPW (E.4)–(E.7).[1]

Almost surely $y_k=|u_k-1/2|$ never vanishes: clipping cannot hit the interior center and each positive step would require a single exact $\xi$. On finite energy, eventually $a_k\le1$, so $y_{k+1}=y_k-a_k\xi F'(y_k)\ge y_k/2$ with no clipping. Since $F'$ is $1/4$-Lipschitz, $F'(y_{k+1})\ge F'(y_k)/2$. The clock $C(y)=\int_y^{1/2}ds/F'(s)$ therefore advances at most $3a_k$ per step, as in OPW (B.13), (E.12).[1] Since $C(z(t))=t$, eventually $C(y_{n_j})\le C_0+3T_j\le R_j$ where $C_0=C(y_K)$ for any sufficiently late finite $K$ on this path. We neither condition on $K$ nor bound $C_0$ uniformly over draws: $T_j\to\infty$ absorbs it. Thus $\Delta_{n_j}/B_{n_j}\to\infty$.

Fix any infinite-energy schedule. For each fixed mark $m$, hits with that mark, $a_k>0$ and $Z=-A$ depend only on fresh round draws once the schedule is fixed. They are independent across rounds, with probabilities eventually at least $2^{-m}\min(1,(a_k/B_k)^2)/(4(1+m)^2)$ since $B_{k+1}\le B_k$. The sum diverges. At a hit we project $v_k+a_k/2+mB_{k+1}$, so from every pre-state $v_{k+1}\ge\min(1,mB_{k+1})$ infinitely often almost surely. The normalized gap is then at least $m/2$ arbitrarily late. Intersect over integer marks. The iterates are Borel in the schedule and innovations by recursion, so the infinite-limsup event is measurable. Its sections have probability one for $\mu$-almost every finite-energy schedule and every infinite-energy schedule. Integrating gives the joint assertion. See the [mixed-law audit](../../proofs/mixed-energy-audit.md), the [alternative proof by truncation](../../proofs/randomized-schedules.md) and the [direct specialization of OPW’s two-coordinate example](../../proofs/fixed-law-frontier.md#4-one-instance-not-a-mixture-of-impossibility-claims).

## Limits and review materials

Corollary 3 does not fix one instance before all laws. With feedback the distribution used to choose the slow times could depend on the very instance being constructed. We do not settle adaptive steps, fixed IID losses or arbitrary targets outside the monotone class. IID uniforms do not make the time-varying shock laws stationary. The upper proof and the hard examples use the same oracle constraints. A stronger restriction may change the answer.

The earlier [combined comparison, §§3–6](../../proofs/criterion-implication.md) uses a different dyadic schedule to check Proposition 2 on both boxes and gives a second route to necessity: build a growing factor into the selected plateau heights and use OPW (E.8) for the shocks.[1] This bypasses uniform enlargement, not weighted movement. See also [enlargement and the running-minimum check](../../proofs/tail-capped-enlargement.md), [movement and both instances](lower-bound.md), [joined necessity audit](../../proofs/divergent-necessity-audit.md), [retained descent and alternative localization](upper-bound.md), [a second check of conditional drift and all-index convergence](../../proofs/moving-envelope-audit.md), [independent comparison path](../../proofs/dyadic-shadow.md) and [upper attribution](../../proofs/upper-attribution.md). These derivations are not substitutes for external review.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[16] https://arxiv.org/pdf/1201.5156v1
[17] https://arxiv.org/pdf/2602.10580v3
[18] https://arxiv.org/pdf/2310.17610v1
[19] https://arxiv.org/pdf/2609.08537v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
