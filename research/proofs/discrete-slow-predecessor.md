# One slow discrete trajectory from nested intervals

ICML · D1 · 30 December 2026 · [Trial](../experiments/d1-discrete-slow-convergence-credit.md) · [Editions and search](../experiments/d1-discrete-slow-convergence-credit-sources.json) · [Square proof](../paper/last-iterate-sgd/square-proof.md#necessity)

**Decision.** Credit the nesting and the finite product separately. A short combination works, but neither source states the result below. In particular we do not transfer a sampling lower bound to exact gradients. Retain the shorter translated-slope proof in the manuscript.

## 1. Target and inputs

Fix any finite positive nondecreasing profile $L_n$, $n\ge1$, with $L_n/n$ eventually nonincreasing to zero. Write $B_n=(L_n/n)^{1/4}$. Fix any deterministic bounded $a_k\ge0$ of infinite sum such that

$$
A_n=\sum_{k<n}a_k,\qquad \liminf_n B_n A_n=0.
$$

**Then**, before play, we can choose one convex differentiable 1-Lipschitz $f:\mathbb R^2\to\mathbb R$ such that for $D=[0,1]^2$, $x_1=(1,0)$ and $x_{k+1}=\Pi_D(x_k-a_k\nabla f(x_k))$ in Euclidean norm,

$$
\limsup_n \frac{f(x_n)-\min_D f}{B_n}=+\infty.
$$

No random responses. No finite energy or target series condition is used here. Those belong to the separate step that produces the prefix hypothesis.

- **An infinite objective.** Hinder and Jiang v1, §4, (25)–(30), pp. 19–21, nest intervals and add the expected piecewise linear profiles. Lemma 6, (31)–(32), pp. 21–23, gives a component gap outside each minimizing quarter.[146] Use those formulas with fixed signs. Their Theorem 4, p. 23, instead treats an algorithm with sample access (33) and a distribution over instances.[146]
- **A finite trajectory.** Tsai, Fatkhullin, Zhang and He v1, (1), p. 2 and (3), Lemma 2.1(i) and proof, pp. 8–9, use a quadratic with curvature $1/(1+2\sum\eta_k)$ and bound its product below by one minus the sum of the scaled steps.[147] The curvature depends on the list; the supremum is inside the time comparison. Use the product as a comparison path, not the objective. The Huber formula (4) is a remark, not the proof of that lemma.[147]
- **Search lead.** Ou, Paudice and Wang v1, Theorem 4.1, p. 10 and Appendix E, p. 35, use an absolute value and a step-calibrated oracle.[1] Their clock inequality (B.13), p. 21, controls a step given a suitable slope; it does not select the profiles below.[1]

## 2. Fix the whole loss

Set $H=\max(1,\sup_k a_k)$ and $r_i=4^{-i}$ for $i\ge1$. Choose strictly increasing $n_i\ge2$ with $s_i=A_{n_i}$ strictly increasing and

$$
(H+2s_i)B_{n_i}\le r_i^2/(16i).
$$

This is possible because $A_n\to\infty$, $B_n\to0$ and the products have zero lower limit. The first added step is to prescribe **total tail slopes**, not a distribution for hiding random signs. Put

$$
D_i=H+2s_i,\qquad \tau_i=r_i/D_i,\qquad m_i=\tau_i-\tau_{i+1},\qquad w_i=2^i m_i.
$$

Then $\tau_{i+1}\le\tau_i/4$, $0<w_i\le2^{-i}<1$ and $\sum_{j\ge i}m_j=\tau_i$. In Hinder and Jiang take every $v_i=-1$, $\epsilon_i=1/2$ and the above $w_i$.[146] Write $F_i$ for their deterministic (29) with those signs. Rescale both axes: $U_i(t)=2^{-i}(F_i(2t-1)-F_i(-1))/2$ and $U=\sum_i U_i$.

**Sign check.** In these coordinates (25) gives endpoints $0,r_i,3r_i,4r_i$. The last sentence of the Figure 2 caption, p. 21, reverses the signs relative to the graph and (32).[146] Directly from (26) and (29), the weights on the minus and plus samples after taking out $w_i$ are $3/4,1/4$.[146] Their slopes are respectively $(-1,1/3,1,1,1)$ and $(-1,-1,-1,-1/3,1)$ on the five open pieces. Thus $U_i$ has successive slopes

$$
m_i\,(-1,0,1/2,2/3,1).
$$

This verifies the left minimizing interval $[0,r_i]$ without relying on the caption. Each term is nonnegative, vanishes at zero and is $m_i$-Lipschitz, so the sum converges locally uniformly and is convex and $\tau_1$-Lipschitz. Two simultaneous facts follow:

1. $U(t)\ge d_i(t-r_i)$ everywhere, with $d_i=m_i/2\ge3\tau_i/8$, by the $i$th term alone.
2. On $[0,3r_i]$ earlier terms are flat and the remaining terms have total Lipschitz constant at most $\tau_i$. The raw sum is **not** differentiable at $r_i$: the $i$th upward jump is positive and cannot be canceled by convex summands.

Smooth the sum once, at the step bound, not once per horizon:

$$
F(t)=\min_{z\in\mathbb R}\{U(z)+(t-z)^2/(2H)\},\qquad f(t,u)=F(t).
$$

The quadratic gives a unique minimizer $p(t)$ and $h(t)=(t-p(t))/H\in\partial U(p(t))$. Monotonicity of the subgradient and $t=p(t)+Hh(t)$ imply that both $p,h$ are nondecreasing and $h$ is $1/H$-Lipschitz. Supporting $U$ at $p(t)$ and, separately, testing that same minimizer at $t+b$ gives

$$
0\le F(t+b)-F(t)-b h(t)\le b^2/(2H).
$$

So $F$ is convex differentiable with derivative $h$ bounded in magnitude by $\tau_1\le1$. Both $p,h$ fix zero, whence $0\le p(t)\le t$ for $t\ge0$. The slope table gives $0\le h(t)\le\tau_i$ on $[0,3r_i]$ (also at the endpoints). Every map $T_k(t)=t-a_k h(t)$ preserves order and fixes zero since $a_k\le H$. It takes $[0,1]$ into itself and never increases the coordinate there. Thus $x_k=(t_k,0)$ with $t_1=1$, $t_{k+1}=T_k(t_k)$; projection changes nothing and $\min_D f=0$.

## 3. Use each finite product on that one trajectory

Fix $i$ only for the comparison. Normalize the steps in the quadratic argument to $\eta_k=a_k/H$ for $k<n_i$. Then the cited curvature is $H/D_i$, so the product factors are exactly $1-a_k/D_i$.[147] The actual run still takes steps $a_k$. Zero steps insert factors one, allowed in the following proof even though the cited lemma assumes positive steps.[147] For $1\le k\le n_i$ put

$$
y_k=3r_i\prod_{\ell<k}(1-a_\ell/D_i)\ge3r_i(1-A_k/D_i)\ge3r_i/2.
$$

The product bound follows by induction since all factors are nonnegative. Also $y_k\le3r_i$, so $h(y_k)\le\tau_i\le y_k/D_i$. From $t_1\ge y_1$ and order preservation,

$$
t_{k+1}\ge T_k(y_k)\ge y_{k+1}\quad (k<n_i).
$$

Infimizing the affine lower bound from §2 plus the quadratic costs just $Hd_i^2/2$. As $Hd_i\le r_i/2$,

$$
F(t_{n_i})\ge d_i(t_{n_i}-r_i)-Hd_i^2/2
\ge d_i r_i/4\ge 3r_i^2/(32D_i)> i B_{n_i}.
$$

All indices were chosen before the first step. Varying $i$ changes only the comparison, proving the claim.

## 4. Check without the product or affine gap estimate

Reconstruct directly on $(r_i,3r_i)$. Every later component has reached its final slope since $4r_{i+1}=r_i$; earlier ones are flat. Hence the slope there is $c_i=m_i/2+\tau_{i+1}=(\tau_i+\tau_{i+1})/2$. For $2r_i\le t\le3r_i$, $t-Hc_i\in(r_i,3r_i)$ since $Hc_i\le5r_i/8$. Thus the exact minimizer is $t-Hc_i$ and $h(t)=c_i$ throughout this band.

Clip only for accounting: $z_k=\min(t_k,3r_i)$. If $t_k$ is above the cap then $p(t_k)\ge p(3r_i)$; since $T_k=(1-a_k/H)I+(a_k/H)p$, the clipped loss of position is at most $a_k c_i$. Below the cap the same bound follows from monotonicity of $h$. Starting at $z_1=3r_i$ gives $z_2\ge3r_i-a_1 c_i$ even when $a_1=H$ and the map is just $p$. A zero block leaves the state and prefix unchanged. Through $n_i$ the charge is only $s_i c_i\le r_i/2$; it excludes step $n_i$. Thus $t_{n_i}\ge5r_i/2$. Integrating the exact derivative from $2r_i$ to $5r_i/2$ gives a gap at least $r_i c_i/2\ge r_i\tau_i/4$, independently sufficient.

**Scope.** Written level 2, two calculations by the same integrator. This credits a short joint deduction for one deterministic loss per schedule, not a printed deterministic theorem, a universal loss, stochastic necessity by itself or a claim to priority. Reopen for an aligned earlier result, corrected formulas or a defect in the simultaneous bounds.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[146] https://arxiv.org/pdf/2609.34303v1
[147] https://arxiv.org/pdf/2607.02053v1
