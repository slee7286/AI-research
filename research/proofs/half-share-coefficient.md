# Counting successful shortenings: the exact logarithmic coefficient

[Half-share design](../paper/uai/README.md#the-subexponential-count-at-half-share) · [audit](../experiments/square-compact-retention-audit.md#review-uai) · written 2.

Let $h\ge10^{44}$ be even, $n=h/2$, $R=\sqrt h$. Two size-$h$ groups $A,B$ share $n$ members among $2h$. Audit a uniform labeled $h$-subset, with all scores zero and all labels initially missing. Let $t$ be the *smallest* maximizer of expected separate count width for one group, before the draw. Set $q=t/h$, $k=\lfloor t/2\rfloor$, $x_*=t-k$. Fix any truth with $k$ shared positives, $x_*$ in each exclusive cell and none outside. Alternative completions are not required to preserve these counts.

At its own sample size $r$ with $x$ positives a group retains total $T$ if both inclusive tails at $x$ of $X\sim\mathrm{Hyp}(h,T,r)$ exceed $c=1/80$ strictly. Intersect the two tests with the binary completions agreeing with the audit and take coordinate hulls, reverting to separate intervals on emptiness. Count in $M_h$ the draws retaining both true totals separately for which at least one width strictly decreases. Then
$$
 \lim_{h\to\infty,\ 2\mid h}\frac{\log M_h}{R\log h}=z,\qquad z=\Phi^{-1}(79/80),
$$
where $\Phi$ is the standard normal cdf. We prove the limit without assuming that the maximizing total is exactly central or that the discrete critical values round in a particular direction.

## Location of the maximizing truth

Each particular group sample extends in $\binom h{h-r}$ ways. Use [Scholz, Confidence Bounds, 17 November 2019](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), §6, pp. 51–55, for scalar inversion only, conditioning on this size, not the other group, exchange pattern or success. Recoloring one unit increases the observation by zero or one under a common sample. Thus the tests cut out an integer interval. At the largest $U<h$ passing the lower tail, $P_U(X\le x-1)\le P_{U+1}(X\le x)\le c$, so the upper tail also passes; for $U=h$ this is immediate. Empty samples and censuses give $[0,h]$ and $\{x\}$ respectively.

For **any** records with $r/h\to1/2$, $x/r\to p\in(0,1)$, the two accepted total endpoints are
$$
 hx/r\ \pm\ zR\sqrt{p(1-p)}+o(R). \tag{1}
$$
Indeed, put $u=T/h,v=r/h$, $s^2=hu(1-u)v(1-v)$. The [local Stirling estimate](shortening-shell.md#construct-the-conflict-before-counting) gives $sP_T(X=y)=\phi((y-ru)/s)+o(1)$ uniformly for bounded standardized arguments and interior parameters in compact sets. Summing on bounded intervals gives the normal integral; variance $s^2h/(h-1)$ controls the omitted tails. At a rounded candidate $hx/r+wR$ the standardized observation tends to $-w/\sqrt{p(1-p)}$. Bracket both offsets by arbitrarily small fixed perturbations. Strict tests eventually pass inside and fail on the corresponding side outside, proving (1) without testing equality via a normal approximation.

For any truth sequence $t'/h\to p$ in the interior, $r$ has mean $n$ and variance at most $h/4$; given $r$, $x$ has mean $rt'/h$ and variance at most $r/4$. Thus the scaled width converges in probability to $2z\sqrt{p(1-p)}$ by (1) (otherwise select offending records with both ratios converging). At every accepted $T$ and $r>0$, Chebyshev on the tail toward $x$ gives
$$
 |x-rT/h|<\sqrt{20r}. \tag{2}
$$
For $r\ge h/4$ the width is therefore at most $8\sqrt{20h}$ even on misses. Smaller sizes contribute at most $h\Pr(r<h/4)\le4$ in expectation. Thus the limit holds for unconditional mean width divided by $R$ too. By label reflection $q\le1/2$. If $q\to0$ along a subsequence, use variance at most $\mu=rT/h$ instead: $|x-\mu|\le\sqrt{80\mu}\le\mu/2+40$, so $\mu\le2t+80$. Width at large sizes is then at most $8\sqrt{80(2t+80)}=o(R)$, contradicting comparison with truth $n$. At any other subsequential limit $p$, maximality forces $2z\sqrt{p(1-p)}\ge z$. Hence $q\to1/2$, with no rate assumed.

## Which draws can contribute?

Order the groups as $G,H$ with $G$ shortened. Write $a,d,s_0$ for the unaudited counts in $G$ only, $H$ only and both. Set $e=a+d$, $r=r_G=h-a-s_0$. Two individually feasible residuals $y_G,y_H$ can coexist iff $-d\le y_G-y_H\le a$: their common fill must be between $\max(0,y_G-a,y_H-d)$ and $\min(s_0,y_G,y_H)$. With separate residual intervals $[l_J,u_J]$, the first projection thus intersects its interval with $[l_H-d,u_H+a]$. Success supplies a completion, so a cut requires $l_G-l_H<-d$ or $u_G-u_H>a$.

Put $E_J=x_J-qr_J$, $D=\sqrt{20h}$. At the truth $|E_J|<D$, including zero size. Both strip slacks at $y_J=t-x_J$ exceed $qe-2D$ since $q\le1/2$. A lost total $T$ cannot pair even with the opposite true residual; thus $|T-t|>qe-2D$. By (2), $r|T-t|<2Dh$ (also true at zero). It follows that $qre<4Dh$. Since $r+e\ge n$, either $r=O(R)$ or $e=O(R)$ uniformly. These are exchange distances from the complement of $G$ and from $A\triangle B$.

* Near either complement $e\ge n-r$, so $|T-t|$ is at least a positive constant times $h$ eventually. For positive $r$, (2) bounds $|T-t|/h$ by $2\sqrt{20/r}$. Thus $r=O(1)$; these centers give only polynomially many draws.
* Near the symmetric difference, at most $e$ shared units were sampled. Both sizes are $n+O(R)$ and both observed fractions tend to half. By (1) the endpoints are $t+2E_J\pm zR/2+o(R)$. Retention gives $|E_J|\le zR/4+o(R)$. Subtracting observations, both same-side residual differences are $E_G-E_H+q(a-d)+o(R)$. Thus a cut requires $E_G-E_H>(1-q)a+qd+o(R)$ or $E_H-E_G>qa+(1-q)d+o(R)$. Either forces $e\le zR+o(R)$. A fixed positive excess along infinitely many sizes would contradict (1) on a sequence with fixed orientation and cut side.

Consequently for every $\epsilon>0$, eventually $M_h\le3(J+1)\binom hJ^2$, $J=\lceil(z+\epsilon)R\rceil$: choose removals and insertions, not colors. For $b\sim\rho R$, $N/h\to\nu>0$, $\rho>0$, the bounds $(N/b)^b\le\binom Nb\le(\exp(1)N/b)^b$ give $\log\binom Nb\sim(\rho/2)R\log h$. This proves the upper coefficient.

## A split exchange and a whole integer

Fix $1<\lambda<z$ and let $m=\lfloor\lambda R/2\rfloor$, $i=2m$. Omit $i$ positives of $A$ only from $A\triangle B$. Insert $m$ shared positives and $m$ outsiders. All pools are linear in $h$. Then $(r_B,x_B)=(n+m,x_*+m)$ and $(r_A,x_A)=(n-m,x_*-m)$. The deviations $x_*-t/2\pm(1-q)m$ in units $s\sim R/4$ tend to $\pm\lambda$, so both truths pass strictly eventually, for either parity of $t$. Inserting only outsiders would give $-2\lambda$ in the changed group and fails for $\lambda>z/2$.

Let $L$ be the least accepted total in $B$. We have $L\le t\le n$ and $L=t+O(R)$ by (2). All remaining positives of $B$ must be shared, at least $\ell=L-x_B\sim h/4$. It suffices that $A$ accept $T'=x_A+\ell-1=L-i-1$. This residual is individually feasible ($\ell\le k-m$), but cannot extend even if every unobserved exclusive of $A$ is negative. The true residuals $k-m+i,k-m$ do extend, so a lower endpoint must be lost and fallback is impossible.

For $0\le j\le i$ put $(T_j,r_j,x_j)=(L-j,r_B-j,x_B-j)$, $F_j=P_{T_j}(X_{r_j}\ge x_j)$ and $C_j=(x_j/T_j)P_{T_j}(X_{r_j}=x_j)$. Recolor one positive negative at threshold, losing $C_j$. Removing a uniform sample member and reducing the threshold by one then gains $P_{T_j-1}(X_{r_j}=x_j-1)(r_j-x_j+1)/r_j=C_j(h-T_j+1)/r_j$ by the binomial formula. At $i$ recolor only. Thus the required upper tail equals
$$
 F_i-C_i=F_0+\sum_{j<i} C_j\frac{n-L-m+2j+1}{n+m-j}-C_i. \tag{3}
$$
In reverse order deletion then recoloring gives, after division by $C_j$ and suppressing subscripts, $[T(h-T-r+x)-(h-r+1)(x-1)]/[(T-x+1)r]=(h-T-r+1)/r$, the same increment.

Uniformly in $j$, $x_j-r_jT_j/h=x_B-r_BL/h+j(r_B+L-h)/h-j^2/h$. The first term is $O(R)$, the change $o(R)$. All four cells are asymptotic to $h/4$. The local estimate, with normal density bounded away from zero on the resulting compact interval, gives $C_j/C_i=1+o(1)$ uniformly. Early increments can be negative. Drop only $n-L\ge0$ in the numerator before replacing factors: $\sum_{j<i}|-m+2j+1|/n=O(1)$, so the sum in (3) divided by $C_i$ is at least
$$
 (i^2-im)/n+o(1)=i^2/h+o(1)\longrightarrow\lambda^2>1.
$$
Hence $F_i-C_i>F_0>c$. The other tail in $A$ passes by monotonicity from $t$.

**Independent check without signed cancellation.** Count sampled negatives, whose threshold $g=n-x_*$ is constant. Then $F_j$ is the probability of intersection at most $g$ for independent uniform sets of sizes $K_j=h-T_j=n+b+j$ and $r_j$, where $b=n-L$. Transposition gives $F_{m-b}=F_0$ if $b<m$. For cores of sizes $K_j,r_j-1$ with intersection mass $w_j$ at $g$, extend the second or the first set by one. Only a hit at threshold matters; subtracting hit probabilities gives
$$
 F_{j+1}-F_j=w_j\left(\frac{K_j-g}{h-r_j+1}-\frac{r_j-1-g}{h-K_j}\right)
 = w_j\frac{(K_j-r_j+1)(h-K_j-r_j+1+g)}{(h-r_j+1)(h-K_j)}.
$$
From the transpose index (or zero if $b\ge m$) these increments are positive, so $F_m\ge F_0$. Write $w$ for the mass at $g$ at the final sizes. The core deviations equal $-(x_j-r_jT_j/h)+K_j/h$, hence $w_j/w\to1$ uniformly by the same local estimate. Summing the last $m$ increments gives at least $(1-o(1))w\,2m^2/h$ since $K_{m+v}-r_{m+v}+1\ge m+2v+1$. This beats the last recoloring cost $w(r_i-g)/(h-K_i)\sim w/2$.

The labeled sets recover all omitted and inserted units. Swapping groups gives disjoint witnesses. Therefore $M_h\ge2\binom{x_*}i\binom{k}m\binom nm$, with coefficient at least $\lambda$. Take the supremum over fixed interior $\lambda$ only **after** the liminf. This proves the result along all even sizes, not an effective onset, a gain for other shares, or a practical recommendation. Since $19\binom{2h}h/20\le |S|\le\binom{2h}h$, the conditional log probability is still $-h\log4+(z+o(1))R\log h$.
