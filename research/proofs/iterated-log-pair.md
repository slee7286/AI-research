# Two rates on the same side of every finite log benchmark

[Registered test](../experiments/iterated-log-envelope-separation.md) · [source record](../experiments/iterated-log-envelope-separation-sources.json) · ICML D1, 29 December 2026. Written proof (level 2). The two checks below are different arguments by the same integrator, not a referee report or a Lean verification.

## 1. What the comparison sees

Let $\ell_0(x)=x$, $\ell_{j+1}=\log\ell_j$ (natural logs) and $P_i=\prod_{j=1}^i\ell_j$, with $P_0=1$. A benchmark is $A=\prod_{j=1}^d\ell_j^{\alpha_j}$ on its positive tail, with **fixed** integer $d\ge1$ and **fixed** real powers. We will exhibit two positive finite nondecreasing integer profiles $L^-,L^+$ with $L^\pm_n/n$ eventually nonincreasing to zero, such that

$$
 \forall d,\alpha:\quad \lim_{n\to\infty} L^-_n/A(n)=\lim_{n\to\infty}L^+_n/A(n)\in\{0,+\infty\},
 \qquad \sum_n\frac1{nL^-_n}=\infty,\quad \sum_n\frac1{nL^+_n}<\infty.
$$

Thus even the entire list of **strict sides** cannot decide attainability. The profiles are not equivalent to each other. Nor does this rule out criteria using variable depth or the numerical sequence rather than the list of limits.

For orientation, the classical fixed-depth integral test uses $d\ell_i=dx/(xP_{i-1})$. See Abramov v7, Theorem 2 and (2), p. 2 (a fixed-$K$ ratio test), then (3) and the integral immediately below it, p. 3 (the all-ones divergence).[32]

The first-unequal-power rule is also stated in Lost1's answer 655241, opening condition (28 January 2014).[39]

Here is a direct check including negative exponents. The density $1/(xA)$ eventually decreases since its log derivative in $\log x$ is $-1-\sum_{j\le d}\alpha_j/P_j\to-1$. At the first $r$ with $\alpha_r\ne1$, substitute $y=\ell_r(x)$: the integral becomes the integral of $y^{-\alpha_r+o(1)}$ against $dy$, since each of the finitely many later factors has log $o(\log y)$. Squeeze by powers on the same side of $-1$: convergence iff $\alpha_r>1$. With no such $r$, integrating gives $\ell_{d+1}$ and divergence. **This finite-factor argument is not yet valid for increasing depth.**

## 2. A continuous depth, including the seams

Put $E_0=1$, $E_{k+1}=\exp E_k$. For $E_k\le x\le E_{k+1}$, $k\ge3$, set

$$
 u=\ell_{k+1}(x),\quad t=k+u,\qquad L^-(x)=P_k(x),\quad L^+(x)=P_k(x)t^2.
$$

Use each initial value at $E_3$ on $1\le x<E_3$ and sample at positive integers. On this block $\ell_k$ runs from $1$ to $e$, hence $u$ runs from $0$ to $1$. At $E_{k+1}$ the extra factor in $P_{k+1}$ is exactly $1$ and $\ell_{k+2}=0$. Thus $P_k$ and $t$ agree with the next formulas, including $t=k+1$ from either side. Using $k^2$ alone would introduce upward jumps in $L^+/x$ in the continuous construction.

**Credit.** Ash Malyshev's answer 1931288 (18 September 2016), responding to E. Joseph, already gives the reciprocal density, equal integrals between successive towers and the continuous depth primitive (opening recursion, displays for $I_n$, final recursion for $g$).[8]

Indeed, on our tail, unwinding $k+1$ times gives exactly $f(x)=1/(xP_k)$ and $g(x)=k+1+u=t+1$ in that answer's notation. Its $a_{k+1}$ is $E_k$. Thus the two densities are $g'$ and the derivative of $-1/(g-1)$ inside blocks. The second is an elementary reweighting, not a claim to a new series test. These forum posts are primary records of examples, not peer-reviewed guarantees.

## 3. Uniform slope and integer mass

For every $0\le r<k$ we have the bound

$$
 \sum_{j=r+1}^{k}\frac{P_r}{P_j}\le \frac{3}{\ell_{r+1}}.
$$

In fact, through index $k-1$ all factors are at least $e$. After extracting $1/\ell_{r+1}$ the terms through $k-1$ therefore cost at most $\sum_{i\ge0}e^{-i}<2$ and the terminal term costs at most one since $\ell_k\ge1$. This also handles the single-term case.

Within blocks $d\log\ell_j/d\log x=1/P_j$ and $dt/d\log x=1/P_k$. Consequently

$$
 0\le\frac{d\log L^-}{d\log x}=\sum_{j=1}^k\frac1{P_j}
 \le\frac{d\log L^+}{d\log x}=\sum_{j=1}^k\frac1{P_j}+\frac2{tP_k}
 \le\frac{3+2/3}{\ell_1}.
$$

The bound is eventually below $1/2$. Integrate over any finite tail interval split at the finitely many seams. Continuity cancels all endpoint terms. Thus both profiles are globally nondecreasing, and for late $y\ge x$ their ratios to the argument satisfy $L^\pm(y)/y\le (L^\pm(x)/x)\sqrt{x/y}$. This proves monotonicity **and** decay, including after integer restriction.

Now $du=dx/(xP_k)$, so the two block integrals of $1/(xL^\pm)$ are respectively

$$
 \int_0^1 du=1,\qquad \int_0^1\frac{du}{(k+u)^2}=\frac1k-\frac1{k+1}.
$$

They sum respectively to infinity and $1/3$ on the continuous tail. The positive densities decrease on the whole domain. Each integral from $n$ to $n+1$ lies between the two sampled endpoint values, so the series decisions transfer globally. There is no assertion of exact discrete block mass or of integer tower endpoints.

**Cross-check.** With unit mass for the first density, the second has block mass between $(k+1)^{-2}$ and $k^{-2}$ without using its antiderivative. Conversely the bounded remainder $u$ alone cannot be a global primitive: it drops by one at each reset. The floor-log question 4781658 is different.[4]

In particular the bounded-terminal-iterate reasoning in answer 5072686 (4 June 2025, natural-log discussion before the change of base) would miss that unit on every block if applied here.[40] We do not use that inference or classify the rounded series.

## 4. Why no fixed monomial separates them

Fix $d,\alpha$ and take $k>d$. At the first unequal $r$ write $L^\pm/A=\ell_r^{1-\alpha_r}H_\pm$, with

$$
 H_-=\frac{\prod_{j=r+1}^k\ell_j}{\prod_{j=r+1}^d\ell_j^{\alpha_j}},\qquad H_+=H_-t^2.
$$

In the coordinate $z=\log\ell_r$, differentiation in $\log x$ is converted to differentiation in $z$ by multiplying by $P_r$. Hence for both signs

$$
 \left|\frac{d\log H_\pm}{dz}\right|\le
 \frac{3+\sum_{j=r+1}^d |\alpha_j|+2/3}{\ell_{r+1}}\longrightarrow0.
$$

The bound holds uniformly through each open block and $H_\pm$ are continuous across seams. For any $\epsilon>0$ integrate from a fixed late $z_0$ where the bound stays below $\epsilon$. Then $|\log H_\pm(z)|\le|\log H_\pm(z_0)|+\epsilon(z-z_0)$, proving $\log H_\pm=o(z)$. The two limits are both zero for $\alpha_r>1$ and both infinite for $\alpha_r<1$. If all powers are one, both ratios are at least $\ell_{d+1}\to\infty$. Constants and starting points need not be uniform in the chosen benchmark.

**Independent tail calculation.** Without differentiating, use $\log v\le v/e$ for $v\ge1$ (maximize $\log v/v$). For $k\ge r+2$,

$$
 0\le\log(P_k/P_r)=\sum_{i=r+2}^{k+1}\ell_i\le\frac{\ell_{r+2}}{1-e^{-1}}=o(\ell_{r+1}).
$$

Only the last summand can be below one. Thus $k-r-1$ is bounded by the sum itself and $\log t\le\log(k+1)=o(\ell_{r+1})$. The absolute log of the fixed denominator is at most $\ell_{r+2}\sum_{j>r}^{d}|\alpha_j|$. This recovers both subpower tails even at a reset where the final summand is zero.

## 5. What changes for the last iterate

Apply [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion) with $B^\pm_n=(L^\pm(n)/n)^{1/4}$. Relative to $n^{-1/4}\prod_{j=1}^d\ell_j(n)^{\beta_j}$ take $\alpha_j=4\beta_j$ and fourth roots. The two rates have the very same strict comparisons. Yet $B^+_n/B^-_n=\sqrt{t(n)}\to\infty$ on the tail.

Use the square model unchanged: Euclidean projection onto $[0,1]^2$ from $(1,0)$, globally convex 1-Lipschitz objective, pre-response history containing the current iterate and step, response measurable at the next history, conditional mean a global subgradient and conditional raw second moment at most two. The fixed protocol may depend on time, history and step. The gap $\Delta_n$ is at the actual iterate.

- $a_n=1/(nB^+_n)$, fixed independently of instance and horizon, gives $\Delta_n=o(B^+_n)$ almost surely on each instance separately.
- For every deterministic sequence of finite nonnegative steps, one fixed instance chosen after the schedule but before any draws gives $\limsup_n\Delta_n/B^-_n=+\infty$ almost surely. Even an eventual random finite big-O constant fails.

In particular take the displayed plus schedule and its minus witness. On **that same instance**, intersect just two probability-one events: the last gap is little-o at the larger scale yet exceeds every constant multiple of the smaller infinitely often. No horizon-dependent witness, simultaneous event over schedules, feedback policy or IID-loss restriction is needed.

OPW v1 (2.1) and Definition 2.1, p. 4, and Assumption 6 and Theorems 4.1–4.2, p. 10, use projected SGD under conditional second moments. They fix a different box and instance before all finite predictable policies for a negative-log-power lower obstruction, and obtain an anytime upper guarantee for log powers above $1/2$.[2]

Their (B.19), p. 22, (E.4), p. 35 and (E.10), p. 37, use a fixed log power, weighted step energy and a quarter-power movement estimate respectively.[2] At depth one our two targets are strictly above the log power $1/4$ and below every larger log power. Neither stated rate settles this contrast. That is a distinction from the statements, **not** from the reach of their arguments combined with other work; see the [joint credit analysis](envelope-contribution.md). The example illustrates the criterion rather than establishing priority.

## Sources

[2] https://arxiv.org/pdf/2611.24151v1
[4] https://math.stackexchange.com/questions/4781658/when-does-this-iterated-logarithm-series-converge-diverge
[8] https://math.stackexchange.com/questions/1931193/convergence-of-series-based-on-iteratively-applying-the-logarithm-function/1931288
[32] https://arxiv.org/pdf/1901.05843v7
[39] https://math.stackexchange.com/a/655241
[40] https://math.stackexchange.com/a/5072686
