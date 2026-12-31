# Failure of last-gap protection by a constant tangential sign in finite dimension

31 December 2026 · [Registered test, independent review and AI credit](../experiments/paid-square-structural-preflight.md#review-last-iterate-sgd) · Source 34edab37c633490370279ffe4e0c5c514c835995. Written level 2 for the scoped statements below. No formal, priority or human clearance.

## 1. Result and design

Use exactly the clock of `research/proofs/segment-proof.md` §1: start at \(p=c=1\), set \(q=p4^c,\ p'=q4^q\), take \(L_n=c\) on \([p,q)\) and \(L_n=cn/q\) on \([q,p')\), then restart at \((p',c4^q)\). Put \(B_n=(L_n/n)^{1/4}\), \(a_n=B_n/\sqrt n\). The extensions agree at q and at p'; B is nonincreasing to zero, \(a_n\le1\). On a plateau \([q,p')\), \(B_n=\beta=(c/q)^{1/4}\) and there are \(2q=2c\beta^{-4}\) dyadic blocks. All indices refer to the one uninterrupted run.

**Theorem.** In dimension 19 there is a single law satisfying all the hypotheses of `research/proofs/cube-occupation.md` with 18 horizontal coordinates, for which almost surely there are edges \(n\to\infty\) with
\[
 x_n\to(o,0),\qquad \Delta_n/B_n\to0,\qquad \Delta_{n+1}/B_{n+1}\to\infty.
\]
Here D is the unit cube, o its horizontal center, \(S=\{o\}\times[0,1/2]\), \(x_1=(1,1/2,\ldots,1/2,0)\), \(x_{n+1}=\Pi_D(x_n-a_n\nabla\ell_{W_n}(x_n))\) in Euclidean norm, \(f=\mathbb E\ell_W,\ \Delta_n=f(x_n)-\min_D f\). Fix the law first, then take IID draws. In particular the universal finiteness assertion fails, even with independent fair vertical tilts. This construction also embeds in every fixed larger dimension; it does not identify a least dimension of failure.

Here is the mechanism. Center the horizontal coordinates and denote them by \(w\in[-1/2,1/2]\) (first), \(z\in[-1/2,1/2]^{16}\) and \(u\in[-1/2,1/2]\); y is the actual last coordinate. Bounded noise in w activates convex losses that move z toward a location coded by the scale of w, at speed measured in \(\sum a_n^2\). A different fixed, very small slope at each such location pushes u toward the end of a soft constraint \(u+D_0 y\le D_0\). The slope acts on the much faster \(\sum a_n\) scale. It supplies a short period of strong downward pressure through the constraint, even though there is no mean slope anywhere on S. A separate mark, concentrated in that location, then violates the constraint in one step. It need not traverse the segment. All the scale choices enter the loss law, not the oracle inputs.

## 2. Geometry and time allocation

Select a sufficiently sparse infinite subsequence of plateaux, indexed by g. Within one of them use the following powers of its \(\beta\):
\[
 H=\beta^{.001},\quad R=\beta^{.239},\quad D_0=\beta^{.240},\quad r=\beta^{.255},\quad h=\beta^{1.500},\quad s=\beta^{.001},\quad \nu=\beta^{.003},\quad \delta=\beta^4,
\]
\[
 K=\lfloor\beta^{-1.985}\rfloor,\qquad J=\lceil\beta^{-2.005}\rceil.
\]
All decimal exponents are exact. In particular \(D_0=o(R), R=o(H)\). Constants throughout are independent of g and the location in it, and inequalities for sufficiently small \(\beta\) can be imposed from the start.

Take K centers \(Z_i=H_i e_i\) in \(\mathbb R^{16}\), with unit \(e_i\), \(H\le H_i\le2H\), in order of nonincreasing radius. Use shells spaced by \(1000R\) and on each use directions separated in chord distance by \(100\sqrt{R/H}\). Indeed the graph \((v,\sqrt{1-\|v\|^2})\) over a small fixed 15-dimensional box contains at least \(c_1(H/R)^{15/2}\) such points by a grid. With the shells the count is at least \(c_2(H/R)^{17/2}=c_2\beta^{-2.023}\). Discard surplus. For any earlier j in this group,
\[
 e_j\cdot Z_i\le H_j-1000R, \qquad \|Z_i\|\le H_j.                    \tag{1}
\]
Use chronological order also across groups. Older groups have much larger radii.

Use disjoint phases \([M_i,4N_i)\) in the plateau. For local index \(l=0,\ldots,K-1\) use \(M_i=q2^{q+2Jl}\), \(N_i=M_i2^J\). Since \(2KJ+2=o(q)\), even destination \(4N_i\) is inside the plateau. Gaps between phases are not skipped by SGD. Write \(M,N\) for the current endpoints. In particular \(M^{-1}\) is smaller than every fixed power of \(\beta\), \(\sum_M^{N-1}a_n^2\asymp\beta^2J\to\infty\), and \(\sum_N^{4N-1}a_n^2=O(\beta^2)\). Define
\[
 \lambda_i=R/(\beta\sqrt{N_i}),\quad U_i=2r\sqrt{N_i}/\beta,\quad p_i=s/U_i^2.       \tag{2}
\]
Thus \(\lambda_i\sum_{M}^{4N-1}a_n\le4R\), \(\lambda_i\sum_N^{2N-1}a_n\ge R/\sqrt2\), and \(N_i p_i=s\beta^2/(4r^2)\).

For dyadic \(d=2^{-j},\ j\ge1\), assign the target \(T_d=Z_i\) throughout the band
\[
 \beta^{10} a_{4N}^{1/3}\le d\le\beta^{-10}a_M^{1/3};                  \tag{3}
\]
else set it to zero if in no band. These bands are disjoint: successive N to next M ratios in time give a factor \(2^{-J/6}\) in cube-root step, beating the two polynomial margins. Separate groups further if necessary.

Here and below sparsity means ordinary forward choices. We give details to ensure no limit-order assumption. Make each next H less than a hundredth of the preceding H and likewise for \(D_0\); require \(\beta_g\le2^{-g}\), starting arbitrarily small. The deterministic shelves below have coefficients \(\tau_g=2^{-q}\). Arrange for every phase i that
\[
 \sum_{j>i}\lambda_j+\sum_{g'>g}(\nu_{g'}+\tau_{g'})\le\lambda_i\beta^{10},\quad
 \sum_{j>i}p_j\le p_i,\quad
 \sum_{j\ge i}p_j U_j\le\beta^{10}.                                      \tag{4}
\]
Within a group the relevant successive ratios for \(\lambda,p,pU\) are \(2^{-J},2^{-2J},2^{-J}\). For new groups each total can be forced below any prescribed positive bound, so allot geometrically decreasing shares of the remaining bounds for the finitely many earlier phases. Also require that at \(M_i\) twice the step times the maximum horizontal z-Hessian bound of any earlier shock loss (defined below) is at most \(1/4\). Within the group those Hessians are \(O(U_jh/R^2)\), so the interphase gap suffices; earlier groups are finite. Bounds on series below may all be made arbitrarily small by starting late and thinning further. None of this depends on the draws.

## 3. One law on the whole space

Use the smooth switch \(\theta\) of `segment-proof.md`:29–33, zero up to zero, one from one, strictly between in between, nondecreasing. Set \(P(v)=\int_0^v\theta(t)\,dt\). Let \(C_\delta\) have value and derivative zero at zero and second derivative \(\theta(v/\delta)\theta(3-v)\). It is zero for nonpositive arguments, has derivative bounded by 3 and Hessian by 1; for \(0\le v\le 2\),
\[
 (v-\delta)_+\le C_\delta'(v)\le v,\quad (v-\delta)_+^2/2\le C_\delta(v)\le v^2/2.            \tag{5}
\]
Use a small fixed \(\epsilon>0\), independent of all scales. Sum the following terms to form one sample. Independent discrete choices each have remaining probability at the zero function. All sampling is repeated freshly, even on failed attempts.

* Independent linear terms \(\sigma(\xi w+\zeta y)\), with independent fair signs and \(\sigma=1/16\). Add the deterministic function
\[
 \epsilon\{P(-u)+P(y-1/2)\}+\sum_g\tau_g P(\|z\|-3H_g)
 +\sum_i\lambda_i R_i P((e_i\cdot z-u-H_i+12R_i)/R_i).                    \tag{6}
\]
Here and throughout, \(R_i,h_i\) etc. are the parameters of i's group. The last sum consists of pulses. The apparent norm singularity in each shelf lies in its constant region. Every derivative of positive order of these sums converges uniformly: order m costs at most \(C_m\tau_g(1+H_g^{1-m})\) or \(C_m\lambda_i R_i^{1-m}\); the coefficients beat every fixed power. Values converge on compact sets by vanishing at the origin.
* Independently choose group g with probability \(\nu_g\) and add the cone penalty
\[
 \epsilon C_{\delta_g}(u+D_{0,g} y-D_{0,g}).                             \tag{7}
\]
This sampling, rather than putting a series with all its high derivatives in each loss, makes individual smoothness immediate. In particular \(u_n\ge0\) always: at \(u\ge0\) its downward step is at most \(a_n\epsilon u\) by (5) since \(y\le1\); pulses push up. The starting value is zero.
* Independently choose d with probability \(d/2\) and add the driver
\[
 \epsilon d^2\{P(w/d-2+\phi(z-T_d))+P(-w/d-2+\phi(z-T_d))\},\qquad
 \phi(v)=\kappa(\sqrt{1+\|v\|^2}-1).                                     \tag{8}
\]
Fix \(0<\kappa\le1/100\) so \(0\le\phi\le1/4\) for all cube states and targets. This is convex on the whole space, with gradient \(O(\epsilon d)\) and Hessian \(O(\epsilon)\). Its z-gradient equals \(\gamma(z-T_d)\), \(0\le\gamma\le C d^2\), zero unless \(d\le |w|\), and at least \(c_3 d^2\) in coefficient when \(d\le |w|/4\). The w-gradient has the sign of w, magnitude at most \(\epsilon d\), exactly \(\epsilon d\) in the latter range.
* Independently choose a single label i with probability \(p_i\) and add the following shock. Let \(m_R\) be max of three real arguments convolved in argument space with an even smooth probability density supported in the ball of radius \(R/100\) (rescale one fixed bump). It is convex, nondecreasing in each argument, agrees with a winning coordinate of margin \(>R/50\), and has bounded first derivatives and Hessian \(O(1/R)\), by convolution of the Lipschitz max. With group subscripts suppressed take
\[
 Q_i=\frac{U_i h}{R}\,m_R\left(0,\ e_i\cdot z-H_i+8R-(R/h)y,\ 2(\sqrt{R^2+\|z\|^2}-H_i)-R\right).       \tag{9}
\]
All arguments are convex. The last one cuts off the vertical derivative beyond the shell, without requiring convexity of a product of cutoffs. On the whole space
\[
 \|\nabla_z Q_i\|\le C U_i h/R,\quad |\partial_y Q_i|\le U_i,\quad
 \|\nabla^2 Q_i\|\le C U_i/h,\quad \|\nabla^2_{zz} Q_i\|\le C U_i h/R^2.       \tag{10}
\]
These bounds include the mixed derivatives (the radial Hessian is at most \(2/R\)). For \(y\ge0\) a nonzero vertical derivative requires
\[
 e_i\cdot z\ge H_i-9R,\qquad H_i-9R\le\|z\|\le H_i+10R.                  \tag{11}
\]
Indeed the second argument must come within \(R/50\) of both competitors. Hence at most one label has nonzero vertical derivative: shells are separated, as are groups, and on a shell \(\|z/\|z\|-e_i\|^2\le 38R/(H_i-9R)\). At \((z,y)=(Z_i,0)\), \(\partial_y Q_i=-U_i\). Earlier labels have value and gradient zero at \(Z_i\) for every \(y\ge0\), by (1) and \(\sqrt{R^2+H_j^2}-H_j=o(R)\) for their shell. The same holds for earlier pulses at \(Z_i\) for any \(u\ge0\).

All functions are globally finite smooth convex with individually globally Lipschitz gradients, and Borel (countable choices). All non-linear terms are nonnegative, vanish with zero gradient on S and vanish at the centered origin with height zero. The signs average to zero. The shelves exclude \(z\ne0\); dyadic drivers exclude \(w\ne0\); (6) excludes \(u<0,y>1/2\); arbitrarily small cone widths exclude \(u>0\) on D. Thus the exact minimizing segment and the prescribed constant sample sign hold. The mean gradient is zero there.

For quantitative budgets, fix \(\epsilon\) small and start late so the entire nonshock part, including signs, has global gradient and Hessian norms each at most \(1/2\) for every draw (use (5)–(8), and the convergent derivative sums). The weighted global gradient and Hessian bounds of the shocks are at most \(C\sum_i s_i/(U_i h_i)\), which can be made less than \(1/4\) by (2) and the size of M. This also gives pointwise absolute integrability and permits differentiation of the mean, with both required global Lipschitz constants at most one. On D the horizontal shock square charge is at most
\[
 C\sum_g K_g s_g(h_g/R_g)^2\le C\sum_g\beta_g^{.538},
\]
and the vertical one at most \(\sup_g s_g\) by (11). Make their sum at most \(1/4\); the raw expected square for the whole gradient is then at most \(2(1/2)^2+2/4\le2\). The same tail bounds tend uniformly to zero on deleting finitely many groups, and finitely many remaining shock labels are bounded; hence square UI, including the bounded other terms. But at the countable bottom tests just given, any simultaneous envelope would have squared expectation at least \(\sum_i p_i U_i^2/4=\sum_g K_g s_g/4=\infty\). All moment and unbiasedness claims at the iterates follow by freshness. In particular no boundedness of \(\sup_x\|G(x,W)\|\) in \(L^2\) was used.

## 4. Conditional preparation: routing a point without a time input

Fix a phase i and condition on any past at M of the actual run. In the analysis chain use fresh shock labels distributed conditionally on avoiding \(j\ge i\) (including the null label among the allowed choices); do not change any other independent choices. We specify the coupling in §6. Write \(E_n\) for expectation before draw n. Every estimate in this section holds uniformly over the initial state with \(u\ge0\). Lack of independence of w and z causes no problem.

**Fast coordinate.** Writing \(m_n=E_n G_w\), the geometric d sums in (8) give
\[
 c_4 |w|^3\le w m_n\le C |w|^3,\quad E_n G_w^2\ge\sigma^2,\quad |G_w|\le C,\qquad
 c_4|w|^3\le E_n\gamma\le C |w|^3.                                      \tag{12}
\]
The lower bounds use a d in \([|w|/8,|w|/4]\) when \(w\ne0\). In all estimates of this section expectations without index are conditional at M. Uniformly for \(2M\le n\le4N\),
\[
 \mathbb E w_n^4\le C a_n^{4/3}.                                         \tag{13}
\]
Indeed expansion of the projected fourth power gives an upper bound \(w^4-c a |w|^5+C a^2w^2+C a^4\); absorb half the negative term, bounding the remainder by \(C a^{8/3}\) by scaling \(|w|/a^{1/3}\). On the preceding half interval with steps comparable to \(a=a_n\), Jensen gives \(v_{j+1}\le v_j-c a v_j^{5/4}+C a^{8/3}\), \(v_j=\mathbb E w_j^4\). Above \(C' a^{4/3}\) it drops by at least \(c'a v_j^{5/4}\), increasing \(v^{-1/4}\) by at least \(c''a\) until entry (zero is entry). Below the threshold it can overshoot by at most \(C a^{8/3}\). Since \(n a^{4/3}\gg1\) uniformly, (13) follows.

Call a driver bad if its d is outside (3), otherwise good, using coefficient zero for a null draw. Then
\[
 \mathbb E\sum_{2M}^{4N-1}a_n\gamma_{\rm bad}\le C\beta^{10}\sum_{2M}^{4N-1}a_n^2=O(\beta^{9.995}).                    \tag{14}
\]
Indeed small scales contribute at most \(C\beta^{30}a_n\) in expectation for the coefficient, and large ones at most \(C\mathbb E[|w_n|^3\mathbf1_{|w_n|>\beta^{-10}a_n^{1/3}}]\le C\beta^{10}a_n\) by (13).

Let \(A=2M\), \(F=M2^{\lfloor J/2\rfloor}\). On \([A,F)\) the realized sum of \(a_n\gamma_{\rm good}\) is at least \(c_5\beta^2J\) except on a set of probability \(o(D_0 R)\). Here are details. Expanding the actual w-square, subtract the conditional means of the unprojected increments \(-2a wG_w+a^2G_w^2\). The centered sum has second moment at most \(C\sum_{A}^{F-1}(a_n^{8/3}+a_n^4)\) by (13). The clipping loss is nonnegative, at most \(C a_n\mathbf1_{|w_n|>1/4}\), so its summed expectation is at most \(C\sum a_n^{7/3}\). Both sums are smaller than all powers of \(\beta\), by integration from M. The same is true of the variance bound \(C\sum a_n^2\mathbb E|w_n|^3\) for the centered sum of \(a_n\gamma\), by (12)–(13). Thus all three errors are at most one with the stated probability of exception. Telescoping and bounded endpoints imply
\[
 2\sum_A^{F-1}a_n w_n m_n\ge \sigma^2\sum_A^{F-1}a_n^2-O(1).
\]
Use (12) for \(E_n\gamma\), and (14) with Markov to discard bad weight greater than \(\beta^2\) on the whole interval through \(4N\). This proves the assertion since \(\beta^2J\to\infty\) faster than \(|\log\beta|\).

**Routing.** At fixed other coordinates the z-gradient of the earlier pulses, earlier retained shock and shelves up to this group is that of a convex function minimized at \(Z_i\), by (1), (9) and \(u\ge0\). With twice the step its gradient map is nonexpansive relative to that point: integrate the positive semidefinite Hessian along the segment, using (4) and the horizontal Hessian size condition following it. The good drive pulls exactly along \(z-Z_i\), with \(2a\gamma\le1\) here. Averaging these two double-step maps and using projection gives
\[
 \|z_{n+1}-Z_i\|\le (1-a_n\gamma_{\rm good})\|z_n-Z_i\|+
 C a_n\gamma_{\rm bad}+a_n(\lambda_i+\lambda_i\beta^{10}).               \tag{15}
\]
This is a pointwise bound, not a mean tracking assumption. The pulse spend up to F is \(O(R\sqrt{F/N})\). Therefore at F distance is \(o(R)\), except with probability \(o(D_0R)\). From F through \(4N\), (15) bounds distance by \(5R\). We need a little more: throughout that suffix, with \(e=e_i\),
\[
 z_n=Z_i-l_n e+v_n,\qquad 0\le l_n\le 4R,\qquad \sup_n\|v_n\|=o(R).     \tag{16}
\]
Indeed start with \(l_F=0\). In this description all earlier shocks vanish even for y zero: \(\|z\|\le H_i+o(R)\) makes their radial competitor negative with margin and (1) makes their second argument negative. Older groups are farther away still. Earlier pulses vanish by (1), shelves up to g vanish, and the current pulse is fully on for \(u\le 2D_0\), otherwise still has coefficient between zero and \(\lambda_i\). The good drive multiplies l and v by \(1-a\gamma_{\rm good}\); add the actual nonnegative current pulse step to l, and put bad drives and later pulse/shelf errors in v. Their total norm is \(O(\beta^2+R\beta^{10})=o(R)\). Projection in z is inactive since these bounds keep the proposal strictly inside. This proves the description by induction, with a deterministic vanishing error bound on the good event. In particular **during the preparation interval an initially large u need not turn the pulse on**.

## 5. Reaching the corner and paying for returns

Set \(Y=10^{-5}D_0 R\). We show, in the chain without new shocks, that with probability at least \(c_6D_0R\) at N, y is at most Y, u is at most \(2D_0\), and (16) holds up to N. The exception probabilities in §4 allow intersections without any independence assumption on that event.

On the suffix in (16) all y motion other than the fair sign and reflection is downward. Take the shortest final interval of \([F,N)\) on which the sum of \(\sigma^2 a_n^2\) reaches one, possible since the available sum diverges. The bottom-reflected walk from 1 on that interval, without upper clipping, dominates y. Its endpoint is the maximum of 1 plus the full noise sum and the suffix sums including zero, by iteration of the positive part. Reverse the independent sign increments and write their partial sums as \(S_j\), total S'. Reflection of the remaining signs after the first crossing above Y maps \(\{\max S_j>Y,S'\le-1\}\) injectively into \(\{S'>1+2Y\}\), preserving probability. Thus the desired event has probability at least \(\Pr(1\le S'\le1+2Y)\ge cY\). For the last bound insert a fixed smooth bump of height one, supported inside this interval by rescaling, and replace each sign by a centered Gaussian of the same variance. Taylor through order two bounds the expectation error by \(C Y^{-3}\sum a_n^3=o(Y)\); the Gaussian variance is between one and two and its bump expectation is at least a constant times Y.

To see the upper bound on u at N, on \([F,N)\) no earlier pulse acts and positive per-step motion is at most \(2a_n\lambda_i\). Whenever \(u\ge 3D_0/2\), a draw of cone g subtracts at least \(a_n\epsilon D_0/3\), by (5). On \([N/2,N)\) the sum of \(a_n\) times these independent indicators has mean \(\gtrsim\nu\beta\sqrt N\) and variance \(O(\beta^2)\). The probability of less than half that mean is smaller than any power of \(\beta\). More precisely, for the endpoint bound use just \([N-\lfloor N\beta\rfloor,N)\) instead: its mean is \(\gtrsim\nu\beta^2\sqrt N\), variance \(O(\beta^3)\), still with superpolynomial reliability. On this shorter interval total upward motion is \(O(\beta R)=o(D_0)\), and if u stayed above \(3D_0/2\) the subtraction would exceed the diameter. Nonnegativity prevents a hidden lower clipping gain. This proves the assertion at N.

We detail the short pulse analysis, to distinguish a near visit from a usable occupation bound. From N to \(4N\) consider a reference chain in \((u,y)\), with constant push \(+a_n\lambda_i\) in u, the true cones, penalties \(\epsilon[P(-u)+P(y-1/2)]\), the vertical sign, and cube projection. Its mean potential V is these mean penalties minus \(\lambda_i u\). This reference agrees with the analysis chain on (16) **up to a negligible later pulse perturbation**, provided u stays small. To avoid assuming this, replace the constant push in the reference by \(a_n(\lambda_i+b_n)\) where \(0\le b_n\le\lambda_i\beta^{10}\) is the pre-draw total later pulse coefficient in the analysis chain, truncated to this interval. For the current pulse we first verify persistence. In the reference, from \(u_N\le2D_0\), except with probability smaller than any power of \(\beta\), u stays below \(3D_0\) until \(4N\): partition \([N,4N)\) into intervals of length \(\lfloor N\beta\rfloor\) with a possible short last one. Each full interval has the same lower count estimate as the short interval above, simultaneously by a union bound. Positive motion in each is \(O(\beta R)\); each full one must visit \(u\le 3D_0/2\). Therefore the asserted bound holds, and (16) implies the current pulse is fully on even up to \(3D_0\) since \(D_0=o(R)\). By induction the reference then agrees exactly on this event. The use of the reference avoids any conditioning on future good events in the recursions below.

Write \(x=(u,y)\) locally, \(x_*=(D_0,0)\), \(e'=u+D_0 y-D_0\), \(\lambda=\lambda_i\). For all feasible x the mean field obeys
\[
 \langle\nabla V(x),x-x_*\rangle\ \ge\ \tfrac14\lambda(|u-D_0|+D_0 y)-C\lambda\beta^4.              \tag{17}
\]
The current cone contributes \(\epsilon\nu C'_\delta(e')e'\), the linear term \(\lambda(D_0 y-e')\). For \(e'\ge2\delta\) the cone pays at least \(2\lambda e'\) since \(\epsilon\nu\delta\gg\lambda\); for smaller positive excess the loss is \(O(\lambda\delta)\); negative excess helps. Use \(|u-D_0|\le |e'|+D_0 y\). Earlier cones and the fixed penalties are minimized at the tip; future cones cost \(O(\lambda\beta^{10})\) by (4). No assertion that a noisy equilibrium lies on the corner is needed.

Start a deterministic projected descent for V at the reference state at N with \(0\le u\le2D_0,\ y\le Y\). Its height never increases. By \(\lfloor 3N/2\rfloor\) its distance to the tip is at most \(3Y\). In fact below \(D_0-D_0Y\) the current and earlier cones have zero derivative and u increases by at least \(a\lambda/2\); above \(D_0+2\beta^4\) it decreases by at least \(a\lambda\). These thresholds form a trapping interval up to one-step overshoot \(O(a_N)\), since the steps are bounded and directed inward outside. The initial distance in u is at most \(D_0=o(R)\) and \(\lambda\sum_N^{\lfloor3N/2\rfloor-1}a_n\gtrsim R\). Next, at distance \(d'\ge\beta^2\), expanding the projected square and using (17) gives a decrease of at least \(a_n\lambda D_0 d'/4\) in squared distance, hence \(a_n\lambda D_0/8\) in distance. Indeed \(\beta^4=o(D_0\beta^2)\) and \(a_N/\lambda=\beta^2/R\) is **not** small enough to discard a bare \(O(a_n^2)\) term at that radius. Instead use smoothness: the deterministic gradient map with twice the step is nonexpansive, and \(\|\nabla V(x_*)\|\le 2\lambda\). Integrating the Hessian (norm at most one) gives
\[
 \|\nabla V(x)\|^2\le 2\langle\nabla V(x)-\nabla V(x_*),x-x_*\rangle+8\lambda^2.
\]
Thus the square term is absorbed leaving errors \(O(a_n^2\lambda(d'+\lambda))\), negligible at the stated radius. The available distance decrease through \(2N\) exceeds \(3Y\), since \(\lambda\sum_{\lfloor3N/2\rfloor}^{2N-1}a_n\ge R/4\) eventually. Once below \(\beta^2\) the overshoot is at most \(O(a_N)\). This proves deterministic distance \(O(\beta^2)\) at \(2N\).

Conditioning at N on any such start, the expected squared distance of the reference at \(2N\) from this deterministic comparison is \(O(\beta^2)\). Indeed compare the proposals before projection: the mean descent map is nonexpansive by the Hessian bound, the additional predictable push costs \(O(a_n\lambda\beta^{10})\) in the square by bounded diameter, and the centered innovation costs \(O(a_n^2)\) in expectation. Telescope. Now expand the reference square about the tip on \([2N,4N)\) itself. By (17), dropping the nonnegative terminal square,
\[
 \sum_{2N}^{4N-1} a_n\lambda\,\mathbb E_N(|u_n-D_0|+D_0 y_n)\le C(\beta^2+R\beta^4).                 \tag{18}
\]
Hence the expected fraction of these sources not satisfying \(|u-D_0|\le h,\ y\le h\) is at most \(C\beta^2/(R D_0 h)=O(\beta^{.021})\). In particular with conditional probability tending to one at least N sources satisfy both. This counts all intervening returns and both clips. It is the fast deterministic release, not a uniform long-time density, that permits such high occupation.

## 6. Real marks, real gaps, and recurrence

The analysis can be coupled without a selection bias. At each draw use a Bernoulli of parameter \(P_i=\sum_{j\ge i}p_j\le2p_i\); on success draw a label from that tail proportionally, otherwise choose the earlier label or null according to their conditional distribution. Generate this latter choice independently even on success. In the analysis chain always use this latter choice. Thus its earlier probabilities are rescaled by \(1/(1-P_i)\), immaterial: all uses of earlier shock labels in §§4–5 were pointwise, and (12)–(14) concern independent driver/sign coordinates. Equivalently this is the chain conditioned on no tail draws in the phase. It is independent of the Bernoulli and tail-label arrays. It coincides up to the source of the first tail draw with the real chain.

With probability at least \(cD_0R\) there are at least \(N/2\) sources in \([2N,4N)\) satisfying (16), \(|u-D_0|\le h, y\le h, |w|\le\beta^2\). Indeed the event at N can be defined using only the history through that state, and the reference estimates conditional on it hold uniformly. The bad routing and persistence events for the full suffix have unconditional (given M) probability \(o(D_0R)\), so remove them by subtraction, not by conditioning the reference on their complement. By (13) and Markov, more than \(N/2\) violations of the w bound likewise have probability \(o(D_0R)\).

At each such source the second argument of (9) wins by margin at least R: \(e_i\cdot z\ge H_i-4R-o(R)\), \(y\le h\), \(\|z\|\le H_i+o(R)\). Thus the actual draw i adds \(-U_i\) vertically and no u-gradient. All other components affecting u and y are uniformly bounded. By (2) the projected next height lies between \(r/2\) and \(2r\) for late groups, and \(|u_{n+1}-D_0|\le h+O(a_n)\). The vertical proposal cannot overshoot one; horizontal clipping is coordinatewise, and even the shock's z-step is at most \(C r h/R\). The true cone excess at the destination is at least \(D_0 r/3\). Hence
\[
 \Delta_{n+1}\ge c\nu D_0^2r^2,\qquad \Delta_{n+1}/B_{n+1}\ge c\beta^{-.007}.              \tag{19}
\]
For the source, the driver mean is \(O(|w|^3)\) by summing \(C d^2 |w|\) over dyadic \(d\le |w|\) (including probabilities). Earlier shocks and pulses and shelves up to g are zero by (16), the present and later pulse costs are \(O(\lambda_i)\), the mean new shock values \(O(\beta^{10})\) by (4), (10) and vanishing at the origin. Earlier cones are inactive, the current cone costs \(O(h^2)\), later ones and shelves \(O(\lambda_i\beta^{10})\). Thus \(\Delta_n=o(\beta)\), uniformly. These are actual exits from below the normalized threshold, not an inference from unprojected proposal size. In fact for any fixed \(A>0\) and sufficiently late groups this single edge exits \(\{\Delta\le A\beta\}\) starting from within it. The localization from `cube-occupation.md` §4 is consistent: for the horizontal projection of \(\{\Delta\le A\beta\}\), (5) requires \(u\le D_0+\delta+O(\sqrt{A\beta/\nu})\) (all heights nonnegative), while the source has \(u\ge D_0-h\). It lies within \(o(r)\) of that boundary. Many angular and radial centers can share this one thin strip.

Conditional on the analysis trajectory, the chance of a first tail draw with label i at one of those sources is at least \((N/2)p_i(1-P_i)^{4N}\gtrsim Np_i\), since \(NP_i=o(1)\). This is a sum over mutually exclusive first hits; the source is fixed before its actual mark. Uniformly over histories at M the real conditional success probability is consequently at least
\[
 c D_0 R\,s\beta^2/r^2=c\beta^{1.970}.                                 \tag{20}
\]
By iterated conditioning, the probability of no success among the K phases of this group is at most \(\exp(-c'\beta^{-.015})\), summable over selected groups. This allows arbitrary states in between, in particular after all earlier shots, through every plateau/ramp join and every unselected cycle; the invariant \(u\ge0\) is pathwise. Borel–Cantelli proves the theorem. Both n and \(n+1\) of every selected hit use exactly \(B_n=B_{n+1}=\beta\); nothing requires a shock on a join. The height of the constructed departures tends to zero. We do not claim macroscopic departures.

For any larger fixed dimension, insert centered horizontal coordinates started at zero and add to every loss a sufficiently small positive multiple of \(\sqrt{1+\|v\|^2}-1\) in those coordinates. The gradient and Hessian fit the strict slack, these coordinates stay zero, and all claims including absence of an envelope persist by restriction. This is per dimension and law, not a common probability-one event.

## 7. Checks without a selected-time martingale argument

A second deterministic arrival argument bypasses the norm-decrease calculation in §5. In the noiseless projected mean comparison from N let q_j(x) denote the probability-weighted nonnegative u derivative of cone j and let L be floor(3N/2). Starting in the specified box, y never rises. Whenever u≥D₀+2δ the current derivative exceeds twice λ_i; at u≥0 all cone derivatives sum to at most εu since y≤1 and the probabilities sum to at most one. Hence u stays in [0,2D₀+O(a_N)] and neither u clip contributes. Telescoping u from N to L forces ∑a_n∑_{j≤g}q_j≥λ_i∑a_n−O(D₀)−O(Rβ^10)≥R/4 eventually. Here j indexes groups, and later widths cost (4). Each such derivative contributes at least D₀ times as much downward y-motion. If y had never hit zero, the total drop would exceed the initial 10^−5D₀R. Thus y_L=0 and it stays zero. On [L,2N) below u=D₀ the earlier and current derivatives vanish, and above D₀+2δ the current one dominates; the remaining push budget exceeds 2D₀. Thus |u_{2N}−D₀|≤2δ+O(a_N), independently confirming the initialization needed for (18). For the random comparison the projection of the two proposals cannot increase squared separation; the centered cross term vanishes before projection conditional on the present state, not conditional on the successful shot.

A separate first-hit check is to condition on the comparison chain and require exactly one tail draw in the entire phase, at one of its qualifying indices and of label i. For m qualifying sources this has probability m p_i(1−P_i)^{4N−M−1} with P_i=∑_{j≥i}p_j. It gives the same lower order with no use of the path after a real impulse. The order of quantifiers and the absence of any future-selected martingale start are essential.

The exponent budget identifies two different losses. With shell spacing and the 15 angular parameters the available center exponent is (17/2)(.239−.001), larger than 1.985 by .038. A single shell loses this slack. The fraction of bad sources after arrival costs exponent 2−.239−.240−1.500=.021. Independently the normalized gap gains 1−.003−2(.240+.255)=.007, and the aggregate hit exponent gains 1.985−(.240+.239+.001+2−2·.255)=.015. Neither many trials without occupation nor occupation without a real gap would suffice. Compare the [three-dimensional bound](cube-occupation.md); no transfer to a different oracle, clock, or venue.
