# A Sharp Summability Criterion for Almost-Sure Last-Iterate Convergence of Projected SGD

Working manuscript · theorem and proof for review · 27 December 2026. Written derivation, not an originality claim, formal verification or independent sign-off.

## Question

How small can the **actual last gap** be along almost every trajectory, if the steps must work at every horizon? A rate bound in expectation does not answer this question. Even a lower bound of a constant times the target infinitely often could rule out little-o while allowing big-O.

For convex nonsmooth problems, Ou, Paudice and Wang (OPW), Theorems 4.1–4.2, p. 10, give a lower obstruction at negative logarithmic powers and an upper guarantee at powers above one half, both at polynomial exponent $-1/4$.[1] Their lower statement allows predictable policies and fixes the instance first.[1] We ask a different, narrower question about deterministic schedules. The two stated rates alone do not decide it. Below the answer is a single series test; determining how much of the combined result is already implicit in earlier proofs remains a [priority question](attribution.md).

## Model

On $D=[0,1]^2$, start at $x_1=(1,0)$. Let $f:\mathbb R^2\to\mathbb R$ be convex and globally 1-Lipschitz in Euclidean norm, possibly nonsmooth. Write $f_*=\min_D f$ and $\Delta_n=f(x_n)-f_*$. An admissible schedule is an infinite deterministic sequence of finite $a_k\ge0$. With $\mathcal F_k$ the pre-response history including $x_k,a_k$, let $G_k$ be $\mathcal F_{k+1}$-measurable and require almost surely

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

Set $r_k=1/B_k$, $a_k=r_k/k$ and write $\mathbb E_k$ for conditional expectation. Projection and the subgradient inequality at a minimizer $z_*$ give

$$
 2a_k\Delta_k\le\|x_k-z_*\|^2-\mathbb E_k\|x_{k+1}-z_*\|^2+2a_k^2.
$$

Since $a_k^2\le k^{-3/2}/\sqrt{L_1}$, telescoping expectations yields $\sum a_k\mathbb E\Delta_k<\infty$. To pass from this sum to the last iterate, retain the descent term in OPW (B.10) and combine it with the intermediate estimate in their proof of (B.9), p. 20, **before** the relaxation to (B.11).[1]

Define $Y_\mu(x)=\min_{z\in D}(f(z)-f_*+\|x-z\|^2/(2\mu))$ for $\mu>0$. Compactness and strict convexity give a unique minimizer $z$, continuous in $x$ by uniqueness and compactness. With $x=x_k$ and $v=(x-z)/\mu$, optimality gives $f(y)\ge f(z)+\langle v,y-z\rangle$ for $y\in D$: compare with $z+t(y-z)$, use convexity and let $t\downarrow0$. Taking $y=x$ and using the support at $x$ gives $\langle s_k,v\rangle\ge\|v\|^2$. Minimizing the affine lower bound with the penalty of parameter $\lambda\ge\mu$ over the whole plane gives $Y_\lambda(x)\ge Y_\mu(x)-(\lambda-\mu)\|v\|^2/2$. At the next point use $z$ as competitor, project and expand the square. Thus

$$
 \mathbb E_k Y_\mu(x_{k+1})\le Y_\lambda(x_k)
 +\big((\lambda-\mu)/2-a_k\big)\|v\|^2+a_k^2/\mu.
$$

Fix $d>0$, $Y_k=Y_{dB_k}(x_k)$, and take $\lambda=dB_k$, $\mu=dB_{k+1}$ on the nonincreasing tail. Since $B_{k+1}/B_k\ge(1+1/k)^{-1/4}\ge1-1/(4k)$, we have $(\lambda-\mu)/(2a_k)\le d B_k^2/8\to0$. Hence the coefficient is eventually nonpositive. Also $0\le r_{k+1}-r_k\le r_k/(4k)$ eventually, by concavity of the fourth root. The conditional expected increase of $r_kY_k$ is therefore at most

$$
 (r_{k+1}-r_k)Y_k+\frac{a_k^2}{d B_{k+1}^2}
 \le a_k\Delta_k/4+\frac{\sqrt2}{d kL_k}.
$$

The right side has summable expectations by (1). The processes are nonnegative, adapted and integrable at each index since $Y_k\le\Delta_k\le\sqrt2$. Robbins–Siegmund in the form of OPW Theorem B.2, (B.2) p. 18, with zero multiplicative error and zero decrease, gives a finite almost-sure limit of $r_kY_k$.[1] It must be zero: $\sum a_kY_k<\infty$ almost surely by Tonelli, whereas $\sum a_k/r_k=\infty$. By Lipschitzness $0\le\Delta_k-Y_k\le d B_k/2$ (maximize $u-u^2/(2dB_k)$ for $u\ge0$). Intersect the events for $d=1/q$ over positive integers $q$ on the **same** trajectory. This proves (2), and (2) implies (3).

### 2. Enlarge the scale without losing divergence

Suppose (1) fails. We need a larger admissible sequence $M$ whose mass still diverges. On a tail $n\ge N$ let $t_n=n/L_n\ge1$ be nondecreasing. Set $w_n=1/(nL_n)$, $S_n=1+\sum_{i=N}^n w_i$, $h_n=1$ through $N$, and

$$
 h_n=\min\{S_n,\sqrt{t_n},h_{n-1}t_n/t_{n-1}\}\quad(n>N),\qquad M_n=L_n h_n.
$$

Each candidate is at least $h_{n-1}$ by induction. Thus $M$ is positive, finite and nondecreasing while $M_n/n=h_n/t_n$ is nonincreasing on the tail and at most $1/\sqrt{t_n}\to0$. For any $C>0$, choose $m\ge N$ with both external caps at least $C$. Induction gives $h_n\ge\min(C,h_m t_n/t_m)$ for $n\ge m$, hence $h_n\to\infty$ even through arbitrarily long plateaus.

The mass comparison $\sum w_n/S_n=\infty$ is classical (Niculescu and Prăjitură, §2, Lemma 2, p. 2).[16] Indeed, each successive doubling of $S$ from index $i$ to $j$ contributes at least $(S_j-S_i)/S_j\ge1/2$. Thus $\sum1/(nM_n)=\sum w_n/h_n=\infty$. The extra cap on relative growth matters: using $S_n$ alone would increase $M_n/n$ at every tie of $t_n$.

### 3. One fixed instance at the enlarged scale

Set $T_n=(M_n/n)^{1/4}$, $u_n=1/(nM_n)$, $A_n=\sum_{k<n}a_k$ and $E=\sum(a_k/T_k)^2$. The following two mechanisms adapt the plateau and step-aware shock arguments of OPW §3.1 and Appendix E, pp. 35–38.[1] Unlike their policy-uniform construction, we choose the branch and all deterministic data **after** the schedule is fixed, **before** any randomness.

**Finite energy.** Let $W_m=\sum_{n\le m}u_n$. Interchange finite sums and apply Cauchy–Schwarz:

$$
 \sum_{n\le m}u_nT_n A_n=\sum_{k<m}(a_k/T_k)\left(T_k\sum_{k<n\le m}n^{-5/4}M_n^{-3/4}\right)\le4\sqrt{E W_m}.
$$

Indeed, the coefficient in parentheses is at most $4T_k M_k^{-3/4}k^{-1/4}=4\sqrt{u_k}$ by integration from $k$. Since $W_m\to\infty$, any eventual positive lower bound on $T_n A_n$ contradicts this inequality. Also $H=\max(1,\sup a_k)<\infty$ since $a_k\le\sqrt E T_k$.

For $b_j=4^{-j}$, $j\ge1$, choose increasing $n_j$ with $m_j=T_{n_j}/b_j$ satisfying $H m_j\le b_j/8$, $m_j A_{n_j}\le b_j/16$ and $m_j\le m_{j-1}/2$ for $j>1$ (last condition only). Decay gives the first and third on a common tail; take $T_n A_n\le b_j^2/16$ there. Define $g=m_j$ on $(b_j/2,2b_j]$, $g=m_1$ above $2b_1$ and $g=0$ on the nonpositive half-line. The bands meet, and the monotone function $g$ takes values in $[0,1]$. Its integral $f(t,s)=\int_0^t g(v)\,dv$ is convex, globally 1-Lipschitz and minimized at zero. The deterministic response $(g(t),0)$ is a global supporting slope even at jumps.

Writing $x_k=(y_k,0)$, we have $a_k g(y_k)\le y_k/4$ by construction, so projection is inactive. First entry below or at $2b_j$ is from above and leaves $y_k>3b_j/2$. Subsequent travel through $n_j$ is at most $m_j A_{n_j}\le b_j/16$. Hence $y_{n_j}>b_j$, also if there was no entry. Integrating just over $(b_j/2,b_j]$ gives $\Delta_{n_j}\ge T_{n_j}/2$.

**Infinite energy.** Take $f(t,s)=|t|$ and independent uniforms $U_k$ on $[0,1]$, with $\mathcal F_k=\sigma(U_i:i<k)$. At a zero step return $(1,0)$ and set $p_k=0$. Otherwise set $d_k=1+T_k/a_k$, $p_k=1/(1+d_k^2)$ and return $(1-d_k,0)$ when $U_k<p_k$, $(1+1/d_k,0)$ otherwise. The process is adapted by induction. The conditional mean is $(1,0)$, a subgradient on the whole box. The raw second moment at positive steps is $((1-d_k)^2+(d_k+1)^2)/(1+d_k^2)=2$ and at zero steps it is one. Since

$$
 p_k=\frac{a_k^2}{a_k^2+(a_k+T_k)^2}\ge\tfrac15\min\{1,(a_k/T_k)^2\},
$$

the probabilities have divergent sum. The events $U_k<p_k$ are independent because the thresholds are deterministic. They recur almost surely by Borel–Cantelli. Each late event pushes the first coordinate up by $T_k$ before clipping, leaving $\Delta_{k+1}\ge T_k\ge T_{k+1}$ since eventually $T_k\le1$ and $T$ does not increase.

**Conclusion.** In either case on one probability-one event there are arbitrarily late $n$ with $\Delta_n/B_n\ge T_n/(2B_n)=h_n^{1/4}/2$. The right side tends to infinity on the whole tail. Thus the limsup is infinite on that instance, excluding even random eventual constants. This proves (3) implies (1).

## Corollary. No smallest attainable logarithmic exponent

For $p\ge0$ set $L_n=(\log(e+n))^{4p}$. Then $L_n/n$ decreases eventually to zero, since $4pn/((e+n)\log(e+n))\to0$. The integral test gives finite mass exactly for $4p>1$. Negative powers are smaller still and are excluded by comparison with the endpoint, not by assuming their $L$ is nondecreasing. Thus the attainable powers in $n^{-1/4}(\log n)^p$ for either guarantee are exactly $p>1/4$. Each target may use its own schedule. The infimum is not attained.

## Limits and review materials

The proof does not interchange schedule and instance, handle general adaptive steps, require a fixed IID sample-loss distribution or classify arbitrary targets outside the monotone class. IID uniforms do not make the time-varying shock laws stationary. The upper proof and the hard examples use the same oracle constraints. A stronger restriction may change the answer.

For line-by-line review see [enlargement and the running-minimum check](../../proofs/tail-capped-enlargement.md), [movement and both instances](lower-bound.md), [retained descent and alternative localization](upper-bound.md), [independent comparison path](../../proofs/dyadic-shadow.md) and [scope of the prior proof](../../proofs/upper-attribution.md). The argument above uses standard convexity, projection and probability results; no empirical estimate or Lean receipt is needed as a hypothesis. These derivations are not substitutes for external review.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[16] https://arxiv.org/pdf/1201.5156v1
