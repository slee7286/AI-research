# Tangential noise and the last objective gap on a cube

31 December 2026 · [Registered test, independent review and AI credit](../experiments/notice-safe-paid-proof-recovery.md#review-last-iterate-sgd) · Source b83bd390112ac93107b1565b01204c3a90f7bd78. Written level 2 for the scoped statements below. No formal, priority or human clearance.

## Statement

Write $x=(t,y)\in D=[0,1]^2\times[0,1]$, $o=(1/2,1/2)$, $S=\{o\}\times[0,1/2]$. Start at $x_1=(1,1/2,0)$. Fix the distribution of an everywhere finite, pointwise integrable convex smooth loss $\ell_W$ on $\mathbb R^3$, with jointly measurable gradient $G$, each sample having its own globally Lipschitz gradient. The mean $f$ and its gradient $g$ are globally 1-Lipschitz or better, $\arg\min_D f=S$, and $g=0$ on S. Assume $\sup_{x\in D}\mathbb E\|G(x,W)\|^2\le2$, square uniform integrability over D, but no common square-integrable gradient envelope there. On S each draw has a constant third gradient component equal to a fair sign times $\sigma=1/16$. With IID draws from the fixed law and A.4 below, put
$$
 G_k=G(x_k,W_k),\qquad x_{k+1}=\Pi_D(x_k-a_kG_k),\qquad
 \Delta(x)=f(x)-\min_D f,\quad \Delta_k=\Delta(x_k).
$$
Projection and all norms are Euclidean. **For every such law, $\Delta_n/B_n\to0$ almost surely.** The event may depend on the law. This controls last objective values, not convergence to a particular point of S. No independence between components of a draw is imposed.

The issue is critical: two horizontal dimensions give only a $\sqrt y$-weighted square-integrable bound for a face spike. We do not show that all steps near the segment are $o(\sqrt{B_n})$. Instead, an upward step of size r that would create a substantial gap must start near the boundary of a **single planar projection of a sublevel set**, common to an entire group of blocks. Its width-O(r) neighborhood reduces both the price of shrinking sublevels and the square integral needed on the face. Large steps that remain are allowed to restart the small-step estimate.

## 1. Clock and elementary estimates

Exactly as in `segment-proof.md` §1, start at $p=c=1$; take $q=p4^c,\ p'=q4^q$, $L_n=c$ on $[p,q)$, $L_n=cn/q$ on $[q,p')$, then restart at $(p',c4^q)$. Set $B_n=(L_n/n)^{1/4},\ a_n=B_n/\sqrt n$. The extensions agree at q and at $p'$; L is nondecreasing to infinity, $1\ge B_n\downarrow0$, and a decreases. Indeed the ratio $L_n/n$ falls by $4^c$ on the first stretch and stays constant on the next. For dyadic $N\ge2$ let $I=[N,4N)$ on integer source indices and $b=B_N$. Uniformly through joins,
$$
 N^{-1/4}\le b\le1,\quad b/\sqrt2\le B_k\le b\quad(N\le k\le4N),\qquad
 b/\sqrt{8N}\le a_k\le b/\sqrt N\quad(k\in I),\qquad
 D_N=b^2\sqrt N=\sqrt{L_N}\to\infty .                                      \tag{1}
$$
In particular $\sum_I a_k^2\le3b^2$. We use
$$
 \sum_{N\text{ dyadic}} b^8<\infty,\qquad \sum_n a_n^2=\infty.               \tag{2}
$$
All cycle endpoints are powers of two. The dyadic first-stretch cost in (2) is at most $(4/3)(c/p)^2$ by a geometric sum, with next starting ratio $c/q=(c/p)4^{-c}$. The plateau has $2q$ dyadic starts and costs $2c^2/q\le2c^2 4^{-c}$; c runs through strictly increasing positive integers. In contrast $\sum_{q\le n<p'}a_n^2\ge\sqrt{c/q}\log(p'/q)=\sqrt{cq}\log4$.

Use $E_k$ for conditioning on the history before draw k. Integrate the sample support at each fixed feasible x against each deterministic point in the whole space. The raw bound gives integrability at x, and differentiability of f forces $\mathbb E G(x,W)=g(x)$, including on the bottom. Freshness yields $E_kG_k=g(x_k)$ and $E_k\|G_k\|^2\le2$. For any comparator z in D known before the draw,
$$
 E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(\Delta_k-\Delta(z))+2a_k^2.        \tag{3}
$$
This is projection followed by support. With a minimizer it gives $\mathbb E\sum_I a_k\Delta_k\le C$. Constants C may change and depend on the law or indicated fixed thresholds, never on the block. S contains a global minimizer by stationarity. Smooth descent at $x-g(x)$ gives $\|g(x)\|^2\le2\Delta(x)$, so for any displacement e the smooth upper quadratic implies
$$
 \sqrt{\Delta(x+e)}\le\sqrt{\Delta(x)}+\|e\|/\sqrt2.                       \tag{4}
$$

## 2. What must be excluded on a large edge

Choose $0<\rho\le1/8$ and $0<h_0\le1/4$ so with probability at least $1/4$, simultaneously for $\|t-o\|_\infty\le\rho,\ 0\le y\le h_0$,
$$
 \sigma/2\le -G_y(t,y,W)\le2\sigma.                                       \tag{5}
$$
On the negative-sign event of probability $1/2$ this holds in some neighborhood of $(o,0)$ by sample continuity. Use a countable increasing union of events on shrinking boxes, testing dense subsets. Write $K=\{\|t-o\|_\infty\le\rho,\ 0\le y\le3/4\}$. Eventually every $\Delta_k\le b$ in I has source in K by compactness and the exact minimizer set.

For each fixed $\delta>0$ we will prove
$$
 \max_{k\in I:\ x_k\in K,\ a_k\|G_k\|>\delta\sqrt b}\Delta_{k+1}/b\longrightarrow0
 \quad\text{a.s.},                                                        \tag{6}
$$
with empty maximum zero. This is a destination statement. Group dyadic N by $\beta=2^{-m}$, $\beta/2<b\le\beta$, $m\ge0$. Each group is finite. Put
$$
 U_N=\beta^{-10}/\sqrt N,\qquad l_N=\beta/\sqrt N,\qquad d=\beta^{4/5}.
$$
Fix also $\epsilon>0$. We may discard large edges as in (6) with $\Delta_k>\min(U_N,\epsilon\beta)$. Indeed the expected number with $\Delta_k>v$ is at most
$$
 \frac{2a_N}{\delta^2 b v}\mathbb E\sum_I a_k\Delta_k\le C_\delta/(v\sqrt N).
$$
For the two thresholds this costs $C_{\delta,\epsilon}(\beta^{10}+1/(\beta\sqrt N))$, summable by (1)–(2). Here and below discarding means only finitely many such block-edge occurrences a.s., by summability of expectations. No lower bound on growth away from S is used.

## 3. A two-dimensional face estimate

Define on one draw
$$
 M=1+16\sqrt3\max_{w\in\{0,1\}^3}\|G(w,W)\|,\quad
 P_0=[1/4,3/4]^2,\qquad Q_A^2=\int_{A\cap P_0}|G_y(s,0,W)|^2\,ds,\qquad Q=Q_{P_0}.
$$
Then $\mathbb E M^2<\infty$, $\mathbb E Q_A^2\le 2|A\cap P_0|$ for any deterministic measurable A by Tonelli. At any $(t,y)\in P_0\times[0,1]$ choose the vertex w in the coordinatewise sign direction of the gradient. All summands of $\langle G(t,y),w-(t,y)\rangle$ are nonnegative, and by sample monotonicity their sum is at most $\sqrt3\max_w\|G(w)\|$. Thus $\|G_t\|\le M$, $(G_y)_+\le M$ when $y\le3/4$, and $y(-G_y)_+\le M/16$.

If $(t,y)\in K, y>0, u=-G_y(t,y,W)>0$, support gives $\ell_W(t,0)-\ell_W(t,y)\ge yu$. This difference is $2M$-Lipschitz horizontally on $P_0$. On the disk about t of radius $yu/(4M)$, which lies in $P_0$, the difference is at least $yu/2$. Supporting at the bottom yields $-G_y(s,0,W)\ge u/2$ on that disk. Consequently
$$
 yu^2\le C M Q,\qquad
 Q_A\ge c_0 u\min\{r,yu/(4M)\}\quad\text{if }A\supseteq\mathbb B(t,r),   \tag{7}
$$
by integration on the smaller disk, where $c_0>0$ is numerical. No supremum is taken under the raw second-moment assumption.

For any fixed nonnegative integrable Z and $c_1>0$,
$$
 \sum_{N\text{ dyadic}} N\Pr(Z\ge c_1N)\le 2\mathbb E Z/c_1,               \tag{8}
$$
by summing the geometric series below $Z/c_1$. Using $Z=M^2$ and a countable sequence of thresholds, $\max_{k\in I}M(W_k)/\sqrt N\to0$ a.s. Thus on K the horizontal displacement and downward vertical displacement are both $o(\sqrt b)$ uniformly, even before clipping. A remaining large edge must satisfy $a_ku>\delta\sqrt b/2$ eventually. If $y\ge\beta$, (7) would require $M Q\ge c_\delta N$; (8) with $\mathbb E M Q<\infty$ excludes this too. We are left with $0\le y\le\beta$, including zero.

Bin $\min(1,a_ku)$ in $(r/2,r]$ for dyadic $r\le1$; in particular $r\ge c_\delta\sqrt\beta$ for some fixed positive $c_\delta$. This includes arbitrarily large proposals in the bin $r=1$. Let $y'=\min(1,y+a_ku)$ be the actual vertical destination. By (4) it suffices to rule out
$$
 \Delta(t,y')>\epsilon\beta,\quad x=(t,y)\in K,\quad y\le\beta,
 \quad\Delta(x)\le\min(U_N,\epsilon\beta).                                \tag{9}
$$
Indeed horizontal clipping moves t by at most $a_k\|G_t\|=o(\sqrt b)$, and one may intersect over $\epsilon=1/j$.

## 4. Dangerous sources occupy a fixed boundary tube

Let $C(v)=\{x\in D:\Delta(x)\le v\}$ and $P=\operatorname{proj}_{t} C(\epsilon\beta)$, the ordinary planar image, compact and convex. Write $T_s=\{t\in\mathbb R^2:\operatorname{dist}(t,\partial P)\le s\}$. This P is independent of N within a group and of all draws. For fixed A and $0<r\le1$,
$$
 |T_{Ar}|\le C_A r.                                                        \tag{10}
$$
For instance the planar convex boundary has length bounded by 4: the total variation in each coordinate on a circuit is twice its range, and Euclidean length is bounded by their sum (or first apply to inscribed polygons). Cover by $O(1+1/r)$ radius-r disks by arclength and enlarge them. The segment and point cases also satisfy this bound.

For all sufficiently late groups, **(9) implies $t\in T_{8r}$**. We have $t\in P$ and $y'\le y+r\le2r$ since $\beta\le r$. For $r\ge1/8$ the tube contains P. Otherwise if t is farther than $8r$ from the boundary, let $\lambda=4r$ and $s=o+(t-o)/(1-\lambda)$. Then $\|s-t\|\le8r$, so $(s,v)\in C(\epsilon\beta)$ for some v. Mix this point with $(o,1/2)$ with weight $\lambda$ on the latter. The result has horizontal coordinate t and height at least $2r$. Interpolation with the source at height y puts $(t,y')$ in the same sublevel, a contradiction. This uses a sublevel **projection**, not equality of its slices at different heights.

## 5. Shrinkage paid only near that tube

For fixed $\beta,r,\epsilon$ form the planar nested sets
$$
 A(v)=\operatorname{proj}_{t}\big(C(v)\cap\{0\le y\le\beta\}\big).
$$
They are compact convex and contain o. Call N exceptional for this bin if some $t\in A(U_N)\cap T_{8r}$ has distance greater than d from $A(l_N)$. We claim
$$
 \#\{N\text{ exceptional in group}\}\le C(m+1)\sqrt r\,d^{-3/2}.             \tag{11}
$$
Color by $\log_2 N$ modulo $22m+1$. Within a color the bands $[l_N,U_N]$ are disjoint, since $U_N/l_N=2^{11m}$ and the next possible index reduces both levels by at least the factor $2^{-(22m+1)/2}$. Enlarge all planar sets by the same closed radius-r disk. For an exceptional witness, project it to z in the inner set and use the unit direction $e=(t-z)/\|t-z\|$. The enlarged inner set is in $\langle e,w-z\rangle\le r$, whereas the enlarged outer set contains the radius-r disk about t. Its far cap of depth d misses the enlarged inner set. Here $d\le r$ eventually, uniformly in the bins. The cap has area at least $c\sqrt r\,d^{3/2}$ by integrating chords $2\sqrt{2rs-s^2}$ for $0<s<d$. All these caps are in $T_{9r}$; within a color they are disjoint by nesting. Equation (10) proves (11).

For each such N all edges in the bin together have expected count at most $C\beta^2/r^2$ by conditional raw moments, with no occupation estimate. Thus the group cost for this r is at most
$$
 C(m+1)\beta^2 d^{-3/2}r^{-3/2}.                                          \tag{12}
$$
Using $\sum_{r\ge c_\delta\sqrt\beta}r^{-3/2}\le C_\delta\beta^{-3/4}$ over the dyadic bins makes (12) at most $C_\delta(m+1)\beta^{1/20}$ after summing in r. This is summable in m, not an assertion that the exceptional blocks themselves are finite.

## 6. Occupation and the cost of returns after a localized entry

On a nonexceptional block let $E_k^*$ denote the pre-draw event that $x_k\in K,\ y_k\le\beta,\ \Delta_k\le\min(U_N,\epsilon\beta),\ t_k\in T_{8r}$. Let $\tau$ be the first such source in I, or $4N$ if absent. We require neither the current mark nor a future jump in defining this time. Conditional on a hit and the information at $\tau$, let $Z=\Pi_{C(l_N)}x_\tau$. Nonexceptionality gives a point with horizontal distance at most d and vertical difference at most $\beta$, so $\|x_\tau-Z\|\le d+\beta$. From (3) with this same Z throughout the suffix,
$$
 E_\tau\|x_{4N}-Z\|^2\le(d+\beta)^2+2l_N\sum_I a_k+2\sum_I a_k^2\le C d^2,
 \qquad E_\tau\|x_{4N}-x_\tau\|\le Cd.                                      \tag{13}
$$
The estimates can equally be obtained separately on each $\{\tau=j\}$ by conditioning before draw j. No small displacement at the start of I was assumed.

For $z_*=(o,1/4)$, support at x against both endpoints gives $\langle g(x),x-z_*\rangle\ge\Delta(x)+|g_y(x)|/4$. Vertical clipping with correction $R_k=y_{k+1}-(y_k-a_kG_{k,y})$ saves at least $|R_k|/2$ in squared distance to $1/4$ (twice overshoot times the nearer face distance, plus the overshoot square); horizontal clipping cannot increase the square. Hence
$$
 2 E_\tau\sum_{k=\tau}^{4N-1} a_k\Delta_k+\tfrac12 E_\tau\sum_{k=\tau}^{4N-1}(a_k|g_y(x_k)|+|R_k|)
 \le E_\tau[\|x_\tau-z_*\|^2-\|x_{4N}-z_*\|^2]+2\sum_I a_k^2\le C d.         \tag{14}
$$
The last inequality uses (13) and bounded diameter. Both drift directions, both faces and every intervening return are charged, including returns from earlier shots in the suffix. Pre-entry excursions are allowed in the law of the entry state.

For $a_N\le h\le h_0$ test $V_h(y)=\int_0^y\min(s,2h)\,ds$ on $[0,1]$. The convex function is $2h$-Lipschitz. At a source in K with $y_k\le h$, (5) moves up by between $a_k\sigma/2$ and $2a_k\sigma\le h$, without clipping, inside the quadratic part. The excess over the tangent there is at least $a_k^2\sigma^2/8$; everywhere else it is nonnegative. Thus
$$
 E_k[V_h(y_{k+1})-V_h(y_k)]\ge (\sigma^2/32)a_k^2\mathbf1_{x_k\in K,\ y_k\le h}
 -2h(a_k|g_y(x_k)|+E_k|R_k|).
$$
Sum on the **entire suffix** using (13) for the endpoint term and (14) for the drift/reflection. Remove the conditioning, with zero contribution if no hit. Every $E_k^*$ occurs on this suffix, including at $\tau$. We obtain
$$
 \mathbb E\sum_I a_k^2\mathbf1_{E_k^*,\ y_k\le h}\le C h d,
 \qquad \sum_I\Pr(E_k^*,y_k\le h)\le C N h d/\beta^2.                      \tag{15}
$$
The sign event has not been multiplied by a spike probability. It supplies occupation via conditional increments, not an independent event on a spike draw.

## 7. The critical tail sum

First take $h_*=\max(a_N,\beta^{10})\le\beta$. The expected bin count on $E_k^*$ with $y_k\le h_*$, including $y_k=0$, is bounded by $C h_* d/r^2$ by (15) and the conditional raw bound. Summing r costs at most
$$
 C_\delta(\beta^{49/5}+\beta^{4/5}/\sqrt N)
$$
per block, summable by (2). Neither (7) at zero nor a diffusion approximation below one step is used.

For the remainder use $Q_r=Q_{T_{9r}}$. Then $\mathbb E Q_r^2\le Cr$, so $\mathbb E[M Q_r]\le C\sqrt r$. On a bin occurrence $u>r\sqrt N/(2\beta)$. In (7), if the radius is capped at r, $Q\ge c u r\ge c_\delta'\sqrt N$, summable by (8) with $Z=Q^2$, once globally, without repeating over bins. Otherwise
$$
 y_k u^2\le C M(W_k)Q_r(W_k),
$$
since $t_k\in T_{8r}$. Partition $(\beta^{10},\beta]$ into $(h/2,h]$ with h descending dyadically from $\beta$, retaining only $y_k>h_*$. There are $9m$ layers; a contributing one has $h\ge a_N$. On each, a necessary mark event is
$$
 (M Q_r)(W_k)\ge c h r^2 N/\beta^2.
$$
The variable $M Q_r$ is **one and the same function of a fresh mark** for all N in the group at fixed r, not a random envelope selected after observing the path. By freshness at each source, (15) bounds the expected number in this layer by
$$
 C N h d\,\beta^{-2}\Pr(M Q_r\ge c h r^2 N/\beta^2).
$$
Sum first in N by (8), extending the numerical sum to all dyadic N with $\beta,r,h,Q_r$ held fixed. This costs at most $C d r^{-2}\mathbb E M Q_r\le C d r^{-3/2}$. Sum in h and r: at most $C_\delta(m+1)\beta^{4/5-3/4}=C_\delta(m+1)\beta^{1/20}$ per group. This pays the logarithmic number of layers at the critical face exponent. Together with (12) and the discarded cases, (9) occurs only finitely often a.s. for fixed thresholds. Equation (4) and countable intersections prove (6).

## 8. Entry and control of the small steps

We give the details to distinguish a large edge that lands at low gap from a small edge that can be summed. The entry and exponential prefix arguments adapt `tangential-occupation.md` §§7–9. On $J=[N,2N)$, expand the projected square against $z_*$ pathwise:
$$
 \sum_J a_k\Delta_k\le 3/2+U+Q_J',\quad
 U=\sum_J a_k\langle g(x_k)-G_k,x_k-z_*\rangle,\qquad Q_J'=\tfrac12\sum_Ja_k^2\|G_k\|^2.
$$
By conditional orthogonality $\mathbb E U^2\le6 b^2$ and $\mathbb E Q_J'\le b^2$. Relative to $D_N$ in (1) the corresponding second- and first-moment ratios are $O(1/\sqrt{NL_N})$ and $O(1/\sqrt N)$, summable dyadically. By Markov and Borel–Cantelli the RHS is $o(D_N)$ a.s. Since $b\sum_J a_k\ge D_N/\sqrt8$, a minimum-gap index $s_N\in J$ has $\Delta_{s_N}=o(b)$ a.s. It need not be predictable.

Use the constrained Moreau envelope with $\lambda=1/2$,
$$
 F(x)=\min_{z\in D}\{\Delta(z)+\|x-z\|^2/(2\lambda)\},\qquad v(x)=(x-p(x))/\lambda,
$$
where p is the unique continuous minimizer map by compactness and strict convexity. Constrained optimality gives v as a support at p on D. Combining with the support g at x gives $\langle g,v\rangle\ge\|v\|^2$. Test at x for the upper bound, and minimize the affine support at x plus the quadratic over the whole space for the lower, using $\|g\|^2\le2\Delta$. Testing after projection at the old p gives, with $v_k=v(x_k)$,
$$
 \Delta/2\le F\le\Delta\quad\text{on D},\qquad
 F(x_{k+1})-F(x_k)\le -a_k\langle G_k,v_k\rangle+a_k^2\|G_k\|^2.           \tag{16}
$$
These comparisons are inherited from Ou–Paudice–Wang, arXiv:2611.24151v1, pp.19–20, Lemmas B.5–B.7, especially the signed line before averaging (B.10), and p.33 Lemma D.2. We use neither their steps nor their global summability conclusion.

Let $A_k=\mathbf1_{\Delta_k\le b}$, $w_k=a_k\|G_k\|/\sqrt b$. On the mask $\|v_k\|\le\sqrt{2b}$. For fixed $0<\delta\le1$ put
$$
 T_k=A_k\mathbf1_{w_k\le\delta}\big[-a_k\langle G_k,v_k\rangle/b+w_k^2\big],\qquad X_k=T_k-E_kT_k.
$$
This truncation is only for analysis. The full linear term has nonpositive conditional mean on the pre-draw mask. The lost part costs at most $\sqrt2 E_k[w_k\mathbf1_{w_k>\delta}]\le\sqrt2 E_k w_k^2/\delta$. Thus
$$
 E_kT_k\le 2(1+\sqrt2/\delta)a_k^2/b,\qquad |X_k|\le6\delta,\quad E_k X_k^2\le18a_k^2/b,          \tag{17}
$$
since $|T_k|\le3w_k\mathbf1_{w_k\le\delta}$.

For fixed $\eta>0$ take $A=8/\eta$, $\delta=\min(1,1/(12A))$, $\theta=A\log(1/b)$ on late blocks. Taylor's inequality gives $\log E_k e^{\pm\theta X_k}\le9\theta^2 b^{-1/2}a_k^2/b$ because $e^{6\delta\theta}\le b^{-1/2}$. The deterministic bounds sum to $O(\theta^2\sqrt b)=o(1)$. For either sign exponentiate the signed prefix times $\theta$ minus the accumulated bounds. The resulting nonnegative supermartingale starts at one. Stopping at the first prefix crossing or block end bounds the chance of any absolute prefix of X exceeding $\eta$ by $2 e^{o(1)}b^8$. This is summable by (2). Differences of prefixes and (17) give, a.s. eventually,
$$
 \sup_{[i,t)\subseteq I}\sum_{k=i}^{t-1}T_k\le2\eta+C_\delta b.             \tag{18}
$$
There is no union over possible entry times. In particular (18) holds on retrospectively selected intervals of small edges.

## 9. Restart at the last large edge, including the exit

Fix $\eta=1/j$ with $2\eta<1/2$, and its corresponding fixed $\delta$. Work on the probability-one event of entry, (6) and (18), intersected over such j. From $s_N$, consider destinations t up to and including the first with $\Delta_t>b$, or through $4N$ if none. Every source from $s_N$ through $t-1$ has mask one and is in K eventually. If there is an edge with $w_k>\delta$ in this range, take i to be the **destination of the last such edge**. Then $\Delta_i=o(b)$ uniformly by (6). If none, use $i=s_N$. In either case all edges in $[i,t)$ are small with mask one. By (16) and (18),
$$
 \Delta_t/(2b)\le F(x_t)/b\le F(x_i)/b+2\eta+C_\delta b\le o(1)+2\eta.
$$
This includes $i=t$ if the proposed exit itself is large. Thus eventually there is no exit. For this j, $\limsup_N\max_{2N\le t\le4N}\Delta_t/b\le4\eta$. Send j to infinity, not the truncation threshold to zero inside a block estimate. Overlap of the ranges and (1) give the asserted limit for every n, including both types of joins. Compactness gives $\operatorname{dist}(x_n,S)\to0$; in particular height one, where the minimum gap is strictly positive, cannot recur. No height change along S has been counted as an objective error.

## 10. Checks, limits and the class of laws

1. **Independent localization by a support at the destination.** In (9), for $r<1/8$, $y'\le2r<1/4$. Support at $(t,y')$ against the lower source gives $g_y(t,y')>0$. Against the upper minimizer it gives $\langle g_t,t-o\rangle\ge\Delta(t,y')+(1/2-y')g_y$, so $g_t\ne0$ and $g_y\le4\|g_t\|$. For every $s\in P$, support against its lift of gap at most $\epsilon\beta$ yields $\langle g_t,s-t\rangle\le y'g_y\le8r\|g_t\|$. This half-plane precludes a disk about t of radius greater than $8r$ in P, independently of the interpolation proof.

2. **Separate packing calculation.** In a fixed color list the exceptional witnesses $t_i$ in increasing time. Each is more than d from the convex hull of all later witnesses because that hull lies in its inner projected set. Cover the tube inside the square by $O(1/r)$ grid cells of side r using (10) with a larger constant. In each cell keep only its witnesses, rescale by r, and take successive convex hulls of the tails. After adding the unit disk the areas start bounded and each deletion except the last loses at least $c(d/r)^{3/2}$ by the separating-line chord calculation. Thus at most $1+C(r/d)^{3/2}$ witnesses per cell, again (11). This also treats arbitrarily thin or moving planar sections.

3. **Independent occupation test.** Instead of retaining vertical clipping slack, take a function on the line with derivative zero below 0, s on $[0,2h]$, $2h(1-s)/(1-2h)$ on $[2h,1]$, zero above 1. Its value is unchanged by clipping and its derivative is continuous with slope at least $-4h$ a.e. The unprojected tangent remainder is bounded below by $-2h a_k^2G_{k,y}^2$, but on the good inward event from the strip equals $a_k^2G_{k,y}^2/2$. In conditional expectation this gives the positive occupation term minus $2h a_k|g_y|+4h a_k^2$. The same terminal estimate (13) and (14) without clipping slack give (15), including the atom at zero.

4. **Changing the order of the tail sum.** On the uncapped branch fix a mark value $z=M Q_r$, then any contributing height is at most $H_N=C z\beta^2/(N r^2)$. Count using (15) at $\min(\beta,H_N)$ when $H_N\ge h_*$, zero otherwise. For $H_N\ge\beta$ the geometric sum in N costs $O(dz/r^2)$. For $\beta^{10}\le H_N<\beta$ at most $9m+1$ dyadic indices contribute, each costing at most $Cdz/r^2$. Integrating over the single-mark distribution recovers §7. Without restricting the face to the tube, $\mathbb E M Q=O(1)$ would leave $d/\beta$ at the smallest bin, not summable by this argument. Without restricting the shrinking sets, a fixed-radius planar cap budget would leave $\beta d^{-3/2}$. Neither loss alone is a counterexample. For $d=\beta^s$ the two worst group powers here are $5/4-3s/2$ and $s-3/4$; balancing gives $s=4/5$. This optimizes this bookkeeping, not a lower bound on attainable rates.

5. **Why not improve the face exponent samplewise?** For a check of (7) alone choose a fixed horizontal center strictly inside the K footprint, away from o, and write $z=(t-t_0)/R$. Let U be a smooth cutoff supported on the unit disk, equal to one near zero, between zero and one. With $P$ the smooth hinge primitive from `segment-proof.md`:29–33, set
$$
 \ell_R(t,y)=R\left[C\sqrt{1+\|z\|^2}+P(2U(z)-y/R^2)\right].
$$
Take $C$ large independent of R: the horizontal Hessian in z of the first term inside the brackets dominates $2\|\nabla^2 U\|$ on the unit disk (least eigenvalue there at least $C/2^{3/2}$); the remaining rank-one Hessian is positive semidefinite. Each gradient is globally Lipschitz for fixed R. As $R\downarrow0$, M and Q stay bounded, since the large bottom derivative has size at most $1/R$ on an area at most $\pi R^2$ away from vertices. At $(t_0,R^2)$ its size is $1/R$. Thus no bound uniform in these samples for $y^\alpha u$ with $\alpha<1/2$ follows from bounded M and Q alone. This tests a deterministic inequality, not an admissible stochastic counterexample.

6. **Nonvacuity and noiseless contrast.** Take the planar law of `segment-proof.md`:29–110 in coordinates $(t_1,y)$, and add to each loss
$$
 \tfrac1{16}\big(\sqrt{1+(t_2-1/2)^2}-1\big)+\tfrac1{16}\zeta y
$$
with an independent fresh fair sign $\zeta$. The old gate is convex on the full plane by its Hessian (5); its summable first-power and mean curvature charges (6) give both mean Lipschitz bounds at most $1/2$. The added deterministic term has gradient and curvature bounded by $1/16$, unique zero at $1/2$, and the tilt has zero mean. Thus both global bounds remain below one, the minimizers on D are exactly S, and the sample third gradient on S is precisely $\zeta/16$ since the old third (formerly second) gradient vanishes there. Smoothness, individual gradient Lipschitzness and integrability persist. Raw squares are bounded in expectation by $89/128+2/256=45/64$ by orthogonality and centering. Bounded additions preserve square UI; an envelope here plus a bounded constant on the central second-coordinate slice would dominate the old gradients, contradicted by the countable face tests in `segment-proof.md`:104. If the vertical tilt alone is removed, the second horizontal coordinate remains exactly $1/2$ and the other two coordinates execute the old law unchanged; its §§6–8 give infinitely many height-one destinations with positive gap a.s. This is the earlier obstruction embedded in the cube, **not** a witness under the sign.

Only the inward event (5) is used from the tangential assumption. The upper argument needs neither UI nor absence of an envelope; it uses the raw bound, sample convexity and freshness, not a common sample smoothness modulus. The contrast shows that dropping the noise requirement altogether can change the answer, not that a fair constant sign is necessary. No arbitrary-clock, extra-dimension, feedback, uniform-over-laws event or priority claim follows.
