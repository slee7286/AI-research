# A small reporting alphabet forces a large subsequent computation

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-anytime-memory).

Compare the sparse and global constructions in [Growing endpoints](growing-endpoints.md).

In the growing-watch model, display-order memory at a sparse date and a global square-root bound cannot coexist. The obstruction already appears in one watch crossing the date. Using nine watches gives a stronger pointwise bound.

Write $L_s=\ln(10(e+\ln s))$, $w_s=\min(1,\sqrt{L_s/s})$, $W_s=36w_s$ and $U(t)=t\lceil L_t^{1/10}\rceil$. One fixed public-clock machine reads IID Bernoulli$(p)$ bits, using fresh independent coins, without a horizon, watch notification, output readback or other memory. At tick $s$ its state and time give an interval of length at most $W_s$ on every history. For each $p\in[0,1]$ and each deterministic integer $t\ge1$ separately assume
$$
 \Pr_p\{p\in I_s\text{ at every integer }s\in[t,U(t)]\}\ge 9/10.
$$
Let $S_s$ count all possible full configurations at the reporting instant, before any needed work is discarded. The historical peak $P_n$ counts the largest joint alphabet at a tick through $n$, including reporting, transient and failure configurations. In particular $S_s\le P_s$.

**Theorem.** If $P_n=O(\sqrt n)$, then
$$
 \liminf_{N\to\infty}\frac{S_N L_N^{1/20}}{\sqrt N}\ \ge\ \frac1{360}.
 \tag{1}
$$
In particular $P_N\sqrt{L_N/N}\to\infty$. Without any global bound, for each fixed $C>0$, put $R=\lceil(360C+1)^2\rceil$. At every sufficiently large $N$ with $P_N\le C\sqrt{N/L_N}$ one must have
$$
 \max_{N<s<RN} S_s\ \ge\ \frac{9}{64\,R\,36^4}\,\frac{N}{L_N^2}.
 \tag{2}
$$
The threshold in (2) can depend on $C$, not on the machine. This charges an actual later alphabet, not a peak inherited from the past. Neither constant is asserted optimal.

## 1. A cut at a report

Take integers $1\le N\le m$ and $0<\epsilon<1/2$. Put $J=[\epsilon,1-\epsilon]$, $a=|J|$ and $\rho=\epsilon(1-\epsilon)$. Suppose the probability of true coverage at every tick of $[N,m]$ is at least $\beta$ for every $p\in J$. Then
$$
 \boxed{\displaystyle
 \beta\ \le\ \frac{S_N W_m}{a}
 +\left(\frac{W_N^3}{128 a\rho^2}
       \sum_{s=N}^{m-1}W_s S_s\right)^{1/3}.}
 \tag{3}
$$
This inequality works for arbitrary deterministic length bounds. It makes no regularity assumption on the entrance law. Use finite alphabets on the indicated pre-terminal layers; an infinite such count gives a trivial bound for positive widths. The final test only needs membership in the final interval, so it can be absorbed in the last transition.

**The graph.** At the cut let $\mu_p(z)=\Pr_p(Z_N=z)$ be the unrestricted law of the full reporting configuration. It includes the effects of all earlier bits and coins, even on paths that failed earlier. Given $Z_s$ and public time, the row producing $Z_{s+1}$ at input bias $v$ is $(1-v)K_{s,0}+vK_{s,1}$. Integrate all local operations and fresh coins into these bit-conditioned kernels. In particular the first such row uses bit $N+1$, not bit $N$. Any data-dependent pending work needed after reporting must already be represented at the cut. The maps can depend arbitrarily on public time. They cannot distinguish histories that have the same sufficient configuration at the same tick. Interior biases give the same support to finite bit strings, so we may work with common alphabets and omit null states.

Fix a target **point** $x\in J$ and a cut state $z$. Let $F_{z,x}(v)$ be the probability, from this fixed state with future bias $v$, of covering the fixed $x$ throughout $[N,m]$, including the report at the cut. Kill on the first miss of $x$. The number of possible bit-using nodes is at most
$$
 A(x)=\sum_{s=N}^{m-1}\sum_y {\bf1}\{x\in I_s(y)\},
 \qquad \int_J A(x)\,dx\le\sum_{s=N}^{m-1} W_s S_s.
 \tag{4}
$$
There is just one live copy of any configuration at a tick. A previously killed path does not rejoin it. This is a test in the argument, not a survival flag available to the machine. It counts the transition producing a miss, including at $m$, and no work after a miss. If $z$ already misses $x$, the test is identically zero. If $m=N$, there is no transition.

**Derivative.** We give the stochastic-row version of the variance and spread argument of Hughes, *Sharp $S^{2/3}$ law for decision graphs*, 26 Dec 2026, [v2](https://zenodo.org/records/25803644), Lemma 4 and Remark 5, pp. 2–3; compare [the live-state argument](live-state-bound.md) and [the growing-watch converse](watch-converse.md). Write $F=F_{z,x}(v)$ and $r=v(1-v)$. For each live node $b$ let $u_b$ be its visit probability and $g_b$ the difference of the conditional expected continuations for next bit one versus zero, averaging fresh coins. Differentiation of the finite product of affine rows gives $F'=\sum_b u_b g_b$. Neither the target nor any entrance probability is differentiated.

The conditional probability of eventual acceptance is a martingale with terminal indicator. Conditioning its next increment first on the bit and summing conditional variances gives $r\sum_b u_b g_b^2\le F(1-F)$. For two independent runs the expected absolute difference of these martingales cannot decrease, by conditional Jensen. At a collision at $b$ the old difference is zero. Opposite next bits have probability $2r$, and conditional on their order the expected absolute difference is at least $|g_b|$. Pad stopped runs by constant continuations. The final expected distance is $2F(1-F)$, so $r\sum_b u_b^2|g_b|\le F(1-F)$. Hölder with the two sums and the node count gives, throughout $J$,
$$
 |F'|^3\le A(x)\left(\sum_b u_b g_b^2\right)
                  \left(\sum_b u_b^2|g_b|\right)
 \le \frac{A(x)}{16\rho^2}.
 \tag{5}
$$

**One reference experiment per entrance state.** For each $z$ with $I_N(z)\cap J\ne\varnothing$ fix $q_z$ at the midpoint of the infimum and supremum of that intersection. Ignore other states. For $x\in I_N(z)\cap J$ we have $|x-q_z|\le W_N/2$. Let $H_z$ be the law of the terminal report when the actual machine continues from $z$ with all future bits of bias $q_z$, **without killing**. This one law does not depend on $x$. By (5) and then inclusion of survival in terminal coverage,
$$
 F_{z,x}(x)\le F_{z,x}(q_z)+\frac{W_N}{2}\left(\frac{A(x)}{16\rho^2}\right)^{1/3}
 \le H_z\{I:x\in I\}+\frac{W_N}{2}\left(\frac{A(x)}{16\rho^2}\right)^{1/3}.
$$
The changed bias is only a comparison experiment. No guarantee conditional on reaching $z$, or at $q_z$ given $z$, has been used.

Multiply by the actual $\mu_x(z)$ and sum over $z$ covering $x$ at $N$. These weights sum to at most one, so the derivative error is paid **once**. In the terminal term alone bound each weight by one and include all retained $z$. Integrating that term over $J$ costs at most $S_N W_m$, since for each $z$
$$
 \int_J H_z\{I:x\in I\}\,dx=\mathbb E_{H_z}|I\cap J|\le W_m.
$$
All integrands are measurable by interval membership and the finite histories (or by integrating a terminal report kernel). Dividing by $a$ and applying concavity to (4) yields (3). In particular, a fast variation in the law of the estimate at $N$ is not being bounded by the number of its states. It is paid by counting possible entrance states in the terminal term.

## 2. Applying the cut across the date

For $N\ge2$ take $t_0=N-1$, $t_{i+1}=U(t_i)$. These starts are deterministic and the machine is the same for all of them. For fixed $1\le k\le9$, set $m=t_k$. For each fixed $p$ the expected number of failed watches among the first $k$ is at most $k/10$. If there is any miss on $[N,m]$, at least one fails. There is no uncovered boundary tick. Thus (3) applies with $\beta=1-k/10$, without conditioning on the report at $N-1$ or taking a union over all starts. For one watch it also applies at every earlier endpoint $N\le m\le t_1$.

For fixed $i$, $t_i\sim N L_N^{i/10}$ by induction: $\ln(t_i/N)=O(\ln L_N)$ implies $L_{t_i}=L_N+o(1)$, and the relative rounding error in the next multiplier is at most $L_{t_i}^{-1/10}=o(1)$. In particular $L_m/L_N\to1$. If $P_s\le B\sqrt s$ eventually, then on this range $\sum W_s S_s\le36B m\sqrt{L_m}$. The cube of the error in (3) is therefore
$$
 O_{\epsilon,B}\big(N^{-1/2} L_N^{2+k/10}\big)=o(1).
$$
As $W_m\sim36N^{-1/2}L_N^{(1-k/10)/2}$, (3) gives
$$
 \liminf_{N\to\infty}\frac{S_N L_N^{(1-k/10)/2}}{\sqrt N}
 \ge \frac{a(1-k/10)}{36}.
$$
First take the limit inferior with $\epsilon$ fixed, then let $\epsilon\downarrow0$. One watch already gives a factor $L_N^{1/20}$ over display order, with limiting lower coefficient $1/40$. Nine give (1), a factor $L_N^{9/20}$ over display order. Ten do not give a positive constant by this argument. No differentiation at $p=0,1$ is required; validity for all means implies every interior restriction used here. Singleton reports contribute zero integrated length, and a singleton entrance intersection has $q_z=x$. The finite initial period is irrelevant to the limits and is never subtracted from $P_N$.

For (2) fix $C,R$ as stated, take $\epsilon=1/4$ and $m=RN\le U(N-1)$ for all sufficiently large $N$. Then $\beta=9/10$, $a=1/2$ and $1/(128a\rho^2)=4/9$. At a cheap date the first term of (3) is at most $72C\sqrt{L_{RN}/L_N}/\sqrt R<1/4$ eventually. The error must exceed $1/2$. Since $W_s$ is nonincreasing (the derivative of $L_s/s$ has sign $1/(e+\ln s)-L_s<0$),
$$
 \sum_{s=N}^{RN-1} S_s\ \ge\ \frac{9}{32 W_N^4}.
$$
Here $S_N\le C\sqrt{N/L_N}=o(W_N^{-4})$ uniformly for fixed $C$. Remove this single term, keep at least half of the bound and divide by at most $RN$ ticks to obtain (2). If any of those later alphabets is infinite, (2) is immediate. Thus earlier peaks cannot be used as a proxy for the required new computation.

## 3. Check by a finite packing instead of reference experiments

Check incompatibility with just $m=U(N-1)$ and grid points $x=1/4+2jW_m\le3/4$, $j\ge0$. Their number $K$ is at least $1/(4W_m)$. Each report at $s$ contains at most $1+W_s/(2W_m)$ grid points. Hence the grid average of $A(x)$ is at most $6\sum_{s=N}^{m-1}W_s S_s$, using $W_s\ge W_m$. Under the global bound, $W_N^3$ times this average tends to zero. All but $o(K)$ grid points thus have $W_N^3 A(x)<36/125$.

For each such point choose a cut state giving conditional survival for its own point at least $9/10$; this exists by averaging the unrestricted cut law. If the same state works for two points $x,y$, its report gives $|x-y|\le W_N$. From that state at future bias $y$, survival for target $x$ has probability at most $1/10$, since the terminal report cannot cover both. At bias $x$ the probability is at least $9/10$. With $\rho=3/16$, (5) forces $W_N^3 A(x)\ge(4/5)^3/(16/9)=36/125$, a contradiction. Consequently $S_N\ge(1-o(1))K$, already excluding display order. This argument requires neither a smooth cut law nor positive overlap of the laws of two different prefixes.

The [sparse construction](growing-endpoints.md) starts a shadow count only after $N$; it is not subject to the global bound. The [square-root controller](growing-watches.md) retains dated alternatives. The [limsup converse](watch-converse.md) does not give (1): here the small future alphabets are a hypothesis and the lower bound is at every sufficiently late cut. We have not proved a positive square-root liminf under that hypothesis, optimality of (2), or a separation in bit order.
