# Why the second coefficient oscillates

[Manuscript](../paper/uai/README.md#the-subexponential-count-at-half-share) · [leading coefficient and design](half-share-coefficient.md) · [review](../experiments/colt-uniform-opening-crosswalk.md#review-uai). Written proof, level 2. Natural logarithms.

Keep the design exactly: even $h\ge10^{44}$, $R=\sqrt h$, $n=h/2$, uniform labeled $h$-subset of $2h$, groups $A,B$ of size $h$ sharing $n$, scores zero, labels initially missing. Before sampling take the least maximizer $t$ of **unconditional** expected separate count width $W$ for one group. Fix any placement of $k=\lfloor t/2\rfloor$ positives in the intersection and $x_*=t-k$ in each exclusive cell, none outside. Retain total $T$ at own size $r$ and observation $x$ just when both inclusive tails of $X\sim\mathrm{Hyp}(h,T,r)$ at $x$ strictly exceed $c=1/80$. Project the matching binary completions passing both tests, without imposing the generating margins, taking coordinate hulls and reverting to separate intervals on emptiness. $M_h$ counts draws retaining both true totals separately with at least one width strictly shortened. Put
$$
z=\Phi^{-1}(1-c),\qquad \rho=zR/2,\qquad D_h=(\log M_h-zR\log h)/R,\qquad C=z[2-\log(2z^2)].
$$
Then $-\infty<\liminf D_h<\limsup D_h=C$. Specifically, round $4(j-j^{-1/5})^2/z^2$ and $4(j+1/4)^2/z^2$ to nearest even sizes (ties down). On the first sequence $D_h\to C$; on the second $\limsup D_h<C$. Rounding perturbs $\rho$ by $O(1/R)$; both sequences eventually increase. No equidistribution or effective onset is needed.

## Scalar boundaries at integer resolution

Each particular group sample has $\binom h{h-r}$ extensions. [Scholz, 17 November 2019](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), §6 pp. 51–55, gives the without-replacement inversion: largest $U$ passing $P_T(X\le x)>c$, smallest $L$ passing $P_T(X\ge x)>c$, one-sided level $c$, two-sided $2c$. Equality rejects. Recoloring one label increases the observation by zero or one on the same subset; thus the accepted totals form an interval: if $U<h$, $P_U(X\le x-1)\le P_{U+1}(X\le x)\le c$, and $U=h$ requires $x=r$. Empty and full samples give $[0,h]$ and $\{x\}$. This is scalar credit only; there is no conditioning on the other size or success.

Set $u=T/h$, $v=r/h$, $s^2=hu(1-u)v(1-v)$. Uniformly for $u,v$ in compact interior intervals and all integer $y$,
$$
 P_T(X\le y)=\Phi((y+1/2-ru)/s)+O(R^{-1}),
$$
with error $O_K(R^{-2})$ if $|r-n|\le KR$. The inclusive upper tail has numerator $ru-y+1/2$ by subtraction at $y-1$.

Indeed in $\binom Ty\binom{h-T}{r-y}/\binom hr$ put $b=y-ru$, $w=b/s$. With binary entropy $H$, the exponential part has logarithm
$$T H(v+b/T)+(h-T)H(v-b/(h-T))-hH(v).$$
It is at most $-c_0w^2$ for some $c_0>0$ by $H''\le-4$. Even allowing polynomial factors, the sum outside $|w|\le\log R$ is negligible to every inverse power (bound each numerator binomial by its entropy exponential via the binomial law, use Stirling below for the denominator). Inside, all cells have order $h$. Taylor expansion gives $-w^2/2+O(|1-2v||w|^3/R+w^4/R^2)$ since $H'''(1/2)=0$. The log of the Stirling prefactor relative to $1/(s\sqrt{2\pi})$ is $O(|1-2v||w|/R+(1+w^2)/R^2)$ by expanding $\log(p(1-p))$ at $v$, including the factorial remainders. These errors are uniformly small. Exponentiate and sum against the Gaussian mesh, whose polynomial moments are bounded. Both first-order terms gain a further $1/R$ in the smaller window. Replacing the mesh by the integral over cells centered at its points costs $O(s^{-2})$ in total by midpoint Taylor error and integrability of the local supremum of $|\phi''|$. This proves the half-unit correction, including the stated uniformity.

For interior $p=x/r,v$, monotonicity now gives
$$L,U=hp\mp zR\sqrt{p(1-p)(1-v)/v}+O(1).$$
At these trials replacing $u$ by $p$ in $s$ costs $O(1)$; shifting by a sufficiently large constant on either side dominates the cdf error since $v$ and $\phi(z)$ are bounded below. The [leading proof](half-share-coefficient.md#location-of-the-maximizing-truth) gives $q=t/h\le1/2$, $q\to1/2$ by reflection, comparison with $n$ and exclusion of sparse truths. For $q'$ near half, $r\sim\mathrm{Hyp}(2h,h,h)$, then $x\mid r\sim\mathrm{Hyp}(h,hq',r)$. Outside $1/4\le v\le3/4$ or with $|p-q'|>1/8$ there, the entropy estimate gives exponentially small probability; width is at most $h$. Inside, the mean absolute deviations of $v,p$ from $1/2,q'$ are $O(1/R)$ by the variance bounds $h/4,r/4$. Hence by Lipschitz continuity on this compact set
$$ W(hq')=2zR\sqrt{q'(1-q')}+O(1).$$
Since $W(t)\ge W(n)$ we have $0\le\beta=(n-t)/R=O(\sqrt R)$, so $\gamma=z\beta^2/R=O(1)$.

For a record write $Y=(r-n)/R$, $V=2(x-rq)/R$, $J=2x-(r-n)$, an integer. On $|Y|,|V|\le K$ both endpoints are within $O_K(R)$ of $t$. There $s=s_0+O_K(R^{-1/2})$, $s_0=R/4-\beta^2/(2R)$: the cross term of $\beta$ with a bounded displacement in units of $R$ costs $O_K((1+\beta)/R)$ and the quartic term costs $O_K((1+\beta)^4/R^3)$. Thus for $\sigma=-1,+1$ compare $2(vT-x)$ with $\sigma A_0$, $A_0=1+2zs_0=1+\rho-\gamma$. The cdf error costs only $O_K(1/R)$ in count units. The lower test passes above the following lower proxy, the upper test below the upper proxy, and each fails on its other side, outside strips of radius $O_K(R^{-1/2})$:
$$ B_\sigma=J+\sigma A_0+2Y(\beta-V-\sigma z/2). \tag{1}$$
Indeed $J=t+RV-2Y\beta$ and $2(vB_\sigma-x)-\sigma A_0=2Y[\sigma(1-\gamma)-2Y(V+\sigma z/2)]/R$. The slope $2v$ stays positive. We never infer acceptance inside a strip.

## Why large maximizing drift cannot remove the quarter-phase gap

Suppose $\{\rho\}\to1/4$. Under the scalar experiment $(Y,V)$ converges to independent centered normals $(Y_0,V_0)$ of variances $1/8,1/4$. More precisely the preceding mass expansion applied first to $r$, then to $x$ conditional on $r$, gives on each fixed box masses $2/R^2$ times the product density plus $o_K(R^{-2})$, uniformly. The meshes have widths $1/R,2/R$, with possibly different row origins. Both second moments are bounded.

Consider the phases of $B_+$ and $-B_-$ modulo one:
$$ P_\pm=\rho-\gamma\ \pm 2Y(\beta-V\mp z/2).$$
Along any subsequence with $\beta\to\infty$ each tends to the uniform law modulo one. For each fixed integer frequency $l\ne0$, replacement by the Gaussian integral on a box costs $o_K(1)+O_{K,l}((1+\beta)/R)$ by the local masses and differentiation of the integrand on each cell. Tails are arbitrarily small for large boxes. Integrating out $Y_0$ leaves, up to a phase,
$$ E\exp[-\pi^2l^2(\beta-V_0\mp z/2)^2]\longrightarrow0.$$
Approximation by trigonometric polynomials gives the assertion. Weak convergence alone would not justify this varying integrand.

For the comparator $t'=n$ instead set $\beta=\gamma=0$ and recenter $V$ accordingly. Both limiting phases have the law of $1/4+2Y_0(-V_0-z/2)$ modulo one, atomless by conditioning on $V_0$. Their mean fractional part is $1/2-\Delta$ with
$$ \pi\Delta=a_1-a_3/3+a_5/5-\cdots>0,\qquad a_l=E\exp[-\pi^2l^2(V_0+z/2)^2].$$
For example, take the imaginary part of $-\log(1-b e^{2\pi i p})$ for $0<b<1$, bounded by $\pi/2$, tending to $\pi(1/2-\{p\})$ off integers. Integrate the series first, then let $b\uparrow1$. The alternating odd terms decrease; the first pair alone bounds the limit below by $a_1-a_3/3>0$.

In both comparisons the probability of either strip hitting an integer tends to zero on each fixed box, since the limiting marginal phases have no atom there. Else $U-L=B_+-B_--\{P_+\}-\{P_-\}$. The centered width $U-L-zR$ is uniformly integrable: the coarse bracket bounds its absolute value on the compact interior event by a constant times $1+|Y|+|V|+\beta^2/R$ (compare first to $q$, then to half); the exceptional contribution is exponentially small. Since $B_+-B_-=2A_0-2zY$ and $EY=0$, the diverging case has mean width $zR+1-2\gamma+o(1)$, whereas $W(n)=zR+1+2\Delta+o(1)$. Contradiction. Thus $\beta$ is bounded on the quarter-phase sequence. This does not assert exact centrality.

## Counting all orientations

Let $a,d$ be missed A-only and B-only counts, $e=a+d$. Residuals (totals less observed counts) must satisfy $-d\le y_A-y_B\le a$. This suffices for individually feasible residuals: the shared fill lies between $\max(0,y_A-a,y_B-d)$ and $\min(s',y_A,y_B)$ for missed shared capacity $s'$. Truth retention supplies a completion. After possibly interchanging group names a strict cut therefore requires
$$ l_B-l_A>d\quad\text{or}\quad u_B-u_A>d, \tag{2}$$
where $l,u$ are the separate residual endpoints. This covers loss of A's lower or B's upper endpoint respectively.

Recall the [three-center reduction](half-share-coefficient.md#which-draws-can-contribute). At the shortened group of size $r$ a lost total $T$ cannot pair even with the other true residual. Both truth slacks exceed $qe-2\sqrt{20h}$ by substituting the true residuals and using $|x-rT/h|<\sqrt{20r}$ for positive sizes at any passing total (Chebyshev). Hence $|T-t|>qe-2\sqrt{20h}$ and $r|T-t|<2h\sqrt{20h}$. As $r+e\ge n$, either $e=O(R)$ or $r=O(R)$. In the latter case $|T-t|=\Omega(h)$ forces $r=O(1)$ by the sharper own-size bound, giving only polynomially many draws near either complement.

Otherwise exchange $e=O(R)$ units from $A\triangle B$ for $S$ shared units including $F$ positives and $e-S$ outsiders. Let $f_A$ be A negatives removed and $f_B$ B positives removed, $w=f_A+f_B$. Then
$$r_A=n+S-a,\quad r_B=n+S-d,\quad x_A=x_*+F-a+f_A,\quad x_B=x_*+F-f_B.$$
Retention gives $|E_i|=|x_i-qr_i|\le zR/4+O(1)$ by cdf inversion at the truth and $s\le R/4$. Thus (1) applies with bounded windows. The difference of the residual centers $J_i-x_i$ (B minus A) is exactly $d-w$. Either endpoint difference adds only $O(1+\beta)$, including rounding. By (2), $w=O(1+\beta)$. Now $E_B-E_A=e/2+(1/2-q)(a-d)-w$, so $e\le zR+O(1+\beta)$. Both errors times $\log h$ are $o(R)$.

Write $g_v(x)=x(1+\log(v/x))$, $g_v(0)=0$. Uniformly for $b=O(R)$ and pool $N/h\to v>0$, expanding the falling factorial and using Stirling gives $\log\binom Nb=(b/2)\log h+R g_v(b/R)+o(R)$ (errors $O(b^2/N+\log(b+2))+o(R)$). For fixed counts an upper bound is
$$ \binom{x_*}{a-f_A}\binom{n-x_*}{d-f_B}\binom nw\binom nS\binom n{e-S}.$$
The wrong-color pools together have size $n$; ignore inserted colors. Polynomially many tuples and two orientations cost $o(R)$ in the log. With $(A',D',I,O)=(a,d,S,e-S)/R$, $\lambda=e/R$, the normalized centered bound for each is
$$ (\lambda-z)\log h+g_{1/4}(A')+g_{1/4}(D')+g_{1/2}(I)+g_{1/2}(O)+o(1).$$
The first term is at most $o(1)$, tending to minus infinity on any subsequence with limiting $\lambda<z$. At limiting $\lambda=z$ both pair sums tend to $z$, and strict concavity gives at most $C$, uniquely at all four coordinates equal to $z/2$. Apply this to a maximizing tuple and extract convergent subsequences.

At quarter phase, let $B_0$ bound $\beta$ eventually and take $\tau=1/[64(B_0+2z+1)]$. If both $|I-A'|,|I-D'|\le\tau$, these are exactly $|Y_A|,|Y_B|$. Since $|V|\le z/2+o(1)$ and $\gamma=o(1)$, (1) forces $L=J-1-\lfloor\rho\rfloor$, $U=J+1+\lfloor\rho\rfloor$ in both groups. Both differences in (2) equal $d-w\le d$. Thus a whole neighborhood is excluded. At a limiting tuple with $\lambda=z$ one difference is at least $\tau$ in absolute value; the second derivative of each pair sum as a function of its split is at most $-4/z$. By continuity also at the ends the loss is at least $2[(A'-z/2)^2+(I-z/2)^2]/z\ge\tau^2/z$. This proves a strict gap, even allowing alternative colors or a shortfall of order $R/\log h$ in the radius.

## Attainment: test a particular integer instead of rounding a root

On the first sequence take $m=j$, $\epsilon=m-\rho\asymp R^{-1/5}$, $e=4\lfloor(zR-R^{3/4})/4\rfloor$, $\ell=2\lfloor\epsilon R/(2z)\rfloor$, $b=\ell/R$. Remove $a=e/2+\ell$ A-only positives and $d=e/2-\ell$ B-only negatives. Insert $F=e/4+\ell/2$ shared positives, $e/4-\ell/2$ shared negatives and $e/2$ outsiders. All pools have linear size. For $i=-1,+1$ denoting A,B and $\delta=x_*-t/2\in\{0,1/2\}$,
$$r_i=n+i\ell,\quad x_i=x_*+i(e/4+\ell/2),\quad E_i=\delta+i(e/4+\beta b).$$
The truth passes strictly: $zs=zR/4+O(1)$ and the inward margin of order $R^{3/4}$ dominates $1+\beta$. Test $T_i=J_i-1-m=t+2\delta+i e/2-1-m$. Both residuals are interior. At this integer the doubled upper-tail margin is, directly from $2x_i=T_i+(r_i-n)+1+m$,
$$ 2(v_i T_i-x_i)+1+2zs_i=-\epsilon-\gamma+2i b(T_i-n)/R+O(R^{-1/2}).$$
Here $s_i$ uses the trial total. The same sign follows by counting sampled negatives: the lower tail at $r_i-x_i$ has correction **plus** one half. For A the margin is $-\epsilon-\gamma+2b(\beta+z+O(R^{-1/4}))+O(R^{-1/2})$; for B it is $-\epsilon-\gamma-2b(\beta+O(R^{-1/4}))+O(R^{-1/2})$. Since $bz=\epsilon+O(R^{-1})$ and $\gamma/(b\beta)=o(1)$ for $\beta>0$, the signs are respectively positive and negative with margins at least a constant times $\epsilon$, larger than the cdf error in count units. A's other tail passes by monotonicity since $T_A<t$. B requires at least $T_B+1$, but $(T_B-x_B)-(T_A-x_A)=d$. Even filling all its missed exclusives, B needs one more shared positive than A can hold. A loses a full integer, with no fallback.

The labeled multiplicity is at least
$$ \binom{x_*}a\binom{n-x_*}d\binom kF\binom{n-k}{e/4-\ell/2}\binom n{e/2}.$$
Here $(e/R-z)\log h=o(1)$ and $b\to0$. The entropy sum tends to $2g_{1/4}(z/2)+2g_{1/4}(z/4)+g_{1/2}(z/2)=C$. Finally for **every** sufficiently large even size use the same family with $m=\lfloor\rho\rfloor+2$, $\ell=2\lfloor zR/6\rfloor$. Now $1<\epsilon\le2$ and $b\to z/3<z/2$; $2bz\to2z^2/3>2$ since $1-\Phi(2)\ge(2/5)\phi(2)>1/80$ by integration by parts. Both signs have fixed slack. All five limiting counts in units of $R$ are positive, giving a finite lower bracket by the same expansion. This does not identify the exact liminf, the maximizer, or an appreciable frequency of improvement.
