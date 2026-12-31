# A quarter-phase comparison by counting accepted totals

[Manuscript](../paper/uai/README.md#the-subexponential-count-at-half-share) · [decision](../experiments/square-printed-retention-coverage.md#review-uai) · written level 2.

This is a scalar comparison, in counts, for the half-share design. In a uniform labeled audit of $h$ out of $2h$, fix one group of size $h$ and its number $t$ of positives before drawing. Let $W(t)$ be the unconditional expected difference of the largest and smallest totals retained by the two strict tests below. Put $c=1/80$, $z=\Phi^{-1}(1-c)$, $R=\sqrt h$, $n=h/2$, $\rho=zR/2$. Take the even $h\ge 10^{44}$ nearest to $4(j+1/4)^2/z^2$, ties down, as the integer $j\to\infty$.

**Claim.** For any integer $t\in[0,h]$ varying with $j$ such that $\beta=(n-t)/R\to+\infty$ and $\beta=O(\sqrt R)$,
\[
 W(n)-W(t)=2\gamma+G+o(1),\qquad \gamma=z\beta^2/R,
\]
where, with independent $Y_0\sim N(0,1/8)$ and $V_0\sim N(0,1/4)$ (variances),
\[
 S=(z+2V_0)Y_0,\quad G=\Pr\{\operatorname{dist}(S,\mathbb Z)<1/4\}-1/2
 \ \ge\ \tfrac12\,\mathbb E e^{-\pi^2(V_0+z/2)^2}>0.
\]
Here $\gamma$ need not converge. We will compare both laws using the same argument, setting $\beta=\gamma=0$ and recentering the observation for the central law.

**1. Sum before approximating.** Write $X_T\sim\mathrm{Hyp}(h,T,r)$, and $I_{rx}(T)$ for the indicator that both $\Pr(X_T\le x)>c$ and $\Pr(X_T\ge x)>c$. These are the scalar tests of [Scholz (17 November 2019)](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), §6, pp. 51–55, with one-sided size $c$; equality rejects. The same sample under one recoloring gives $X_T\le X_{T+1}\le X_T+1$. The first test thus accepts an initial interval and the second a final interval. At the largest $U<h$ passing the first, $\Pr(X_U\le x-1)\le\Pr(X_{U+1}\le x)\le c$, so the second passes too. If $U=h$ then $x=r$. For $r=0,h$ the retained sets are respectively $[0,h]\cap\mathbb Z$ and $\{x\}$. Thus the size of the accepted set is always width plus one. Each inside sample extends in $\binom h{h-r}$ ways, so exactly
\[
 W(t)+1=\sum_{r=0}^h\sum_{x=0}^r
 \frac{\binom h{h-r}\binom tx\binom{h-t}{r-x}}{\binom{2h}h}
 \sum_{T=0}^h I_{rx}(T). \tag{1}
\]
Impossible binomials vanish. There is no selection on the second group or on success.

**2. Control a growing window.** Let $q=t/h$, $v=r/h$, $Y=(r-n)/R$, $V=2(x-rq)/R$, $B=\log R$. We use three consequences of the same local estimate. The part outside $|Y|,|V|\le B$ has probability smaller than every power of $R^{-1}$, so even charging $h+1$ per record is harmless. Inside, the record mass in (1) equals
\[
 (2/R^2) f(Y,V)\,[1+O(B^4/R)], \tag{2}
\]
where $f$ is the joint density of $(Y_0,V_0)$. Finally for $u=T/h$ in a compact interior interval, $s^2=h u(1-u)v(1-v)$, the two test probabilities equal
\[
 \Phi\big((1/2-\sigma(vT-x))/s\big)+O(B^4/R^2),\qquad \sigma=+1,-1, \tag{3}
\]
respectively. In particular the half-unit has the **same** sign in both.

Here are details justifying these errors. For population $N=h$ or $2h$, positive fraction $p$ in a compact interior interval and draw fraction $d=1/2+O(B/R)$, set $b=y-Npd$, $s_N^2=Np(1-p)d(1-d)$, $w=b/s_N$. The log entropy factor of the mass at $y$ is
\[
 Np H(d+b/(Np))+N(1-p) H(d-b/(N(1-p)))-NH(d),
\]
with binary entropy $H$. Since $H''\le-4$, this is at most $-2d(1-d)w^2$. Bounding numerator binomials by their entropy exponentials and using Stirling below in the denominator costs only a polynomial, proving the required tail bounds, first for $r$ and then for $x$ given central $r$. For $|w|\le C B$ with any fixed $C$, all four cells have order $N$. The quadratic term is $-w^2/2$; the cubic and remainder together are $O(B^4/R^2)$ because $H'''(d)=O(B/R)$ and $H^{(4)}$ is locally bounded. The log prefactor relative to $1/(s_N\sqrt{2\pi})$ is $O(B^2/R^2)$: the linear term in $\log(d(1-d))$ has derivative $O(B/R)$ and the factorial remainders are $O(R^{-2})$. Consequently the mass is $\phi(w)/s_N$ with relative error $O(B^4/R^2)$. Summing these errors costs the same order, and replacing centered cells by their Gaussian integrals costs $O(s_N^{-2})$ in total by midpoint error (the local suprema of $|\phi''|$ over intervals of radius one are integrable). This gives (3), using the complement at $x-1$ for the second test. For (2), $s_{2h}^2=h/8$ for $r$ and $s_h^2=(h/16)(1-4\beta^2/R^2)(1-4Y^2/R^2)$ for $x\mid r$. Replacing the latter variance by $h/16$ changes the log Gaussian mass by $O((1+B^2)(\beta^2+B^2)/R^2)$. The record mesh is $1/R$ by $2/R$, with a row-dependent second origin. This proves (2) uniformly for any fixed bound on $\beta/\sqrt R$.

**3. Center the finite candidate sum.** Write
\[
 \delta=\rho-j-1/4=O(1/R),\quad m=j+1,\quad J=2x-(r-n)=t+RV-2Y\beta\in\mathbb Z.
\]
The rounding error follows by differencing square roots since $h$ changes by at most one. Subtract $2m+1$ from the inner sum in (1) *before* using (2). On the window, compare $T=J+\sigma k$, $k\ge 0$, with the reference indicator $1_{k\le m}$; count $k=0$ only once. Define
\[
 D_\sigma(Y,V)=1/4-\gamma+Y[2\sigma(\beta-V)-z].
\]
We claim the actual indicator equals $1_{k<m+D_\sigma}$ unless $|k-m-D_\sigma|\le\eta$, with $\eta=C_1 B^4/\sqrt R\to0$ for a sufficiently large fixed $C_1$.

Indeed for $0\le k\le (z+2)R$, the trials are interior. Since $(T-n)/R=-\beta+O(B)$, expanding the square root in $s$ gives $s=s_0+O(B^2/\sqrt R)$, $s_0=R/4-\beta^2/(2R)$: the squared-displacement error is $O((\beta B+B^2)/R)$ and the quartic error $O((\beta+B)^4/R^3)$. The doubled margin for the test with sign $\sigma$ is exactly
\[
 1+2zs-2\sigma(vT-x)
 =2v(m+D_\sigma-k)+\delta-\frac{2Y}{R}(1-\gamma-\delta-2\sigma YV-zY)+2z(s-s_0). \tag{4}
\]
The opposite margin is positive of order at least $R$ since $2\sigma(vT-x)=2vk+O(B(\beta+B))$. The error of (3) costs $O(B^4/R)$ in count units because the normal density is bounded below near $-z$, and $2v\to1$ uniformly. This proves the claim, including acceptance at $J$. Failure at the largest tested $k$ persists further out by monotonicity. The reference and proxy also vanish there. No decision is inferred in the strip.

**4. Integrate the signed layers, including possible ties.** The sum of absolute differences from the reference on each side is $O(1+|D_\sigma|)=O(\sqrt R B^2)$, not $O(h)$. Replace each record mass by the Gaussian mass of its centered rectangular mesh cell. The cells tile row by row, regardless of the row shift. The log density varies by $O(B/R)$ per cell, so by (2) the whole error on the subtracted sum is $O(B^6/\sqrt R)=o(1)$. Across a cell $D_\sigma$ varies by $O((1+\beta+B)/R)$, absorbed by enlarging $\eta$ by a fixed factor. Thus the only remaining possible disagreement costs **one** per side on cells within the enlarged integer strip.

To bound its Gaussian probability, condition on $V_0=w$. The slope $a=2\sigma(\beta-w)-z$ has a uniformly bounded density before conditioning. For $a\ne0$ the conditional density $g$ of $D_\sigma$ satisfies $\int|g'|=O(1/|a|)$. On each unit interval the supremum of $g$ is at most its integral plus the integral of $|g'|$ there. Summing over cells centered at integers gives strip probability at most $2\eta(1+O(1/|a|))$. Paying separately for $|a|<\sqrt\eta$ yields $O(\sqrt\eta)$ unconditionally, also at the center. This argument needs no independence of the two strips.

The Gaussian integral can be extended outside the retained cells: their union covers the box reduced by $2/R$ on each side, and the signed layers grow at most as $O(1+|Y_0|(1+\beta+|V_0|))$, negligible in that tail. Reindexing $\ell=k-m$ for $k\ge1$, the missing lower layers vanish on the box because $|D_\sigma|=o(m)$; all relevant candidates lie in $[0,h]$. We have proved from (1), writing $D_\sigma$ now at $(Y_0,V_0)$,
\[
 W(t)-2m=\sum_{\sigma=\pm1}\mathbb E F(D_\sigma)+o(1),\qquad
 F(d)=\sum_{\ell\in\mathbb Z}(1_{\ell<d}-1_{\ell\le0}). \tag{5}
\]
The subtraction of one for width cancels the center candidate. Equation (5) is an indicator comparison, not an assumed rounding law for random limits.

**5. Evaluate the two sums.** Reindexing gives $F(d+1)=F(d)+1$ and $F=0$ on $(0,1)$. Hence $H_1(d)=F(d)-d+1/2$ is bounded, periodic and of mean zero. For $\beta\to\infty$, condition again on $V_0=w$. Subtracting a constant density on each unit interval shows $|\int H_1 g|\le\|H_1\|_\infty\int|g'|$. This vanishes for each fixed $w$ as $|a|\to\infty$, uniformly in the mean shift $1/4-\gamma$. Bounded convergence and $\mathbb E D_\sigma=1/4-\gamma$ give
\[
 W(t)=2m-1/2-2\gamma+o(1).
\]
For $t=n$, each argument has the law of $1/4+S$ by symmetry. Pairing layers at $S$ and $-S$ gives
\[
 F(1/4+s)+F(1/4-s)=-1_{\operatorname{dist}(s,\mathbb Z)>1/4}
\]
off the arc boundaries: reduce $s$ to $[-1/2,1/2]$ by the shift rule, then either both arguments are positive or one is negative. The boundaries have zero mass by conditioning. Thus $W(n)=2m-\Pr(\operatorname{dist}(S,\mathbb Z)>1/4)+o(1)$, giving the claimed difference.

**6. Strict sign by reflection.** Condition on $V_0$. Then $S$ is centered Gaussian of variance $\tau^2=(z+2V_0)^2/8$. For $b(s)=\operatorname{sgn}\cos(2\pi s)$ with value zero at ties, we show $\mathbb E b(S)\ge\exp(-2\pi^2\tau^2)$ under this conditional law. Approximate it by the endpoint of a symmetric walk from zero with steps $\pm1/(4M)$ and $\lfloor16M^2\tau^2\rfloor$ steps. On paths reaching $\pm1/4$, reflect the remaining steps after the first hit. Both $b$ and the cosine cancel in pairs, including a last-step hit. On every path with no hit, $b=1$ dominates the cosine. Let $M\to\infty$ by the ordinary central limit theorem; the discontinuities have Gaussian probability zero for $\tau>0$, and $\tau=0$ is immediate. The mean cosine is the Gaussian characteristic function at $2\pi$. Averaging and using $G=\mathbb E b(S)/2$ proves strict positivity.

Only the divergent-drift comparison is at issue. Combined with the [separate coarse localization](half-share-lattice.md) $0\le(n-t_*)/R=O(\sqrt R)$ for the least maximizer $t_*$, an unbounded such ratio would have a subsequence contradicting maximality. This does not locate $t_*$ exactly or measure a gain from joint projection.

**Independent sign and factor check.** The periodic indicator of the central half of a unit interval has mean $1/2$ and cosine coefficients $2\sin(\pi l/2)/(\pi l)$ for $l\ge1$, by direct integration. Use its Fejér means: the normalized squared geometric sum $|\sum_{k=0}^{m-1}e^{2\pi i kx}|^2/m$ is nonnegative, integrates to one per period and is uniformly $O(1/m)$ away from the integers. Convolution thus stays bounded and converges off the null boundaries. Conditional Gaussian integration first in $Y_0$, then completing the square in $V_0$, gives
$$
 a_l=\mathbb E\cos(2\pi l S)=\mathbb E e^{-\pi^2 l^2(V_0+z/2)^2}
 =\frac{\exp[-\pi^2 l^2 z^2/(4+2\pi^2 l^2)]}{\sqrt{1+\pi^2 l^2/2}}.
$$
These coefficients are positive decreasing and $O(1/l)$, so the averaged series converges absolutely after multiplication by the indicator coefficients. Consequently $G=(2/\pi)(a_1-a_3/3+a_5/5-\cdots)\ge (2/\pi)(a_1-a_3/3)>0$. This is the correction for the **whole** width, not twice that amount. Neither calculation infers a continuous second count constant from a single phase.
