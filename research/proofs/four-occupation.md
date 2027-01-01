# Three horizontal coordinates: overlapping shocks and conditional entrance

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-last-iterate-sgd).

See [the schedule](segment-proof.md) and [the two-horizontal control](cube-occupation.md). The result is per fixed law and is independent of the ICML project.

Internal locators below are relative to research/proofs/.

## 1. Statement and reductions

Write $x=(t,y)$, $D=[0,1]^3\times[0,1]$, $o=(1/2,1/2,1/2)$, $S=\{o\}\times[0,1/2]$. Start at $x_1=(1,1/2,1/2,0)$. Use A.4 of segment-proof.md §1: from $p=c=1$ take $q=p4^c$, $p'=q4^q$, $L_n=c$ on $[p,q)$ and $L_n=cn/q$ on $[q,p')$, then repeat with $(p',c4^q)$. Put $B_n=(L_n/n)^{1/4}$, $a_n=B_n/\sqrt n$. Do not restart the iterates.

Fix one law of globally finite, pointwise integrable, smooth convex losses $\ell_W$ on $\mathbb R^4$, with jointly measurable gradients $G$ individually globally Lipschitz. The mean $f$ and $g=\nabla f$ are globally 1-Lipschitz or better. The minimizers on D are precisely S, with $g=0$ there. Assume $\sup_{x\in D}\mathbb E\|G(x,W)\|^2\le2$ and uniform integrability of these squares, not domination by a common integrable variable. On S each sample has one constant last gradient component $\sigma\zeta$, $\sigma=1/16$, $\zeta$ a fair sign. No independence inside a draw is required. With IID draws from this law let
\[
 G_k=G(x_k,W_k),\quad x_{k+1}=\Pi_D(x_k-a_k G_k),\qquad
 \Delta(x)=f(x)-\min_D f,\quad \Delta_k=\Delta(x_k).
\]
All norms and projections are Euclidean.

**Theorem.** For every such fixed law, $\Delta_n/B_n\to0$ almost surely. The event can depend on the law.

The face estimate for two horizontal coordinates in cube-occupation.md §3 does not have the same exponent here. Instead we bound the sum of the worst mark probabilities over time by comparing a marked bottom support with **later low sources**. For extremely low sources the resulting critical bound still needs a probabilistic input. A low sublevel that changes little over a time window permits a comparison with reversed sign sums on that window; where the sublevel changes substantially we count windows, not individual blocks. The two estimates work on different height ranges.

Let $\mathcal F_k=\sigma(W_i:i<k)$, with completion, and use $E_k$ for conditional expectation. Integration of the supporting inequality at fixed $x\in D$ against every deterministic point of the ambient space gives $\mathbb E G(x,W)=g(x)$ by differentiability, including on faces. Thus $\xi_k=G_k-g(x_k)$ is conditionally centered with conditional second moment at most two. The residual
\[
 D_W(x)=\ell_W(x)-\ell_W(o,0)-\langle G((o,0),W),x-(o,0)\rangle
\]
is convex, nonnegative, zero on S by the sign hypothesis, with mean $\Delta(x)$. Its gradient is zero on S, since those are global minima for the residual. This also gives constancy of the entire sample gradient there. All residual evaluations are measurable (equivalently integrate the gradient difference on the line). Subtracting a random affine function is **only for comparison**, not for updating the algorithm.

For any $z\in D$ known before the draw, projection and convexity give
\[
 \|x_{k+1}-z\|^2\le\|x_k-z\|^2+2a_k(\Delta(z)-\Delta_k)
 -2a_k\langle\xi_k,x_k-z\rangle+a_k^2\|G_k\|^2.                         \tag{1}
\]
Stationarity makes the minimum global. Descent at $x-g(x)$ gives $\|g(x)\|^2\le2\Delta(x)$, hence
\[
 \sqrt{\Delta(x+e)}\le\sqrt{\Delta(x)}+\|e\|/\sqrt2.                      \tag{2}
\]

For $N=2^j$, $b=B_N$, write $J_j=[N,2N)$ on integer sources. The formulas for L agree on extension to both joins, L increases weakly to infinity, and $B_n$ decreases weakly to zero. Uniformly on $[N,4N]$,
\[
 N^{-1/4}\le b\le1,\quad b/\sqrt2\le B_k\le b,\quad b/\sqrt{8N}\le a_k\le b/\sqrt N,
 \quad b^2\sqrt N=\sqrt{L_N}\longrightarrow\infty.                         \tag{3}
\]
Moreover $\sum_j B_{2^j}^8<\infty$. All joins are powers of two. In each first stretch the dyadic cost is at most $(4/3)(c/p)^2$, with the next starting ratio $c/q=(c/p)4^{-c}$; the plateau costs $2q(c/q)^2\le2c^2 4^{-c}$ and the integers c strictly increase. In contrast the plateau sum of $a_n^2$ is at least $\sqrt{cq}\log4$.

Group consecutive j by $\beta/2<b\le\beta$, $\beta=2^{-m}$. Each group has at most $C\beta^{-8}$ members by the preceding summability. Constants may depend on the fixed law and fixed tolerances. Below, statements for late groups always mean all sufficiently large m for which the group is nonempty.

Fix $\delta>0$. Call an edge large on $J_j$ if $a_k\|G_k\|>\delta\sqrt b$. We will show
\[
 \max_{k\in J_j:\ \Delta_k\le 2 b,\ \mathrm{large}}\Delta_{k+1}/b\ \longrightarrow\ 0\quad\text{a.s.}       \tag{4}
\]
Empty maxima are zero. Work at a further fixed tolerance $\epsilon>0$. Discarding a class of occurrences below means it occurs only finitely often a.s. The expected number of large edges on one block is at most $C_\delta\beta$ by the raw moment. Discard $j<100m$ in each group at summable cost. The remaining indices of a group form an interval $\mathcal J$; put
\[
 U_j=\beta^{-12}2^{-j/2},\qquad l_j=\beta 2^{-j/2}.
\]
In particular $U_j\le\beta^{38}$. By (1) with a minimizer, $\mathbb E\sum_{J_j}a_k\Delta_k\le C$. The expected large count with $\Delta_k>U_j$ is at most $C_\delta/(\sqrt N U_j)=C_\delta\beta^{12}$ by pre-draw masking. Sum over the group and m. We need only sources with $\Delta_k\le U_j$; uniformly these approach S by compactness and the exact minimum set.

Put $M=100(1+\max_{v\in\{0,1\}^4}\|G(v,W)\|+\|G((o,0),W)\|)$. It has finite second moment. For $t\in[1/4,3/4]^3$, $0\le y\le3/4$, the horizontal norm, $(G_y)_+$ and $y(-G_y)_+$ are bounded by M; so is $\|\nabla_t D_W(t,0)\|$. Indeed choose the vertex in the gradient sign directions, and use monotonicity to bound the sum of the nonnegative coordinate contributions to $\langle G(x),v-x\rangle$ by $2\|G(v)\|$. Since $\sum_{N\text{ dyadic}}N\Pr(Z\ge cN)\le 2\mathbb E Z/c$ for integrable nonnegative Z (sum the geometric progression pointwise), $\max_{J_j} M(W_k)/\sqrt N\to0$ a.s. Thus horizontal and downward displacements on the remaining sources are $o(b)$, also after clipping. A large edge then has $u=-G_y>0$, $a_k u>\delta\sqrt b/2$ and $y\le\sqrt\beta$ eventually, using $yu\le M$. Bin $\min(1,a_k u)\in(r/2,r]$ dyadically; $c_\delta\sqrt\beta\le r\le1$, allowing unbounded proposals in the last bin. Necessarily
\[
 u\ge u_j:=r2^{j/2}/(2\beta),\qquad y'=\min(1,y+a_k u)\le y+r.
\]
By (2) it suffices to discard $\Delta(t,y')>\epsilon\beta$. For this event set $P=\operatorname{proj}_t\{x\in D:\Delta(x)\le\epsilon\beta\}$. Then
\[
 t\in T:=\{s:\operatorname{dist}(s,\partial P)\le C_\delta r\}.             \tag{5}
\]
In fact $t\in P$ and $y'\le C'_\delta r$. If $2C'_\delta r\le1/2$, extend t radially to $s=o+(t-o)/(1-2C'_\delta r)$. If t is farther than $C_\delta r$ from the boundary, s is in P. Mix a lift of s in the sublevel with $(o,1/2)$, weight $2C'_\delta r$ on the latter, then interpolate vertically with the source. This puts $(t,y')$ in the sublevel. Larger r are automatic with an enlarged constant. This projection is common to the entire group.

## 2. An ordered packing in a boundary neighborhood

Suppose $t_i$ are in a fixed bounded region of $\mathbb R^3$, with unit vectors $e_i$ such that
\[
 e_i\cdot(t_j-t_i)<-d\quad (i<j),\qquad 0<d\le1.                           \tag{6}
\]
Then their number is $O(d^{-2})$. Indeed the unit balls at the points have disjoint far caps of depth d in the indicated directions: the entire later ball misses the earlier cap. Each cap has volume $\pi(d^2-d^3/3)$. We prove the improvement for points in (5):
\[
 \#\{i\}\le C_\delta d^{-2}(r+d)^{1/6}.                                  \tag{7}
\]
Here P can be any convex compact subset of the horizontal cube with nonempty interior, as holds in (5) by continuity near $(o,0)$.

It suffices to consider $R=\sqrt{r+d}$ small. Assign each point a boundary point p within $C_\delta r$ and an outward unit normal n at p. The points $p+n$ lie on the boundary of $P+\mathbb B$ (unit ball). This boundary has a cover by $O(R^{-2})$ balls of radius R. To see this, center at a point of P: the enlarged body contains the unit ball and lies in a fixed ball. Its gauge is subadditive, 1-Lipschitz and bounded below on the unit sphere by a positive constant. Hence the radial parametrization (unit direction divided by its gauge) is uniformly Lipschitz; a sphere net suffices by area of spherical caps. Within one covering ball the p's differ by $O(R)$, as do the normals, by $\langle p-p',n-n'\rangle\ge0$. Relative to one pair $(p_0,n_0)$ the two supporting planes give $-O(R^2)\le n_0\cdot(p-p_0)\le0$. Thus after translation, rotation and division by R, this list lies in a bounded slab $|z_3|\le C_\delta R$ with separation $D'=d/R\le R$.

Split its normals from (6) by the length of the first two components, at $a=R^{1/6}$. If this length is at most a, shrink the first two coordinates by a and normalize the inverse-transformed covector (norm at most $\sqrt2$). Separation is still at least $D'/\sqrt2$ in a ball of radius $O(a)$. The ordinary cap bound gives $O(a^2/(D')^2)$. In the other list place at each point the same ellipsoid $E=\operatorname{diag}(1,1,\sqrt R)\mathbb B$. Its support value $s$ in the point's direction e is between a and 1. Far caps of support depth $D'$ are disjoint by (6); after undoing the diagonal map the depth is $D'/s\le1$, so each has volume at least $c\sqrt R(D')^2$. The support point relative to its center has third coordinate $R e_3/s$. Every cap point is within $\sqrt{2D'/s}$ of the maximizing unit vector in ball coordinates. Thus these caps occupy bounded horizontal area and thickness $O_\delta(R+R/a+\sqrt{R D'/a})=O_\delta(R/a)$. Their number is $O_\delta(R^{1/2}/(a(D')^2))$. Both bounds are $O_\delta(R^{1/3}/(D')^2)$. Summing over the cover proves (7), without a curvature assumption or any relation between e and the normal of P.

## 3. A charge for overlapping marks

Fix $\beta,r$ and a dyadic source layer $h/2<y\le h$ with $\beta^{10}\le h\le1$. For $j\in\mathcal J$ let $w_j$ be $u_j^2$ times the supremum of $\Pr(-G_y(x,W)\ge u_j)$ over deterministic sources in this layer with $\Delta(x)\le U_j$, $t\in T$, $y\le\sqrt\beta$. Use zero for the empty set. In particular $w_j\le2$. For every $0<d\le1$ we have
\[
 \sum_{j\in\mathcal J} w_j\le C_\delta\left[(d/h)^2+(m+1)d^{-2}(r+d)^{1/6}\right].                  \tag{8}
\]
For each nonzero term choose a deterministic source attaining at least half the supremum, denoted $(t_j,y_j^*)$ (not an iterate). First charge marks with $M>h u_j/(16d)$ by the geometric tail sum used in §1, now with thresholds $u_j^2$ doubling. This costs $C(d/h)^2$. Denote the remaining shock event for the chosen source by $E_j$. On it,
\[
 D_W(t_j,0)\ge y_j^*(u_j-\sigma)\ge h u_j/4
\]
by support at the source and nonnegativity. Let $e_j(W)$ be the unit direction of $\nabla_t D_W(t_j,0)$ (an arbitrary fixed unit direction if zero). For $e_j\cdot(s-t_j)\ge-d$, support at the bottom implies $D_W(s,0)\ge h u_j/8$.

Color j modulo $60m+1$. For a later chosen source $(t_b,y_b^*)$ of the same color, whenever an earlier such half-space covers $t_b$, either $|\partial_y D_W(t_b,0)|\ge u_j/16$ or $D_W(t_b,y_b^*)\ge h u_j/16$, by vertical support and $y_b^*\le h$. Consequently
\[
 \sum_{j<b\text{ in color}} u_j^2\Pr(E_j,\ e_j\cdot(t_b-t_j)\ge-d)\le C.     \tag{9}
\]
For the derivative use the geometric tail sum at this **one** bottom point with uniformly bounded second moment. For the value use nonnegativity and expectation to get $C U_b\sum_{j<b}u_j/h$ in the color, at most $C\beta^{-12-1-10}2^{-30m}$ by spacing. This reasoning does not assume the mark events are disjoint.

Here is a deterministic consequence by auxiliary thinning. Independently per index retain a mark with subprobability measure $u_j^2\mathbf1_{E_j}\,d\Pr/C_0$ (otherwise retain none). Take $C_0$ larger than 2 and twice the constant in (9). Delete a retained point whenever a previous retained half-space before deletions covers it. Conditional on retention its deletion chance is at most $1/2$ by (9) and independence. The surviving list satisfies (6) with its own directions. Its expected size is at least $\sum_j u_j^2\Pr(E_j)/(2C_0)$ in the color. Apply (7) and sum the colors. This proves (8). This auxiliary experiment neither selects the running law nor conditions an SGD draw on a future state.

For $h\ge\beta^{1+1/100}$ use $d=\beta^{13/25}$. By freshness the total expected count for a bin and layer is at most $C\beta^2\sum_j w_j/r^2$, even without occupation. Since $d=O_\delta(r)$, (8) bounds this by
\[
 C_\delta\big[\beta^{1/50}+(m+1)\beta^{13/300}\big].                     \tag{10}
\]
For smaller h we use only (8) with $d=\sqrt h$:
\[
 \sum_j w_j\le C_\delta(m+1)/h.                                           \tag{11}
\]
The need to improve on simply using (11) with unit probability of being at the bottom is real; no rate of decay of the UI tails is available.

## 4. Occupation after a pre-draw entrance

There are fixed $h_0\in(0,1/4)$ and a neighborhood of o in which, for $0\le y\le h_0$, the chance of $\sigma/2\le-G_y\le 2\sigma$ is at least $1/4$. This follows from sample continuity at $(o,0)$ and the negative sign of probability $1/2$, using shrinking closed boxes and dense countable tests. Write $K_0$ for the product neighborhood with this height range.

For deterministic end v and a pre-draw stopping index $\tau\le v$, let $D_\tau=E_\tau\|x_v-x_\tau\|$, and suppose $\sum_{\tau\le k<v} a_k^2\le C A^2$ for $0<A\le1$. For $\max_{\tau\le k<v}a_k\le h\le h_0$,
\[
 E_\tau\sum_{\tau\le k<v}a_k^2\mathbf1_{x_k\in K_0,\ y_k\le h}\le C h(D_\tau+A^2).                         \tag{12}
\]
Indeed for $z_*=(o,1/4)$, support against both ends of S gives $\langle g,x-z_*\rangle\ge\Delta+|g_y|/4$. If $R_k=y_{k+1}-y_k+a_k G_{k,y}$, vertical clipping saves at least $|R_k|/2$ in the square to $z_*$, at either face. Horizontal clipping never increases it. Thus the conditional expected sum of $a_k|g_y|+|R_k|$ is at most $C(D_\tau+A^2)$, telescoping the squares and using bounded diameter. Test $V_h(y)=\int_0^y\min(s,2h)\,ds$. The increment minus its tangent is nonnegative, and from the indicated strip on the inward event is at least $a_k^2\sigma^2/8$ without clipping. The tangent in conditional expectation costs at most $2h(a_k|g_y|+E_k|R_k|)$. Use the $2h$-Lipschitz endpoint difference to obtain (12). The proof covers the whole suffix, not just the first sojourn, and the atom at zero. No product of inward and shock probabilities is taken.

We can now discard $y\le\beta^{10}$, since $a_k\le\beta^{10}$ throughout the trimmed group. Apply (12) on each block with $D_\tau$ bounded by diameter and use the raw large-edge probability $C_\delta a_k^2/\beta$ on the low-gap sources. This costs $C_\delta\beta^9$ per block, summable after counting the blocks.

## 5. Windows of small sublevel change

Choose an integer K large, specified by the estimates in §6, and a sufficiently small fixed $A_*>0$ after K. Put
\[
 A_i=K^i\beta,\quad W_i=K^{2i},\quad 0\le i\le I:=\max\{i:A_i\le A_*\}.
\]
Use late groups, so $I\ge1$. These are scales of square-root noise and lengths in **dyadic block indices**, respectively. A window at $(j,i)$ comprises all blocks from $a=j-4W_i$ to $b'=j+4W_i$ inclusive. It is bad if not contained in $\mathcal J$. Otherwise define
\[
 P_H(v)=\operatorname{proj}_t\{x\in D:\Delta(x)\le v,\ y\le H\}.
\]
Use heights $H=A_i,2A_i,4A_i,\ldots$ up to 1, adjoining 1. Call the window good if for every listed H each point of $P_H(U_a)$ is within H of $P_H(l_{b'})$; bad otherwise. All tests are deterministic.

At scale i partition the integer indices into cells of $W_i$ consecutive indices anchored at zero. The number of cells containing a $j\in\mathcal J$ bad at this scale is at most
\[
 C(m+1) A_i^{-2}.                                                         \tag{13}
\]
Boundary failures cost only a bounded number. From each other bad cell choose one failing j and H. Color the cell indices modulo $40(m+1)$; in a color consecutive chosen j's differ by at least $(40(m+1)-1)W_i$. Thus the later upper level $U_a$ is at most the earlier lower $l_{b'}$ (the gap of endpoint indices exceeds $26m$). For fixed H, the projection of an outer witness to the inner convex set supplies a separating direction with distance greater than H from all later witnesses. Use the ordinary (6) count $C H^{-2}$ and sum the geometric series in H. This is a count for horizontal projections, **not** four-dimensional caps.

On any good window at scale $A=A_i$ we have
\[
 \sum a_k^2\le C A^2,\qquad l_{b'}\sum a_k\le C\beta^2\le C A^2.          \tag{14}
\]
Indeed each block costs $O(\beta^2)$ in squares, and the first powers sum geometrically backwards from the last block. At any pre-draw time s in this window with $\Delta_s\le U_a$, there is a point $z_0=(t_0,v_0)$ at level $\Delta\le l_{b'}$ with
\[
 \|t_s-t_0\|\le 2\max(y_s,A),\qquad 0\le v_0\le 2\max(y_s,A).             \tag{15}
\]
Use the first H covering the height. A measurable choice is the Euclidean projection of $x_s$ to the full inner set with that height cap if the horizontal distance bound is enlarged by a factor two; or project horizontally first and use the least lift (a lower semicontinuous function on the compact projection). We use the latter. Uniformly, $\|t_0-o\|$ and $\|t_s-o\|$ tend to zero by compactness. From (1) and (14), with $B=\max(y_s,A)$, for deterministic ends v through the window (allowing its final destination),
\[
 E_s\sup_{s\le k\le v}\|x_k-z_0\|^2\le C B^2.                             \tag{16}
\]
First bound the conditional means of the squares by $CB^2$ at each k. In the pathwise estimate the martingale in (1) then has conditional terminal second moment at most $CA^2 B^2$ by orthogonality. The $L^2$ maximal inequality and $E_s\sum a_k^2\|G_k\|^2\le C A^2$ prove (16). Stopping starts in these bounds can equivalently be treated separately on each $\{s=k\}$.

## 6. Conditional protection against a late entrance

Here are the two bounds needed in a good window. Write $p_0=3/2$, $\alpha=199/200$, and $\phi_A(y)=\min(1,(A/y)^{p_0})$, with value 1 at zero. The start s is at low gap $\Delta_s\le U_a$. First, for $y_s\ge A$,
\[
 \Pr_s\{\min_{s\le k\le v} y_k\le y_s/2\}\le C(A/y_s)^2.                 \tag{17}
\]
Second, for deterministic s and v with $\sum_{s\le k<v}a_k^2\ge c_* A^2$ as well as (14), where $c_*>0$ is a fixed numerical constant as in §7,
\[
 E_s\phi_{A/K}(y_v)\le K^{-\alpha}\phi_A(y_s).                            \tag{18}
\]
The coefficient in (18) matters. All constants in (14), (16), (17) and the lower variance bound are independent of K. Only after fixing K do we take $A_*$ small and m large.

**Proof of (17).** Put $Y=y_s$. When $Y\le1/200$ take z at height $H=100Y$ by mixing $z_0$ with $(o,1/2)$. Its gap is at most $l_{b'}$, and $\|t_s-z_t\|\le3Y$ eventually: $v_0\le2Y$ and the mixing weight is at most $3H$, with $\|t_0-o\|=o(1)$. A fall to $Y/2$ or lower increases the squared distance to z from its initial value by at least $(H-Y/2)^2-(H-Y)^2-9Y^2\ge cY^2$. If $Y>1/200$, instead take $z=(o,\min(Y,1/2))$. Uniform approach to S makes the initial distance $o(1)$, while the height difference after that fall is at least $Y/3$ eventually (also if $Y>1/2$). Again the increase is at least $cY^2$. In either case $\|z-z_0\|\le CY$. Apply (1) with z. The martingale's maximal second moment is at most $CA^2Y^2$ by (16); the remaining positive terms have conditional expected sum $O(A^2)$ by (14). Chebyshev and Markov give (17), including a single overshooting step.

**Comparison with signs.** For $Y\le K^4 A$, fix a large constant T depending on K, with $T>4K^4$. Set $H=T A$ and take $A_*$ small enough that $H\le1/4$. Mix $z_0$ up to height H as before. Write $z=(z_t,H)$, $b_0=(z_t,0)$. Then $\|t_0-z_t\|\le 4H\|t_0-o\|=o(A)$ for fixed K,T. Thus $E_s\sup_{s\le k\le v}\|x_k-b_0\|^2\le C_K A^2$ by (16), with constant independent of T once m is sufficiently large. Expand (1) on every suffix $[u,v)$ using $\|x-z\|^2=\|x-b_0\|^2-2Hy+H^2$. It gives simultaneously
\[
 y_v\ge y_u-\sum_{k=u}^{v-1}a_k\xi_{k,y}-E,\qquad E_s E\le C_K A/T,          \tag{19}
\]
where E denotes a nonnegative error variable. Indeed divide the sum of $\sup\|x_u-b_0\|^2$, $2 l_{b'}\sum a_k$, $\sum a_k^2\|G_k\|^2$ and four times the maximal absolute prefix of $\sum a_k\langle\xi_k,x_k-b_0\rangle$ by $2H$. The prefix bound uses conditional second moment $C_K A^4$. In (19) the sign of the centered vertical term comes from the $-H$ component in $x_k-z$.

Let $Z_k=G_y((o,0),W_k)=\sigma\zeta_k$. Continuity and square UI give
\[
 d(x)=\mathbb E|G_y(x,W)-g_y(x)-G_y((o,0),W)|^2\longrightarrow0
 \quad(x\to(o,0),\ x\in D).
\]
Indeed along every converging deterministic sequence the squared differences converge to zero a.s. and are uniformly integrable. The function is bounded everywhere on D. Given any desired positive bound, $E_s d(x_k)$ is below it uniformly here by (16), $v_0\le2K^4 A$, $\|t_0-o\|=o(1)$ and Markov, taking $A_*$ small and m large. Since $\xi_{k,y}-Z_k$ is conditionally centered, the maximal prefix of $\sum a_k(\xi_{k,y}-Z_k)$ divided by A is therefore arbitrarily small in conditional $L^2$. Choose T first and then $A_*$ and the late-group cutoff so that except with conditional probability at most $K^{-12}$, (19) holds for **all** suffixes with $\xi_{k,y}$ replaced by $Z_k$ and E replaced by $A/K$. This follows by Markov and the maximal bound with losses $A/(2K)$ each. No current sign was conditioned on a mark event.

Reverse the independent increments $-a_k Z_k/A$ on $[s,v)$ and let M' and S' be their maximum partial sum (including zero) and total. Put $z'=Y/A$. Outside that error event,
\[
 y_v/A\ge \max(M',z'+S')-1/K.                                             \tag{20}
\]
The increments have total variance between fixed positive constants and maximum absolute size $D'=o(1)$ uniformly by $j\ge100m$ and $A\ge\beta$. For $u\ge0$, reflection after the first strict passage above u sends paths with $S'>u+2D'$ injectively to paths with $M'>u$, $S'<u$, preserving probabilities. Hence
\[
 \Pr_s(M'\le u)\le\Pr_s(-u-2D'\le S'\le u)\le C(u+1/K)                    \tag{21}
\]
for late groups. For the last inequality majorize the interval indicator by a smooth cutoff supported in its $1/K$ enlargement with third derivative $O(K^3)$ (convolution after a half-width enlargement). Replace signs one at a time by independent centered Gaussians of matching variance; Taylor to second order gives error $O(K^3 D')$ because the sum of absolute third moments is $O(D')$. The normal density is bounded, and m is taken large after K. Also $\Pr_s(S'\le-u)\le\exp(-c u^2)$ by the product of cosh bounds. These marginal estimates are used by addition of the error probability, not under a conditional law given successful comparison.

**Proof of (18).** For $z'\le K^4$, (20)–(21) give $E_s\phi_{A/K}(y_v)\le C/K$ with absolute C: split at $1/K$ and on dyadic intervals $(2^l/K,2^{l+1}/K]$ for $y_v/A$ use the weight $2^{-lp_0}$ and probability at most $C2^l/K+K^{-12}$. For $z'\le K^{1/500}$ this suffices, since $1-p_0/500>\alpha$. For $K^{1/500}<z'\le K^4$, split at $y_v/A=z'/2$ and use the total in (20). The bound is
\[
 (2/(K z'))^{p_0}+\exp(-c'(z')^2)+K^{-12}\le K^{-\alpha}(z')^{-p_0}
\]
for sufficiently large K, since $12>4p_0+\alpha$. Finally for $z'>K^4$ the bound from (17) is $(2/(K z'))^{p_0}+C(z')^{-2}$, sufficient since $4(2-p_0)>\alpha$. This completes the choice of K and the proof. These constants give asymptotics, not an effective short-run guarantee.

## 7. How many low sources can be charged?

For each $j\in\mathcal J$ choose a **deterministic** $s_j$ minimizing $\mathbb E\Delta_k$ in the first quarter of $J_j$. By (1) its expected gap is at most $C/(\beta 2^{j/2})$, so $\Pr(\Delta_{s_j}>U_j)\le C\beta^{11}$. Between $s_{b-W_i}$ and $s_b$ inside the group the sum of squares is at least $c_* A_i^2$ with, for example, $c_*=1/32$: each block has $a_k^2\ge\beta^2/(16\cdot 2^j)$ on $J_j$ by $B_k\ge B_{2^j}/\sqrt2$ and $k<2\cdot2^j$, and at least three quarters of the first block and all full intervening blocks are included.

Classify each j by its **largest** bad scale i, setting $i=-1$ if all are good. If $0\le i<I$, for each cell of length $W_i$ with that class take its leftmost such j as anchor, and cover the blocks in that class in the cell by the interval of $W_i$ blocks starting at j. If $i=-1$ use the single block j. In both cases put $l=i+1$, $A=A_l$, $s=s_{j-W_l}$. The enclosing window at $(j,l)$ is good and contains s and all covered blocks. We claim
\[
 \mathbb E\phi_A(y_s)\le C A^\alpha.                                       \tag{22}
\]
To see this set $b_l=j-W_l$, $b_t=b_{t-1}-W_t$ for $l<t\le I$. Both $s_{b_t},s_{b_{t-1}}$ are in the good $(j,t)$ window since $\sum_{u=l}^t W_u\le2W_t$. If the earlier representative has gap at most $U_{b_t}$ then it meets the window's start-gap test. Thus (18) gives
\[
 \mathbb E\phi_{A_{t-1}}(y_{s_{b_{t-1}}})\le K^{-\alpha}\mathbb E\phi_{A_t}(y_{s_{b_t}})+C\beta^{11}.
\]
Iterate from $\phi\le1$, using $A_I>A_*/K$. This proves (22) with constants depending on K and $A_*$. No future-selected minimum was used for this recursion.

For $h<\beta^{1+1/100}$, let $v$ be the end destination of the covered interval. The expected sum of $a_k^2$ on its sources with $\Delta_k\le U_{j(k)}$ and $y_k\le h$ (where $j(k)$ is the source block) is at most
\[
 C h A^{1+\alpha}.                                                         \tag{23}
\]
Indeed their first occurrence $\tau$ is pre-draw. Its probability is at most $C\mathbb E\phi_A(y_s)+C\beta^{11}$, by (17) when $y_s\ge2A$ and the representative is low, and trivially when $y_s<2A$. At $\tau$ on a hit we have $\Delta_\tau\le U_{j-4W_l}$ and $y_\tau\le A$, so (15)–(16) give $D_\tau\le C A$. Apply (12) through v; all the specified sources belong to $K_0$ eventually. This prices returns even from outside the window's low sublevel after entrance. If $i=I$ there are only $C(m+1)A_I^{-2}$ cells. For these, intersect each cell with $\mathcal J$ and use (12) with bounded diameter and square sum $O(A_I^2)$ to get $C h$ per cell, without conditioning on a good larger window.

For the small layers on bad blocks use raw moments only: the conditional bin probability is at most $C a_k^2/r^2$. By (13), (23) and the top-scale bound the cost is at most
\[
 C(m+1)\frac h{r^2}\left[A_I^{-2}+\sum_{0\le i<I} A_i^{-2} A_{i+1}^{1+\alpha}\right]
 \le C_\delta(m+1)^2\beta^{1/200}.                                         \tag{24}
\]
Indeed $A_i\ge\beta$, $r^2\ge c_\delta^2\beta$, $h<\beta^{1+1/100}$ and $1-\alpha=1/200$. For $i=-1$, (23) costs $C h\beta^{1+\alpha}$ per block in square occupation. Use the sharper pre-draw probability $w_j/u_j^2\le C w_j a_k^2/r^2$ on the required tube and layer. By (11) the total cost there is at most
\[
 C h\beta^{1+\alpha}r^{-2}\sum_j w_j\le C_\delta(m+1)\beta^\alpha.          \tag{25}
\]
There are $O_\delta((m+1)^2)$ bin-layer pairs. Equations (10), (24), (25) and the discarded cases are summable in m. By Borel–Cantelli, (2) and countable $\epsilon\downarrow0$, this proves (4). In particular it is not necessary to forbid every large proposed step.

## 8. Actual last gaps, including exits and joins

We give the transfer to all iterates to make clear the scope of (4). This part follows cube-occupation.md §§8–9. On $J_j$, (1) at $z_*$ bounds $\sum a_k\Delta_k$ by a constant plus a martingale of second moment $O(b^2)$ and a nonnegative term of mean $O(b^2)$. Dividing by $b^2\sqrt N$, the Chebyshev and Markov costs are $O(1/\sqrt{NL_N})$ and $O(1/\sqrt N)$, summable dyadically. The constant vanishes after division. Since $b\sum_{J_j}a_k\ge c b^2\sqrt N$, some possibly retrospective source $s'_j\in J_j$ has $\Delta_{s'_j}=o(b)$ a.s.

Let $F(x)=\min_{z\in D}\{\Delta(z)+\|x-z\|^2\}$, with unique continuous minimizer $p(x)$ by strict convexity and compactness, $v(x)=2(x-p(x))$. Optimality gives a constrained support v at p, so $\langle g(x),v(x)\rangle\ge\|v(x)\|^2$. Testing at x and minimizing the affine support at x plus the quadratic on the whole space give $\Delta/2\le F\le\Delta$ by the self-bound preceding (2). Projection and the old competitor give
\[
 F(x_{k+1})-F(x_k)\le-a_k\langle G_k,v(x_k)\rangle+a_k^2\|G_k\|^2.        \tag{26}
\]
Credit Ou–Paudice–Wang, arXiv:2611.24151v1, pp.19–20 (B.6)–(B.10), especially the line before expectation, and p.33 (D.7)–(D.8); not their schedule.

On $[N,4N)$ set $w=a_k\|G_k\|/\sqrt b$, and $T_k=\mathbf1_{\Delta_k\le b}\mathbf1_{w\le\delta}[-a_k\langle G_k,v(x_k)\rangle/b+w^2]$. For $0<\delta\le1$, $\|v\|\le\sqrt{2b}$ on the mask. The lost linear tail costs at most $\sqrt2 E_k w^2/\delta$ since the full linear conditional mean is nonpositive on the mask. Hence
\[
 E_k T_k\le 2(1+\sqrt2/\delta)a_k^2/b,\quad |X_k|\le6\delta,\quad E_k X_k^2\le18 a_k^2/b,\qquad X_k=T_k-E_kT_k.
\]
Indeed $|T_k|\le3w\mathbf1_{w\le\delta}$. For $\eta>0$ take $C_0=8/\eta$, $\delta=\min(1,1/(12 C_0))$, $\theta=C_0\log(1/b)$. Taylor's inequality gives $\log E_k\exp(\pm\theta X_k)\le9\theta^2 b^{-1/2} a_k^2/b$. The bounds sum to $O(\theta^2\sqrt b)=o(1)$. Exponentiating each signed prefix minus its accumulated bound gives a nonnegative supermartingale starting at one. Stopping at a first crossing shows that any absolute prefix exceeding $\eta$ costs probability at most $2e^{o(1)}b^8$. Thus a.s. eventually **every** subinterval has $\sum T_k\le2\eta+C_\delta b$, by prefix differences.

Follow from $s'_j$ through the first destination with $\Delta>b$ or through $4N$ if none. For each considered t use as start i the destination of the last edge with $w>\delta$ from $s'_j$ through $t-1$, or $s'_j$ if none. Such large edges are covered by (4) on either of the two dyadic blocks by (3), since their sources have $\Delta\le b\le2 B_{2N}$ and the large threshold on the second block is no larger than the one being used. Thus $\Delta_i=o(b)$ uniformly, even if $i=t$. All remaining edges are masked small edges. By (26),
\[
 \Delta_t/(2b)\le F(x_t)/b\le o(1)+2\eta+C_\delta b.
\]
For $2\eta<1/2$ there is eventually no exit. Intersect over a sequence $\eta\downarrow0$ and use (3) on the covering intervals $[2N,4N]$. This gives the theorem, including both kinds of joins. No conditional estimate was started at a last, future-selected edge. In particular an objective error was never inferred merely from a change of height on S.
