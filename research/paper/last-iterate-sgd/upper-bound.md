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
3. There exists such a sequence guaranteeing $\Delta(x_n)=O(B_n)$ almost surely on every admissible instance.

The schedule can depend on the target, not on the instance. Probability one is per instance. In the convergent case take $a_k=1/(kB_k)$ as proved below; (2) implies (3) pathwise. In the divergent case [enlarge the scale](../../proofs/tail-capped-enlargement.md) and apply the [lower bound](lower-bound.md#theorem) once at $T_n=(M_n/n)^{1/4}$. For each schedule a fixed instance has $\Delta(x_n)\ge T_n/2$ infinitely often almost surely. Since $T_n/B_n\to\infty$, even a finite random eventual multiple is impossible, proving (3) implies (1). See [Theorem 1](README.md) for the combined proof.

## Sufficiency by retaining descent

We combine the projected distance estimate and two intermediate envelope estimates of Ou, Paudice and Wang, (4.2)–(4.3), pp. 11–12, the proof of (B.9) and (B.10), p. 20.[1] Smoothing is used only in the proof. We never change the update or restart the stochastic path.

Fix a minimizer $z_*$. Nonexpansiveness and the conditional subgradient inequality give

$$
 2a_k\Delta(x_k)\le \|x_k-z_*\|^2-\mathbb E_k\|x_{k+1}-z_*\|^2+2a_k^2.
$$

Since $a_k^2\le k^{-3/2}/\sqrt{L_1}$, summing expectations yields $\sum_k a_k\mathbb E\Delta(x_k)<\infty$.

For $\mu>0$ write $Y_\mu(x)=\min_{z\in D}\{\Delta(z)+\|x-z\|^2/(2\mu)\}$, with minimizer $z_\mu(x)$ and $v_\mu(x)=(x-z_\mu(x))/\mu$. The minimizer is unique and continuous. For feasible $x$, $0\le Y_\mu(x)\le\Delta(x)\le Y_\mu(x)+\mu/2$ by Lipschitzness. For $\lambda\ge\mu$, write $v=v_\mu(x_k)$. Before bounding its norm by a subgradient norm, the proof of (B.9) gives the first inequality below; (B.10) gives the second.[1]

$$
 Y_\mu(x_k)-Y_\lambda(x_k)\le\tfrac12(\lambda-\mu)\|v\|^2,\qquad
 \mathbb E_k Y_\mu(x_{k+1})-Y_\mu(x_k)\le -a_k\|v\|^2+a_k^2/\mu.
$$

Fix $d>0$, set $\lambda_k=dB_k$ and $Y_k=Y_{\lambda_k}(x_k)$. Use $\lambda=\lambda_k$ and $\mu=\lambda_{k+1}$ on the nonincreasing tail. The two squared norms are identical. Since $B_{k+1}/B_k\ge(1+1/k)^{-1/4}\ge1-1/(4k)$,

$$
 0\le (\lambda_k-\lambda_{k+1})/(2a_k)\le d B_k^2/8\to0.
$$

Thus descent absorbs the variation eventually. Set $r_k=1/B_k$. The remaining conditional increase is at most $c_k=a_k^2/(dB_{k+1})$, with $r_{k+1}c_k\le\sqrt2/(dkL_k)$. Also $0\le r_{k+1}-r_k\le r_k/(4k)=a_k/4$ eventually, $\sum a_k\mathbb E Y_k<\infty$ and $\sum a_k/r_k=\infty$. Lemma B.3, (B.3), p. 18, applied to the nonnegative bounded adapted $Y_k$ with zero multiplicative error and weight $a_k$, gives $r_kY_k\to0$ almost surely.[1] The normalized bias is at most $d/2$, not necessarily vanishing for fixed $d$. Intersect over $d=1/q$ for positive integers $q$ on the same trajectory to conclude $r_k\Delta(x_k)\to0$ almost surely.

## Sufficiency by localization

Alternatively, freeze smoothing on overlapping blocks and use the finite weighted sum to enter each block at low expected cost. This argument works even if we discard the descent term in (B.10).[1]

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

Theorem 4.2 of Ou, Paudice and Wang gives almost-sure little-o at log powers above $1/2$ in a more general setting. Their proof drops descent before (B.11), leaving two normalized costs in (4.4) and (B.19)–(B.22), pp. 12, 20 and 22.[1] For our exact steps and normalization, their deterministic summability test with bounded normalized smoothing is feasible exactly when $\sum 1/(k\sqrt{L_k})<\infty$; see the [implication audit](../../proofs/upper-attribution.md). This restriction belongs to the test, not to SGD. The first proof above is a short consequence of their intermediate estimates: retaining descent reduces the required sum to $\sum (a_k/B_k)^2$. The block proof avoids charging variation altogether. We do not assert priority for either argument.

A [separate proof](../../proofs/dyadic-shadow.md#3-restart-a-comparison-not-the-algorithm) controls the distance to a noiseless projected path on each block and uses a step-weighted version of the suffix argument of Shamir and Zhang, Theorem 2, (5)–(6).[14] Its harmonic term is of smaller order than $B_m$. All three proofs concern the actual last iterate, not the averaged point. See the [proof audit](../../proofs/dyadic-shadow.md) for the constants, independent checks and limits of the comparison.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[14] https://proceedings.mlr.press/v28/shamir13.pdf
