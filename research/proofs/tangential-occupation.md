# Tangential noise rules out the planar segment obstruction

31 December 2026 · [Review, sources and AI contributions](../experiments/paid-endpoint-first-print-audit.md#review-last-iterate-sgd) · Base 752bbcffe1036037a50d4704adbd80b0e0f8e49b. Written level 2 for the stated result only, not formal or human verification.

## Statement

Use the [segment model](segment-proof.md) and its A.4 schedule, reproduced below. From \(x_1=(1,0)\) on \(D=[0,1]^2\) project \(x_n-a_n G(x_n,W_n)\) in Euclidean norm, with jointly measurable gradients of finite, integrable, globally smooth convex sample losses on the plane, each with its own Lipschitz gradient. Fix the law before IID draws. The mean f and its gradient are globally 1-Lipschitz or better, the latter zero on the exact constrained minimizer set \(S=\{1/2\}\times[0,1/2]\). Assume raw second moments at most two, uniformly integrable squares on D but no common square-integrable envelope. Each draw has the same vertical gradient throughout S, a fair sign times \(\sigma=1/16\). Then **for every such law**, \(\Delta_n/B_n\to0\) almost surely. This is pointwise in the law. Neither an independence assumption on other coordinates of the draw nor a stationary distribution of the iterates is needed. Constants may depend on the law; N ranges over dyadic blocks.

### 1. Clock, conditional identities and a summability check

As in `research/proofs/segment-proof.md:15–25`, start at \(p=c=1\), set \(q=p4^c,\ p'=q4^q\), take \(L_n=c\) on \([p,q)\), \(L_n=cn/q\) on \([q,p')\), then restart with \((p',c4^q)\). Use \(B_n=(L_n/n)^{1/4}\), \(a_n=B_n/\sqrt n\). The extended formulas agree at the joins. Thus \(L_n\uparrow\infty\), \(1\ge B_n\downarrow0\), \(a_n\) decreases. For \(N\ge2\) put \(b=B_N\), \(I=[N,4N)\) on integer indices. Uniformly through joins,
\[
 b/\sqrt2\le B_k\le b\quad(N\le k\le4N),\qquad
 b/\sqrt{8N}\le a_k\le b/\sqrt N\quad(k\in I),\qquad b^2\sqrt N=\sqrt{L_N}\to\infty. \tag{1}
\]
The lower ratio uses \(L_k\ge L_N\). On \([N/2,4N)\), \(a_k\le 2^{3/4}b/\sqrt N\) by monotonicity of L on the earlier half, so the square sum there is \(O(b^2)\) and the step sum \(O(b\sqrt N)\).

On each second stretch \(\sum a_n^2\ge\sqrt{cq}\log4\) by integration, precluding a global square-summability argument. But
\[
 \sum_{N\text{ dyadic}} B_N^8<\infty. \tag{2}
\]
Indeed p, q and p' are powers of two. The first stretch costs at most \((4/3)(c/p)^2\) by geometric summation, and the next cycle's ratio is \(c/q=(c/p)4^{-c}\). The plateau has exactly \(2q\) dyadic starts and costs \(2c^2/q\le2c^2 4^{-c}\). The positive integers c strictly increase. This check uses the whole clock, not just a subsequence of favorable plateaux.

Write \(g(x)=\nabla f(x)\), \(\Delta(x)=f(x)-\min_D f\), \(g_k=g(x_k)\), \(\Delta_k=\Delta(x_k)\), and \(E_k\) for conditioning on draws strictly before k. For each fixed feasible x, integrating the sample supporting inequality against every fixed point in the plane gives \(\mathbb E G(x,W)\in\partial f(x)=\{g(x)\}\); the raw bound gives integrability. This works even on the face without a global differentiation majorant. Fresh draws give \(E_k G_k=g_k\), \(E_k\|G_k\|^2\le2\). The evaluated gradients need not be IID.

### 2. A deterministic budget for exceptional blocks

Let \(C(r)=\{x\in D:\Delta(x)\le r\}\), compact convex and nonempty. Define
\[
 l_N=N^{-1/2},\quad u_N=b^{-2}N^{-1/2},\quad
 d_N=\max_{x\in C(u_N)}\operatorname{dist}(x,C(l_N)).
\]
Call N exceptional if \(d_N>\sqrt b\). Then
\[
 \sum_{N\text{ exceptional}} b<\infty. \tag{3}
\]
Here is the planar argument. Write \(V(r)=\operatorname{area}(C(r)+2\mathbb B)\) for the area after adding a closed radius-two disk. This is bounded and nondecreasing. If \(d=d_N>0\), take an attaining x, its projection z onto the inner set, and \(e=(x-z)/d\). The entire enlarged inner set satisfies \(\langle e,w-z\rangle\le2\). The enlarged outer set contains the disk centered at x of radius two. Its cap beyond that plane has height d, hence area at least \(c_0 d^{3/2}\): at inward depth \(0<s<d\le\sqrt2\) the chord has length \(2\sqrt{4s-s^2}\). Thus \(d_N^{3/2}\le C[V(u_N)-V(l_N)]\), also at zero.

Group N by \(2^{-m-1}<b\le2^{-m}\), \(m\ge0\). In one group \(u_N/l_N\le2^{2m+2}\), while successive dyadic lower endpoints decrease by \(2^{-1/2}\). Subdivide by \(\log_2 N\) modulo \(4m+5\); within each class the level intervals are disjoint. Telescoping the bounded monotone V gives \(\sum_{N\text{ in group}} d_N^{3/2}\le C(m+1)\). On exceptional N, \(b\le b^{1/4} d_N^{3/2}\); sum using \(\sum_m(m+1)2^{-m/4}<\infty\). This avoids presuming any polynomial growth of f away from S.

### 3. Displacement and the price of returns

For any comparator z known at the source, projection and convexity give
\[
 E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(\Delta_k-\Delta(z))+2a_k^2. \tag{4}
\]
Using a minimizer on \([N/2,N)\), the expected weighted gap sum is bounded by a constant. The step sum there is at least \(b\sqrt N/2\). Choose a **deterministic** \(s\in[N/2,N)\) minimizing \(\mathbb E\Delta_s\) there. Then \(\mathbb E\Delta_s\le C/(b\sqrt N)\) and \(\Pr(x_s\notin C(u_N))\le Cb\). For nonexceptional N, \(Z=\Pi_{C(l_N)}x_s\) satisfies \(\mathbb E\|x_s-Z\|^2\le d_N^2+2Cb=O(b)\). Z is known before draw s. Using this same Z in (4) from s up to t gives, for \(t=N,4N\),
\[
 \mathbb E\|x_t-Z\|^2\le O(b)+2l_N O(b\sqrt N)+O(b^2)=O(b),
 \qquad \mathbb E\|x_{4N}-x_N\|\le C\sqrt b. \tag{5}
\]
This is not a claim about the total variation of the random path.

Put \(z_*=(1/2,1/4)\). Supporting against **both** endpoints of S gives
\[
 \langle g(x),x-z_*\rangle\ge\Delta(x)+|g_y(x)|/4.
\]
In fact the two bounds about \(z_*\) have opposite signed corrections \(g_y/4\). Write \(x_k=(t_k,y_k)\), \(R_k=y_{k+1}-(y_k-a_kG_{k,y})\). Vertical clipping decreases squared distance to \(1/4\) by at least \(|R_k|/2\): the unclipped overshoot has square cost plus twice its length times the distance of that face from \(1/4\). Horizontal clipping cannot increase distance. Retaining this slack in the square expansion at \(z_*\) yields
\[
 2\mathbb E\sum_I a_k\Delta_k+\tfrac12\mathbb E\sum_I(a_k|g_{k,y}|+|R_k|)
 \le \mathbb E[\|x_N-z_*\|^2-\|x_{4N}-z_*\|^2]+2\sum_I a_k^2
 \le C\sqrt b \tag{6}
\]
on nonexceptional blocks by (5) and bounded diameter. This charges mean motion in **either** vertical direction and reflection, including recovery after all earlier crossings; an assumed one-sided drift would not suffice. For example, from any stopping index in I the subsequent net vertical change up to another ordered stopping index through \(4N\) is the sum of these drift and reflection terms with signs and a centered noise sum. The latter has second moment at most \(2\sum_I a_k^2=O(b^2)\) by predictable inclusion. Thus even a return selected after reaching height one cannot be treated as a free deterministic reset. The proof uses (6), not an assumption that such returns occur.

### 4. Occupation forced by the fresh tangential sign

There are fixed \(0<r\le1/8\) and \(0<h_0\le1/4\) such that with probability at least \(1/4\) a draw satisfies
\[
 -G_y(t,y,W)\in[\sigma/2,2\sigma]
 \quad\text{throughout } |t-1/2|\le r,\ 0\le y\le h_0. \tag{7}
\]
Indeed the event of a negative gradient sign at the bottom has probability \(1/2\). On it sample continuity gives this property in some neighborhood. Use shrinking closed rectangles and continuity from below of probability; the suprema are measurable by countable dense tests. No uniform sample Lipschitz constant is required. We never multiply this probability by a purported independent mark probability.

Let \(K=[1/2-r,1/2+r]\times[0,3/4]\). For \(a_N\le h\le h_0\), test the projected height with \(V_h(y)=\int_0^y\min(s,2h)\,ds\) on \([0,1]\). It is convex, with slope between 0 and \(2h\). Its increment is at least the tangent increment. If \(x_k\in K,\ y_k\le h\) and (7) holds, the move is upward by between \(a_k\sigma/2\) and \(2a_k\sigma\le h\), with no vertical clipping. Both values are in the quadratic region; the excess over the tangent is at least \(a_k^2\sigma^2/8\). Consequently
\[
 E_k[V_h(y_{k+1})-V_h(y_k)]
 \ge (\sigma^2/32)a_k^2\mathbf1_{x_k\in K,\ y_k\le h}
       -2h(a_k|g_{k,y}|+E_k|R_k|).
\]
Sum over I without masking the left side. Its expectation is at most \(2h\mathbb E\|x_{4N}-x_N\|\). Equations (5)–(6) give, on nonexceptional N,
\[
 \mathbb E\sum_I a_k^2\mathbf1_{x_k\in K,\ y_k\le h}\le C h\sqrt b,
 \qquad \sum_I\Pr(x_k\in K,\ y_k\le h)\le C N\min(1,h b^{-3/2}). \tag{8}
\]
The second inequality uses (1) and the trivial count. It extends to all \(h\ge a_N\) by increasing C for \(h>h_0\). It is unconditional, on the actual nonstationary path, including the atom at zero. Below the one-step scale we will use raw moments instead of extrapolating this bound to zero.

### 5. Convexity spreads a vertical spike along the bottom

For a single sample put
\[
 M=1+4\sqrt2\max_{w\in\{0,1\}^2}\|G(w,W)\|,
 \qquad Q^2=\int_{1/4}^{3/4}|G_y(s,0,W)|^2\,ds.
\]
Both M and Q are in \(L^2\) by the vertex moments and Tonelli. For \(t\in[1/4,3/4]\) choose the vertex w in the coordinatewise sign direction of \(G(x,W)\). Monotonicity of this sample's gradient gives
\[
 \langle G(x,W),w-x\rangle\le\langle G(w,W),w-x\rangle\le M/4.
\]
Each summand on the left is nonnegative. Thus \(|G_t|\le M\) at every height, \((G_y)_+\le M\) for \(y\le3/4\), and \(y(-G_y)_+\le M/4\). The last estimate alone loses too much near the face.

For \((t,y)\in K\) with \(y>0\) and \(u=-G_y(t,y,W)>0\), support gives \(\ell_W(t,0)-\ell_W(t,y)\ge yu\). This difference as a function of t is \(2M\)-Lipschitz on the larger strip. For \(|s-t|\le\delta=yu/(4M)\le1/16\) it is therefore at least \(yu/2\); the interval stays in \([1/4,3/4]\). Support now at \((s,0)\) implies \(-G_y(s,0,W)\ge u/2\). Hence
\[
 Q^2\ge 2\delta(u/2)^2=yu^3/(8M),\qquad
 y^{1/3}\|G(t,y,W)\|\le H(W):=2M+2(MQ^2)^{1/3}. \tag{9}
\]
H is in \(L^2\) by Hölder. This is simultaneous for a single convex sample, not an exchange of a supremum and an expectation. It gives **no** unweighted envelope at \(y=0\). It also handles gates centered at arbitrary horizontal offsets, not just a prescribed radial trajectory.

### 6. Summable large steps from K

For every fixed \(\epsilon>0\), count edges in I with source in K and \(a_k\|G_k\|>\epsilon\sqrt b\). On exceptional N their expected number is at most \(2\sum_I a_k^2/(\epsilon^2 b)\le C_\epsilon b\), summable by (3). Otherwise the contribution with \(y_k\le a_N\) is at most
\[
 \frac{2}{\epsilon^2 b}\mathbb E\sum_I a_k^2\mathbf1_{x_k\in K,\ y_k\le a_N}
 \le C_\epsilon \sqrt b/\sqrt N
\]
by the conditional raw bound and (8). This handles the endpoint itself.

For the rest (1) and (9) require
\[
 a_N<y_k\le h(W_k),\qquad h(w)=b^{3/2}\big[H(w)/(\epsilon\sqrt N)\big]^3.
\]
Independence of each pre-draw source from its own mark makes the expected count at most
\[
 \int\sum_{k\in I}\Pr\{x_k\in K,\ a_N<y_k\le h(w)\}\,dP_W(w)
 \le C N\,\mathbb E\min\{1,(H/(\epsilon\sqrt N))^3\}. \tag{10}
\]
For \(h(w)<a_N\) the summand is zero. This integral uses only marginal source laws, not independence of sources from the vector of all marks. For each \(z\ge0\), \(\sum_N N\min(1,(z/\sqrt N)^3)\le C z^2\): below \(N=z^2\) sum N, above it sum \(z^3/\sqrt N\) geometrically (also if \(z<1\)). Integrate with \(z=H/\epsilon\). The total expected count is finite. Intersect over \(\epsilon=1/j\) to conclude
\[
 \max_{k\in I}\mathbf1_{x_k\in K}\,a_k\|G_k\|/\sqrt b\longrightarrow0\qquad\text{almost surely}. \tag{11}
\]
In particular full crossings from a bottom strip cannot recur there. This is not yet the last-gap result.

### 7. Entry in every late block

This step follows the global part of `research/proofs/interior-entry.md:37–53`, without uniqueness. On \(J=[N,2N)\) expand the projected square against \(z_*\) pathwise:
\[
 \sum_J a_k\Delta_k\le 1+U+Q_J,\quad U=\sum_Ja_k\langle g_k-G_k,x_k-z_*\rangle,\quad Q_J=\tfrac12\sum_J a_k^2\|G_k\|^2.
\]
Orthogonality gives \(\mathbb E U^2\le4b^2\), \(\mathbb E Q_J\le b^2\). Relative to \(D_N=b^2\sqrt N=\sqrt{L_N}\), the second-moment ratio for U is at most \(4/\sqrt{NL_N}\), the first-moment ratio for \(Q_J\) at most \(1/\sqrt N\). Both are summable dyadically. By Markov, Borel–Cantelli and \(D_N\to\infty\) the right side is \(o(D_N)\) almost surely. Since \(b\sum_J a_k\ge D_N/\sqrt8\), at a minimum-gap index \(s_N\in J\), \(\Delta_{s_N}=o(b)\). This analysis index need not be predictable. It is different from the deterministic index in step 3.

### 8. Fluctuations through the crossing edge

Use the constrained Moreau envelope with \(\lambda=1/2\):
\[
 F(x)=\min_{z\in D}\{\Delta(z)+\|x-z\|^2/(2\lambda)\},\qquad v(x)=(x-p(x))/\lambda,
\]
where p is its unique continuous minimizer map (compactness and strict convexity). Stationarity gives global minimality; smooth descent at \(x-g(x)\) yields \(\|g(x)\|^2\le2\Delta(x)\). Constrained optimality gives v as a support at p on D. Comparing with the support g at x gives \(\langle g,v\rangle\ge\|v\|^2\). Minimizing the supporting affine lower bound plus the quadratic over the plane, and testing at x, gives \(\Delta/2\le F\le\Delta\) on D. Testing at the old p after projection yields
\[
 F(x_{k+1})-F(x_k)\le -a_k\langle G_k,v_k\rangle+a_k^2\|G_k\|^2,\quad v_k=v(x_k). \tag{12}
\]
These are the inherited comparisons of Ou–Paudice–Wang (OPW), Lemmas B.5–B.7, D.2; the signed bound is in the proof before (B.10) is averaged.

The mask \(A_k=\mathbf1_{\Delta_k\le b}\) is pre-draw. Eventually its sources all belong to K: S lies in the relative interior of K in D and the compact complement of that interior has a strictly positive minimum gap. On this mask \(\|v_k\|\le\sqrt{2b}\). Let \(w_k=a_k\|G_k\|/\sqrt b\). For a small **fixed** \(0<\delta\le1\) set
\[
 T_k=A_k\mathbf1_{w_k\le\delta}\big[-a_k\langle G_k,v_k\rangle/b+w_k^2\big],\qquad X_k=T_k-E_kT_k.
\]
This is analysis only. The untruncated linear term has nonpositive conditional mean on the mask. The omitted linear term has absolute conditional expectation at most \(\sqrt2 E_k[w_k\mathbf1_{w_k>\delta}]\le\sqrt2 E_kw_k^2/\delta\). Consequently
\[
 \sum_I E_k T_k\ \text{on any subinterval is bounded above by }C_\delta b,
 \qquad |X_k|\le6\delta,\quad E_k X_k^2\le18 a_k^2/b. \tag{13}
\]
Indeed each mean is at most \(2(1+\sqrt2/\delta)a_k^2/b\), and \(|T_k|\le3w_k\mathbf1_{w_k\le\delta}\). In particular no conditional mean was silently restored after truncating.

Fix \(\eta>0\), \(A=8/\eta\), \(\delta\le\min(1,1/(12A))\), \(\theta=A\log(1/b)\) for late blocks. Taylor's inequality gives
\[
 \log E_k e^{\pm\theta X_k}\le9\theta^2 b^{-1/2} a_k^2/b,
\]
since \(e^{6\delta\theta}\le b^{-1/2}\). The deterministic bounds sum to \(O(\theta^2\sqrt b)=o(1)\). Exponentiating each signed prefix minus the corresponding cumulative log-mgf bound gives a nonnegative supermartingale starting at one. Stopping at its first threshold or the end of I bounds the chance that any absolute prefix sum of X exceeds \(\eta\) by \(2e^{o(1)}b^8\), summable by (2). Differences of prefixes give simultaneous interval bounds without paying a factor N. By (11), eventually no active term is truncated for this fixed \(\delta\). Intersecting over \(\eta=1/j\) and using (13) yields almost surely
\[
 \sup_{[l,t)\subseteq I}\sum_{k=l}^{t-1} A_k\big[-a_k\langle G_k,v_k\rangle/b+w_k^2\big]=o(1), \tag{14}
\]
including empty intervals. The quantity inside the supremum is independent of the analytical cutoffs after restoration.

### 9. Actual destinations and all offsets

Start at the index \(s_N\) of step 7. If \(t\le4N\) is the first subsequent index with \(\Delta_t>b\), every source in \([s_N,t)\) has mask one, **including the source of the offending edge**. By (12) and (14), \(b/2<F(x_t)\le F(x_{s_N})+o(b)=o(b)\), impossible eventually. The same inequality now holds through every destination \(2N\le t\le4N\), with \(\Delta_t\le2F(x_t)=o(b)\) uniformly. Use (1) and the overlapping ranges to obtain the claimed limit over all n, including joins. Compactness gives \(\operatorname{dist}(x_n,S)\to0\); a height-one visit would cost at least \(\min_{[0,1]\times\{1\}}\Delta>0\). Neither this positive gap nor a particular local growth law was assumed for movement inside S.

## Alternative checks and nonvacuity

1. **Occupation without a clipping term.** Replace the convex test by a function on the whole line whose derivative is zero below zero, s on \([0,2h]\), \(2h(1-s)/(1-2h)\) on \([2h,1]\), and zero above one. It is unchanged by clipping, is \(2h\)-Lipschitz and has second derivative at least \(-4h\) almost everywhere, with continuous piecewise linear first derivative. Test the unprojected vertical proposal. Its tangent remainder is at least \(-2h a_k^2 G_{k,y}^2\) everywhere, and on (7) from the small strip it equals \(a_k^2G_{k,y}^2/2\). Thus its expectation is bounded below by the same positive occupation term minus \(2h a_k|g_{k,y}|+4h a_k^2\). The endpoint comparison in (6) even with projection slack discarded now gives (8). In particular outward signs at y=0 cannot invalidate the count by being clipped.
2. **Independent tail summation.** Split the region above \(a_N\) at \(h_*=b^{3/2}\). Above \(h_*\), a large step requires \(H>\epsilon\sqrt N\), costing at most \(3N\Pr(H>\epsilon\sqrt N)\). In \((2^{-j-1}h_*,2^{-j}h_*]\), \(j\ge0\), keep only the part above \(a_N\). A nonempty layer costs by (8), (9) and freshness at most \(CN2^{-j}\Pr(H>\epsilon 2^{-(j+1)/3}\sqrt N)\). Sum first in N using \(\sum_{N\text{ dyadic}}N\mathbf1_{N\le z^2}\le2z^2\), then in j using \(\sum_j2^{-j/3}<\infty\). This recovers (10) without using a random strip height. Replacing (9) by the vertex-only estimate would not pass this calculation.
3. **Nonvacuity and joint signs.** Take the actual law in `segment-proof.md:29–110` and add the independent linear tilt \(\sigma\zeta y\) with a fresh fair \(\zeta\). Conditional on any old mark j, horizontal and vertical signs have all four pairs with probability \(1/4\) each. On every \((1/2,s)\in S\), the bump and compensator gradients are zero (\(u=u'=K'=0\) there in that note, gate argument nonpositive); the base gradient is zero. The sample gradient is exactly \((\sigma\xi,\sigma\zeta)\). Its mean and the entire mean loss are unchanged. Global smoothness and sample convexity are preserved by the tilt: the original gate Hessian is a nonnegative diagonal term plus a positive semidefinite rank-one term even below the face, with the old summable mean curvature charges \(R_j^2 j^{3/2}\) and \(A^2j^{-5/2}\). The first-power global majorant remains integrable, so the global mean and gradient bounds and exact minimizers persist. The new raw square bound is \(89/128+1/256=179/256<2\) by independence; bounded addition preserves square UI. An envelope plus \(1/16\) would dominate the original gradients, impossible by the countable bottom tests with \(\sum p_j w_j^2=\infty\). Thus even the old gates can coexist with this sign: the conclusion is about their access along SGD, not their removal from the loss class.
