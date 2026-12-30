# Which last-iterate rates can one schedule attain?

**Model.** Start at $x_1=(1,0)$ on $D=[0,1]^2$. For convex globally 1-Lipschitz $f:\mathbb R^2\to\mathbb R$, put $f_*=\min_D f$, $\Delta_k=f(x_k)-f_*$. Use Euclidean projection $x_{k+1}=\Pi_D(x_k-a_kG_k)$ and an infinite deterministic sequence of finite $a_k\ge0$. A protocol fixed before draws may use time and pre-response history $\mathcal F_k$ including $x_k,a_k$. Require $G_k$ measurable at $k+1$, with $\mathbb E_k G_k\in\partial f(x_k)$ (global) and $\mathbb E_k\|G_k\|^2\le2$ almost surely, conditioning on $\mathcal F_k$.

**Theorem 1.** For positive finite nondecreasing $L_n$ ($n\ge1$) with $L_n/n$ eventually nonincreasing to zero, set $B_n=(L_n/n)^{1/4}$. Exactly when $\sum 1/(nL_n)<\infty$, some horizon-free schedule depending only on the target guarantees $\Delta_n=o(B_n)$ almost surely on every instance. The same criterion holds for $O(B_n)$, allowing random eventual constants and a separate event per instance. At divergence each schedule admits one fixed instance with $\limsup_n\Delta_n/B_n=+\infty$ almost surely.

## Sufficiency

At finite mass take $a_k=1/(kB_k)$. As in Ou, Paudice and Wang (4.1)–(4.3), expand before projection.[1] For any $\mathcal F_k$-measurable $z\in D$, nonexpansiveness and conditional support give
$$
\mathbb E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(f(x_k)-f(z))+2a_k^2.
$$
All terms are integrable by bounded geometry and the moment bound. With a fixed minimizer, summing expectations gives $2\mathbb E\sum a_k\Delta_k\le 2+2\sum a_k^2<\infty$ by monotone convergence and $a_k^2\le k^{-3/2}/\sqrt{L_1}$.

**Entry.** Fix $\epsilon>0$. For each sufficiently late dyadic $N$, take $b=\epsilon B_N$ and $C=\{z\in D:f(z)\le f_*+b\}$. Let $\tau$ be first entry in $[N,2N)$, infinity if absent. A miss costs $\sum_{N\le k<2N}a_k\Delta_k\ge\epsilon/2$ since $B_k\le B_N$. Almost surely the weighted tail vanishes, so eventually every block has an entry.

**Exit.** Unlike the minimizer maxima of Zhou et al. (Lemma 3.2 and (5.5), (5.8) [91]; late starts (5.15) [94]), use eager projection and distance to $C$. This set is closed convex and contains a minimizer. For $V_k=\|x_k-\Pi_C x_k\|^2$, test the next distance at $z=\Pi_C x_k$, measurable by continuity. Since $f(z)\le f(x_k)$ even inside, $\mathbb E_k V_{k+1}\le V_k+2a_k^2$.

Let $\sigma$ be first $k\in[\tau,4N]$ with $V_k\ge b^2$, infinity if none. Without conditioning on entry, telescope from $V_\tau=0$ when finite:
$$
b^2\Pr(\sigma<\infty)\le\mathbb E\sum_{k=N}^{4N-1}1_{\{\tau\le k<\sigma\}}(V_{k+1}-V_k)\le 2\sum_{k=N}^{4N-1}a_k^2.
$$
The mask is known at $k$ and includes the crossing update. The probabilities sum to a finite number by bounded overlap, $B_k\le B_N$ on these blocks and $\sum a_k^2/B_k^2=\sum1/(kL_k)<\infty$. By Borel–Cantelli and entry, eventually throughout $[2N,4N)$ Lipschitzness gives $\Delta_k\le b+\sqrt{V_k}\le 2b$. These intervals cover the tail and $B_k\ge B_N/\sqrt2$ there by monotonicity of $L$. Intersect over $\epsilon=1/j$, $j\ge1$, for little-o.

## Necessity

Fix the schedule. Put $A_n=\sum_{k<n}a_k$ and $E=\sum_k(a_k/B_k)^2$. The next two witnesses need no mass assumption. All design choices precede sampling.

**Infinite energy.** Adapt the projected shocks of Ou, Paudice and Wang, Appendix E.[1] Use $f(t,u)=t$, second response coordinate zero. At zero steps return first coordinate 1. Otherwise draw an integer mark $m\ge1$ with probability $2^{-m}$. Given it, put $d=1+mB_k/a_k$ and return $1\pm d$ with probability $1/(2d^2)$ each, 1 otherwise. Use independent randomness across times with past draws as history. Even given the mark the mean is the gradient coordinate 1 and raw second moment 2 (1 at zero steps), since the symmetric perturbation contributes $2d^2/(2d^2)=1$ on active steps.

For each fixed $m$, the joint probability of that mark and minus sign is at least $2^{-m}\min(1,(a_k/B_k)^2)/(2(1+m)^2)$. Truncation preserves divergence, so by independent Borel–Cantelli these events recur almost surely for every integer $m$ simultaneously. On a minus draw with mark $m$, the first coordinate increases by $mB_k$ before clipping. Thus $\Delta_{k+1}/B_{k+1}\ge\min(1/B_k,m)$ at late hits, giving infinite limsup.

**Slow movement.** Suppose $H=\max(1,\sup_k a_k)<\infty$ and $\liminf B_n A_n=0$. For finite total steps $S$, take $f(t,u)=t/(2+2S)$ with its exact gradient: the first coordinate stays above $1/2$, so the ratio diverges.

Otherwise set $r_j=2^{-j}$ for $j\ge1$. Choose strictly increasing $n_j$ with $s_j=A_{n_j}$ and $(4s_j+2H)B_{n_j}\le r_j^2/j$, possible by the liminf and $B_n\to0$. Combine translated positive halves of the Huber slopes of Condat and Richtárik ((34), initial coordinate after (45) for one list).[44] Put
$$
\lambda_j=\frac{r_j}{H+2s_j},\qquad h(t)=\sup_j\min\{\lambda_j,(t-r_j)_+/H\},\qquad f(t,u)=\int_0^t h(v)\,dv.
$$
Then $h$ is nondecreasing, $1/H$-Lipschitz, zero on negative inputs and bounded by 1. This gives a global convex 1-Lipschitz loss with minimum zero and legal exact gradient $(h(t),0)$.

For each $j$, $h\le\lambda_j$ on $[0,2r_j]$: earlier ramps vanish there and later caps are smaller. Every map $t\mapsto t-a_k h(t)$ preserves order and fixes zero, so clipping is inactive on $[0,1]$. Starting at $1\ge2r_j$, induction bounds the first coordinate below by $2r_j-\lambda_j A_k$ through $k=n_j$: apply the map at this comparison point, which stays in $[r_j+H\lambda_j,2r_j]$. Integrating the $j$th ramp alone gives
$$
\Delta_{n_j}\ge \lambda_j(r_j-s_j\lambda_j)-H\lambda_j^2/2=r_j\lambda_j/2\ge j B_{n_j}.
$$

**Why one witness applies.** If $E<\infty$, then $H<\infty$ since $a_k\le\sqrt E B_k$. Here is the needed discrete Hardy estimate (compare Theorem 1(i), $p=q=s=2$ [20]):
$$
\sum_n\frac{(B_n A_n)^2}{n L_n}=\sum_n\frac{A_n^2}{n^{3/2}\sqrt{L_n}}\le 16 E.
$$
Indeed Cauchy–Schwarz gives $A_n^2\le 4n^{1/4}\sum_{k<n}k^{3/4}a_k^2$ since $\sum_{k<n}k^{-3/4}\le4n^{1/4}$. Interchange nonnegative sums, use $L_n\ge L_k$ and $\sum_{n>k}n^{-5/4}\le4k^{-1/4}$ by integral comparison. At divergent mass the estimate forces $\liminf B_n A_n=0$, completing necessity.

## Corollary: no common schedule

For each schedule we can even choose a **finite-mass** profile and one instance before draws giving that infinite limsup almost surely.

**Pilot.** Take $L_n^0=\log n\,(\log\log n)^2$ from 16 on, constant earlier. It is positive nondecreasing, of finite mass by the integral test, and $L_n^0/n$ eventually decreases to zero (its log derivative with respect to $\log n$ tends to $-1$). If energy at $B_n^0=(L_n^0/n)^{1/4}$ diverges, use Infinite energy there.

Otherwise $H<\infty$ and the same Hardy estimate gives
$$
\sum_{n\ge16}\frac{[(\log n/n)^{1/4} A_n]^2}{n\log n\log\log n}<\infty.
$$
The weights alone have divergent sum, so the bracket has liminf zero. Choose strictly increasing $N_j\ge16$, $j\ge1$, with $D_j=(j^2\log N_j/N_j)^{1/4}\le1/j$ and $D_j A_{N_j}\le1/j$: for fixed $j$, the latter product is $\sqrt j$ times the bracket.

**Change the target.** Set
$$
1/L_n=\sup_{j\ge1}\frac{\min(1,N_j/n)}{j^2\log N_j}.
$$
This reciprocal is positive, bounded and nonincreasing; $n/L_n$ is nondecreasing and at $N_j$ at least $D_j^{-4}\to\infty$. Bounding the supremum by a sum and splitting each term at $N_j$ gives mass at most $\sum_j(2+\log N_j)/(j^2\log N_j)<\infty$. Now $B_{N_j}\le D_j$, so $\liminf B_n A_n=0$. Apply Slow movement to this one new profile without any assumption on its energy.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[44] https://arxiv.org/pdf/2611.32428v1
[91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf
[94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf
