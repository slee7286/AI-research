# An almost-sure rate criterion for the last iterate of projected SGD

## Theorem

Let $D=[0,1]^2$, $x_1=(1,0)$ and $f:\mathbb R^2\to\mathbb R$ be convex and globally 1-Lipschitz, possibly nonsmooth. Write $\Delta(x)=f(x)-\min_D f$. At time $k$, the history $\mathcal F_k$ includes $x_k$ and the step, but not the current response. The $\mathcal F_{k+1}$-measurable response $G_k$ and the Euclidean projection satisfy

$$
 \mathbb E_k G_k\in\partial f(x_k),\qquad
 \mathbb E_k\|G_k\|^2\le 2,\qquad x_{k+1}=\Pi_D(x_k-a_kG_k),
$$

where $\mathbb E_k$ conditions on $\mathcal F_k$. Time- and step-dependent protocols are allowed.

Let $L_n$ be positive, finite and nondecreasing, with $L_n/n$ eventually nonincreasing to zero. Put $B_n=(L_n/n)^{1/4}$. The following are equivalent:

1. $\sum_{k\ge1}1/(k L_k)<\infty$.
2. There exists one deterministic horizon-free sequence of finite nonnegative steps that guarantees $\Delta(x_n)/B_n\to0$ almost surely on every admissible instance.

The schedule can depend on the target, not on the instance. Probability one is per instance. In the convergent case take $a_k=1/(kB_k)$. In the divergent case the [lower bound](lower-bound.md#theorem) gives, for each schedule, a fixed instance with $\Delta(x_n)\ge B_n/2$ infinitely often almost surely. This proves necessity. It does not in general exclude an eventual finite multiple of $B_n$.

## Sufficiency by localization

We use the projected distance and fixed-smoothing estimates underlying Ou, Paudice and Wang, (4.2)–(4.3), pp. 11–12, and (B.8), (B.10), pp. 19–20.[1] The choice of smoothing is local to the proof. We never change the update or restart the stochastic path.

Fix a minimizer $z_*$. Nonexpansiveness and the conditional subgradient inequality give

$$
 2a_k\Delta(x_k)\le \|x_k-z_*\|^2-\mathbb E_k\|x_{k+1}-z_*\|^2+2a_k^2.
$$

Since $a_k^2\le k^{-3/2}/\sqrt{L_1}$, summing expectations yields $\sum_k a_k\mathbb E\Delta(x_k)<\infty$. We will spend each part of this finite sum only once to enter a block at low expected cost.

Take dyadic $m$ beyond the onset of monotonicity of $B$. For $m\le i\le4m$ we have $B_m/\sqrt2\le B_i\le B_m$, by $L_i\ge L_m$ and monotonicity of $B$. Let $j$ minimize $\mathbb E\Delta(x_i)$ among $m\le i<2m$. This index is deterministic for the fixed instance, used only in the analysis. As $a_i\ge a_m/2$ there,

$$
 \mathbb E\Delta(x_j)\le 2B_m\sum_{i=m}^{2m-1} a_i\mathbb E\Delta(x_i).
$$

Fix $d>0$ and **keep $\lambda=dB_m$ constant** from this entrance through the output block. Define

$$
 Y(x)=\min_{z\in D}\left\{\Delta(z)+\|z-x\|^2/(2\lambda)\right\}.
$$

For $x\in D$, $0\le Y(x)\le\Delta(x)\le Y(x)+\lambda/2$ by Lipschitzness and $r-r^2/(2\lambda)\le\lambda/2$. The minimizer $z(x)$ is unique by strict convexity and continuous by compactness and uniqueness. Use $z=z(x_k)$ as competitor at $x_{k+1}$. Projection gives

$$
 \mathbb E_k Y(x_{k+1})\le Y(x_k)
 -\frac{a_k}{\lambda}\langle\mathbb E_k G_k,x_k-z\rangle+\frac{a_k^2}{\lambda}
 \le Y(x_k)+\frac{a_k^2}{\lambda},
$$

since the inner product dominates $f(x_k)-f(z)\ge0$.

Stop at the first $i\in[j,4m-1]$ with $Y(x_i)\ge d B_m$, taking $4m-1$ if there is no hit. Multiply each increment by the indicator that no hit has occurred through its left endpoint. This indicator is known before the response; summing expectations bounds the expected stopped value by $\mathbb E Y(x_j)+\sum_{k=j}^{4m-2}a_k^2/\lambda$. Any gap at least $2dB_m$ on $[2m,4m)$ entails a hit. Using nonnegativity on a miss gives

$$
 \mathbb P\!\left\{\max_{2m\le n<4m}\Delta(x_n)\ge 2dB_m\right\}
 \le \frac{2}{d}\sum_{i=m}^{2m-1} a_i\mathbb E\Delta(x_i)
 +\frac{1}{d^2}\sum_{i=m}^{4m-1}\frac1{iL_i}.
$$

Indeed $a_i^2/B_m^2\le a_i^2/B_i^2=1/(iL_i)$. The first sums use disjoint blocks and the second count each index at most twice. Thus the probabilities sum to a finite number. Almost surely only finitely many blocks fail, by the first Borel–Cantelli lemma; no independence is needed. Intersect over $d=1/q$, $q\ge1$ integral. The output blocks partition the late integers, so $\Delta(x_n)/B_n$ is eventually at most $2\sqrt2/q$ for each $q$ on this same event. This proves sufficiency.

## Logarithmic consequence

For $L_n=(\log(e+n))^{4p}$ with $p\ge0$, the series converges exactly for $p>1/4$ by the integral test. The ratio $L_n/n$ eventually decreases to zero since $4pn/(e+n)<\log(e+n)$ eventually. Thus for every fixed $\epsilon>0$ a deterministic schedule guarantees

$$
 \Delta(x_n)=o\!\left(n^{-1/4}(\log n)^{1/4+\epsilon}\right)\quad\text{almost surely}.
$$

At $p=1/4$ the [iterated-log corollary](lower-bound.md#passing-to-the-endpoint) rules out even big-O, hence also every smaller power. The infimum among attainable log powers for deterministic schedules in this model is therefore $1/4$, and it is not attained. We make no claim that this lower obstruction extends to adaptive policies or IID sample losses.

## Relation to prior methods

Theorem 4.2 of Ou, Paudice and Wang gives almost-sure little-o at log powers above $1/2$ in a more general setting. Their time-varying smoothing incurs two normalized costs in (4.4) and (B.19)–(B.22), pp. 12 and 22.[1] Here no variation cost is paid between blocks. The normalized stochastic cost is instead controlled by $\sum (a_i/B_i)^2$. The question for attribution is whether this localization or an equivalent rate already appears elsewhere.

A [second proof](../../proofs/dyadic-shadow.md#3-restart-a-comparison-not-the-algorithm) controls the distance to a noiseless projected path on each block and uses a step-weighted version of the suffix argument of Shamir and Zhang, Theorem 2, (5)–(6).[14] Its harmonic term is of smaller order than $B_m$. Both proofs concern the actual last iterate, not the averaged point. See the [proof audit](../../proofs/dyadic-shadow.md) for the constants, independent checks and limits of the comparison.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[14] https://proceedings.mlr.press/v28/shamir13.pdf
