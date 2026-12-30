# A shell of successful shortenings

[Manuscript and three-center upper bound](../paper/uai/README.md#how-often-does-a-successful-audit-shorten-an-interval) · [trial](../experiments/square-proposition-one-retention-audit.md#review-uai) · written 2.

Use the zero-score, initially unlabeled design with two size-$h$ groups $A,B$ intersecting in $n=h/2$ members of a population of $2h$. Audit a uniform labeled $h$-subset. Take even $h\ge10^{44}$ and the smallest maximizer $t$ of the separate expected count width. The manuscript's coloring and complement argument gives $\eta=10^{-6}<q=t/h\le1/2$. Fix $\lfloor t/2\rfloor$ positives in the intersection, $x_0=\lceil t/2\rceil$ in each exclusive cell, none outside. Let $M_h$ count audits retaining both truths separately and strictly shortening at least one interval by joint projection.

**Claim.** Along even sizes,
$$
 \liminf\frac{\log M_h}{\sqrt h\log h}\ge\frac34\sqrt{\frac{\eta}{1-\eta}}>\frac3{4000}.
$$
This is asymptotic, not an effective assertion at the initial cutoff. We use [Scholz, *Confidence Bounds*, 17 November 2019](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), §6, pp. 51–55, for scalar inversion only. Both inclusive tails must be **strictly** above $1/80$ at the group's own observed size. We never condition the test distribution on an exchange pattern. The compatibility and counting steps are not in that reference.

## Construct the conflict before counting

Set $i=\lfloor(3/4)\sqrt{hq/(1-q)}\rfloor$. Start with $A\triangle B$. Omit $i$ positive members of $A$ only and insert $i$ outsiders. For all sufficiently large even sizes $0<i<x_0\le n$. Group $B$ sees $x_0$ positives in $n$ draws. Since all its exclusive units were audited, **all** its remaining positives must be shared. Group $A$ sees $x_i=x_0-i$ positives in $r_i=n-i$ draws, with no shared draws. If $L$ is the smallest separately retained total in $B$, the residual minimum there is $\ell=L-x_0$. It suffices that both truths pass and that $A$ separately accepts $x_i+\ell-1=L-i-1$. The true completion then prevents fallback; projection forces at least $\ell$ residual positives in $A$ and cannot raise the upper limit.

Write $p_{T,r}(x)=\binom{T}{x}\binom{h-T}{r-x}/\binom hr$, $u=T/h$, $v=r/h$, $s^2=hu(1-u)v(1-v)$ and $z=(x-ru)/s$. For $u,v$ in fixed compact subintervals of $(0,1)$ and bounded $z$,
$$
 s p_{T,r}(x)=(2\pi)^{-1/2}e^{-z^2/2}(1+o(1))
$$
uniformly. Indeed, use Stirling's formula on the three binomials, all cell counts of order $h$. With $b=x-ru$ the entropy exponent is $T H(v+b/T)+(h-T)H(v-b/(h-T))-h H(v)$, $H(w)=-w\log w-(1-w)\log(1-w)$. Linear terms cancel, $H''(v)=-1/[v(1-v)]$ gives $-b^2/(2s^2)$ and the remainder is $O(|b|^3/h^2)$. The ratio of prefactors is $(1+O(h^{-1/2}))/(s\sqrt{2\pi})$.

At the truth in $B$, half-sample complementation makes both inclusive tails at $x_0$ at least half, even for odd $t$. For $A$, $x_i-r_i q=x_0-t/2-i(1-q)$ gives $z=-3/2+o(1)$ uniformly. Eventually the two tails contain respectively $[-2,-8/5]$ and $[8/5,2]$ on the standardized scale. Riemann sums at mesh $1/s$ give a lower bound $(2/5)e^{-2}/\sqrt{2\pi}+o(1)>1/80$ for each. Therefore $L\le t$, and the separate variance bound $|x_0-L/2|<\sqrt{20h}$ yields $L=t+O(\sqrt h)$. In particular $\ell-1$ is in support for $A$ eventually; all the cells below are interior uniformly.

## Pay for a whole integer at the endpoint

For $0\le j\le i$ take $T_j=L-j$, $r_j=n-j$, $x_j=x_0-j$. Define
$$
 F_j=\Pr_{T_j}(X_{r_j}\ge x_j),\qquad C_j=\frac{x_j}{T_j}p_{T_j,r_j}(x_j).
$$
Recoloring one specified positive as negative decreases the upper tail by exactly $C_j$ (the sample must contain that unit and be at the threshold). To pass to the next triple, also delete a uniform sample member and lower the threshold by one. Writing $(T,r,x)=(T_j,r_j,x_j)$, the gain after recoloring is $p_{T-1,r}(x-1)(r-x+1)/r=C_j(h-T+1)/r$. The smaller sample is uniform. Thus
$$
 F_i-C_i=F_0+\sum_{j<i} C_j\frac{n-L+2j+1}{n-j}-C_i .
$$
As a check, deleting first gains $p_{T,r}(x-1)(r-x+1)/r$, then recoloring loses $p_{T,r-1}(x-1)(x-1)/T$. Dividing by $C_j$ gives the same net coefficient: $[T(h-T-r+x)-(h-r+1)(x-1)]/[(T-x+1)r]=(h-T-r+1)/r$. At $i$ only recolor. No continuous approximation to a discrete critical value is used.

If the sum failed to exceed $C_i$ along an unbounded subsequence, pass to $q\to p\in[\eta,1/2]$. Uniformly for $j\le i$,
$$
 x_j-r_jT_j/h=x_0-L/2+j(L/h-1/2)-j^2/h=O(\sqrt h).
$$
So $C_j\asymp h^{-1/2}$ by the local estimate. For $p<1/2$ the coefficients are at least $(n-L)/n\to1-2p>0$ and the sum divided by $C_i$ diverges. For $p=1/2$ the last two deviation terms are uniformly $o(\sqrt h)$ and $s\sim\sqrt h/4$ uniformly. Hence $C_j/C_i=1+o(1)$ even without convergence of the standardized center. Since $L\le n$, the ratio of the sum to $C_i$ is at least $(1-o(1))\sum_{j<i}(2j+1)/n=(1-o(1))i^2/n\to9/8$. Both cases contradict failure.

Thus $F_i-C_i>F_0>1/80$, the needed upper tail for $A$. Its lower tail at $L-i-1$ is at least that at $t$ by monotone coupling. This proves strict shortening. An empty group sample is not required here; the upper bound already includes empty sizes and the two older complement witnesses are not counted again.

## Labeled multiplicity

The missing and inserted sets are recoverable from the draw. Swapping the groups gives a disjoint family since $i>0$. Therefore
$$
 M_h\ge2\binom{x_0}i\binom ni\ge2(x_0 n/i^2)^i\ge 2(4\eta h/9)^i,
$$
using $\binom ai\ge(a/i)^i$ termwise and $q\le1/2$. Taking logarithms proves the claim. The existing upper count $3\sum_{j\le m}\binom hj^2$ with $m=\lfloor16\cdot10^6\sqrt{20h}\rfloor$ gives the matching order of **log count**, not the coefficient. Since $19\binom{2h}h/20\le|S|\le\binom{2h}h$, the conditional chance remains exponentially small. No assertion about practical width saved, all shares or optimality follows.
