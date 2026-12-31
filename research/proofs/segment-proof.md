# Visits to the end of a minimizing segment and jumps across it

Written proof for last-iterate-sgd, source 47a0db8dea522903aa68ff773589c8a405d4403b, arm anonymous-paid-destination-crosswalk:2f925787888b24dcf9413cae4fd35fdfe61a5f32fb04bdb00ab86939d8cfd03c. Internal derivation, not a formal proof or external review.

## Statement

Let \(D=[0,1]^2\), \(S=\{1/2\}\times[0,1/2]\), \(x_1=(1,0)\). Use exactly A.4 in §1, then fix a single law, then draw \(W_1,W_2,\ldots\) IID from it. Write \(x_n=(1/2+v_n,y_n)\), \(G_n=\nabla\ell_{W_n}(x_n)\) and \(x_{n+1}=\Pi_D(x_n-a_nG_n)\) with Euclidean projection. There exists such a law of everywhere finite convex \(C^\infty\) losses on \(\mathbb R^2\), each with globally Lipschitz gradient (not uniformly so), integrable at every point, with jointly measurable gradients, for which:

* \(f=\mathbb E\ell_W\) and \(\nabla f=\mathbb E\nabla\ell_W\) are globally 1-Lipschitz or better, \(\arg\min_D f=S\), and the mean gradient vanishes on S.
* The raw second moments on D are at most two. The squares are uniformly integrable over D but no common square-integrable gradient envelope exists there. Fresh samples give the same conditional bounds at iterates.
* For some deterministic \(h>0\), almost surely there is a subsequence of sources \(n\to\infty\) tending to \((1/2,0)\) with \(\Delta_n/B_n\to0\), yet \(y_{n+1}=1\) and \(\Delta_{n+1}\ge h\) at every corresponding destination, where \(\Delta_n=f(x_n)-\min_D f\). In particular \(\limsup_n\Delta_n/B_n=+\infty\) almost surely.

A height change within S would not suffice. The construction supplies a downward drift proportional to the squared horizontal offset, replenishes this offset with bounded horizontal noise, and makes upward shocks locally rarer than the return drift in first moment. A single successful mark pays for crossing the entire flat part. The location of its support, not a time or step argument of the loss, selects its scale.

## 1. The exact clock

Start at integers \(p=c=1\); let \(q=p4^c,\ p'=q4^q\). Set \(L_n=c\) on \([p,q)\), \(L_n=cn/q\) on \([q,p')\); repeat with \((p',c4^q)\). Put
\[
 B_n=(L_n/n)^{1/4},\qquad a_n=B_n/\sqrt n,\qquad T_N=\sum_{n=1}^N a_n^2.
\]
The extended formulas for L agree at the joins. The ratio \(L_n/n\) falls by \(4^c\) on the first stretch and is constant on the second, so \(1\ge B_n\downarrow0\), \(n^{-3/4}\le a_n\le n^{-1/2}\), and \(a_n\) is decreasing. As the cycles progress \(c\to\infty\), and for \(N=p'-1\),
\[
 T_N\ge \sqrt{c/q}\sum_{n=q}^{p'-1}1/n\ge\sqrt{cq}\log4,\qquad \log_2 N\le \log_2 q+2q\le3q.                 \tag{1}
\]
Thus \(T_N\to\infty\) and \(T_N/\sqrt{\log_2 N}\) is unbounded along these endpoints. We need the latter price, not just divergent total square mass. No individual cycle is repeated by the algorithm.

## 2. A smooth base with transverse return

Use coordinates \(v=t-1/2,y\) on the plane. Let \(\theta\) be the CDF of the density proportional to \(\exp[-1/(s(1-s))]\) on \((0,1)\), zero density elsewhere. It is smooth, zero up to 0, strictly increasing on \((0,1)\), one from 1 on. Define
\[
 P(z)=\int_0^z\theta(s)\,ds,\quad \rho(r)=1+\int_1^r\theta(2s-1)\,ds\quad(r\ge0),\quad r=\sqrt{v^2+(2-y)^2}.
\]
The function \(\rho\) is nondecreasing and convex, constant for \(r\le1/2\), equals r for \(r\ge1\), and is at least r everywhere. In particular
\[
 F(v,y)=\lambda\,[\rho(r)-(2-y)+P(y-1/2)]
\]
is smooth even at the norm singularity, convex and nonnegative globally. The radial Hessian eigenvalues away from the origin are \(\rho''\) and \(\rho'/r\), bounded by \(2\|\theta'\|_\infty\) and 2. Choose \(\lambda>0\) with \(3\lambda\le1/4\) and \(\lambda(2+3\|\theta'\|_\infty)\le1/4\); this bounds both the global gradient norm and Hessian norm of F by \(1/4\).

On D, \(1\le r<3\), and F vanishes precisely on S. In these coordinates let \(D_y=F_y\), \(\mu=\lambda/3\), \(\kappa=\lambda/15\). Then
\[
 F_v=\lambda v/r,\quad vF_v\ge\mu v^2,\qquad
 1/4\ge D_y=\lambda\left[\frac{v^2}{r(r+2-y)}+\theta(y-1/2)\right]\ge\kappa v^2.            \tag{2}
\]
The drift is zero on S, not a hidden positive slope along the minimum. In particular the population can be flat there. Use independent horizontal Rademacher noise of size \(\sigma=1/16\).

## 3. Fix constants before the law

Here are compatible choices, including slack for the separate check in §9. Fix an even smooth bounded function \(\phi\) equal to \(z^2\) on \(|z|\le1\) and 4 for \(|z|\ge2\), e.g. blend with \(\theta(|z|-1)\). Write \(H_i=\|\phi^{(i)}\|_\infty\) for \(i=1,2,3\). Set
\[
 d=\sigma/4,\quad g=\sigma^2/2,\quad C=2H_1+H_2,\quad C_0=1/\mu,\qquad
 \alpha=\min\{g/(g+C),\ 1/2,\ g^2/(64 C_0)\}>0.
\]
Choose \(M>1\) large and \(\eta>0\) small so that
\[
 C_0/M^2\le\alpha/4,\qquad \eta C_0/(\kappa d^2)\le\alpha/4.                \tag{3}
\]
Set \(A=2M^2\). These choices precede the mark truncation. No constant here depends on a later tail bound for the horizontal third moment.

## 4. One fixed distribution of smooth convex gates

We use the compensated bump construction of research/proofs/stationary-shocks.md:40–72 with a different law, scale and dynamics. Take smooth even cutoffs \(0\le u,\psi\le1\) with u equal to 1 for \(1/2\le|s|\le2\), zero outside \(1/4<|s|<4\), and \(\psi=1\) for \(1/4\le|s|\le4\), zero outside \(1/8<|s|<8\). Products of rescalings of \(\theta\) on the rising and falling intervals suffice. Set \(K(0)=K'(0)=0\), \(K''=(1+2\|u''\|_\infty)\psi\). Then K is nonnegative, even and convex, and K' is bounded, not necessarily localized.

For integers \(j\ge j_0\ge2\) set
\[
 R_j=2^{-j},\quad p_j=R_j^4/\sqrt j,\quad w_j=A/R_j^2,\qquad \delta_j=j^2.
\]
Take \(\Pr(J=j)=p_j\), the remaining mass at 0, and an independent fair sign \(\xi\). With \(W=(J,\xi)\), set \(Q_0=0\) and
\[
 s=v/R_j,\qquad z=2u(s)-w_j y/\delta_j,\qquad
 Q_j(v,y)=\delta_j[K(s)+P(z)],\qquad \ell_W(t,y)=F(v,y)+\sigma\xi v+Q_J(v,y).          \tag{4}
\]
There is no observation, time or step input beyond the spatial query. All maps are jointly Borel. The marked gradient is \((D_j,-Z_j)\), with
\[
 D_j=\delta_j(K'(s)+2\theta(z)u'(s))/R_j,\qquad Z_j=w_j\theta(z)\ge0,
\]
zero for label 0. On the whole plane, with \(b=(2u'(s)/R_j,-w_j/\delta_j)^{\mathsf T}\),
\[
 \nabla^2 Q_j=\operatorname{diag}\!\left(\frac{\delta_j}{R_j^2}[K''(s)+2\theta(z)u''(s)],0\right)+\delta_j\theta'(z)bb^{\mathsf T}\succeq0.          \tag{5}
\]
Indeed \(K''\ge2|u''|\). This includes the mixed derivative and the region below the square. Each Hessian is globally bounded for its own j. Evenness and convexity in v give \(vD_j\ge0\) and \(D_j(0,y)=0\). For a finite constant \(C_*\) depending only on the cutoffs, globally
\[
 |D_j|\le C_*\delta_j/R_j,\quad 0\le Z_j\le w_j,\qquad
 \|\nabla^2 Q_j\|\le C_*(\delta_j/R_j^2+w_j^2/\delta_j).
\]

## 5. Moment, return and regularity budgets

With \(R=R_j\), the decisive sums have individual terms
\[
\begin{array}{c|ccccc}
 &p_j\delta_j/R&p_j w_j&p_j\delta_j/R^2&p_jw_j^2/\delta_j&p_j(\delta_j/R)^m\\ \hline
 &R^3j^{3/2}&A R^2/\sqrt j&R^2j^{3/2}&A^2j^{-5/2}&R^{4-m}j^{2m-1/2}
\end{array}                                                        \tag{6}
\]
for \(m=2,3\). All sum. In contrast \(p_jw_j^2=A^2/\sqrt j\) does not sum. For \(y\ge0\), \(Z_j>0\) implies \(R_j/4<|v|<4R_j\), hence at most five labels at any point, none at zero. In particular, uniformly on D,
\[
 \mathbb E Z_J^2\le 5A^2/\sqrt{j_0},\qquad
 \mathbb E Z_J\le (80 A/\sqrt{j_0})v^2.                                  \tag{7}
\]
The second inequality uses \(R_j^2\le16v^2\) on active labels. It charges even partially active shocks and labels not selected by our success event.

Fix \(j_0\) so large that \(\Pr(J=0)\ge1/2\), the sum of the global gradient majorants weighted by \(p_j\) is at most \(1/4\), the analogous Hessian sum at most \(1/4\), \(C_*^2\sum p_j\delta_j^2/R_j^2+5A^2/\sqrt{j_0}\le1/4\), and \(80 A/\sqrt{j_0}\le\eta\). This is possible after fixing A. All samples vanish at \((t,y)=(1/2,0)\); the integrable first-power global gradient majorant therefore gives absolute integrability at every input and permits differentiation of the mean. Both Lipschitz constants of \(f=F+\sum p_jQ_j\) and its gradient are at most \(1/2\). Each \(Q_j\ge0\) vanishes on S, so (2) and F's zeros give exactly S on D. The gradient on S is zero in mean and \((\sigma\xi,0)\) for every sample. These sample losses are affine on the segment, as required by flatness of their convex average (the nonnegative Jensen deficit has mean zero). They need not minimize there.

On D, \(\mathbb E\|\nabla\ell_W\|^2\le2(1/4+1/16)^2+2/4=89/128<2\). With the indicator \(J\ge m\), the base/sign square cost gains \(\Pr(J\ge m)\), the horizontal square sum is its tail and the vertical bound becomes \(5A^2/\sqrt m\). These tend uniformly to zero, and finitely many remaining samples have bounded gradients, proving square UI. Conversely at the countable tests \((1/2+R_j,0)\) the vertical magnitude for label j is at least \(w_j-1/4\ge w_j/2\). Any simultaneous envelope would have second moment at least \(\sum p_jw_j^2/4=\infty\). There is no second-moment assertion off D.

Use \(E_n\) for conditioning on the draws strictly before n. At a source \((v,y)\) write \(X=G_{n,t}\) for the horizontal gradient, \(m=E_n X\), \(Z=Z_{J_n}(v,y)\) and \(a=a_n\). The new draw is independent of the source; the evaluated gradients themselves need not be IID. From (2), (5)–(7), the independent sign and \(f_v(0,y)=0\),
\[
 vm\ge\mu v^2,\quad |m|\le |v|,\quad \sigma^2\le E_n X^2\le2,\quad \sup_{D}\mathbb E|G_t|^3<\infty,\qquad E_n Z\le\eta v^2.      \tag{8}
\]
The third moment is only horizontal; no such bound is used for Z.

## 6. Pathwise occupation at horizontal scale \(\sqrt a\)

For any finite list of one-step quantities \(U_n\) with \(E_nU_n^2\le C' a_n^2\), almost surely
\[
 \sum_{n\le N}(U_n-E_nU_n)=o(T_N).                                       \tag{9}
\]
Indeed, dividing differences by \(1+T_n\) gives a martingale series with summable second moments, since \(\sum a_n^2/(1+T_n)^2\le\int_0^\infty(1+t)^{-2}dt\). Apply square-integrable martingale convergence and Kronecker's lemma. For increments of uniformly Lipschitz tests evaluated at source and destination with the same parameter, the hypothesis follows from projection and the raw bound. The statement also applies to \(a_n Z\) by (7). All sums below run from 1 through N unless otherwise indicated; dropping finitely many terms costs \(o(T_N)\).

Projection in v clips to \([-1/2,1/2]\), so \(E_n(v_{n+1}^2-v^2)\le-2\mu a v^2+2a^2\). By (9) and telescoping,
\[
 \limsup_N T_N^{-1}\sum a_n v_n^2\le C_0.                              \tag{10}
\]
This alone does not force any offset. To prove occupation away from zero use \(h_a(v)=a\phi(v/\sqrt a)\). For late n, \(2\sqrt a\le1/2\), so \(h_a(v_{n+1})=h_a(v-aX)\) even on a clipping step. Its first derivative is bounded by \(\sqrt a H_1\); the parameter derivative \(\phi(z)-z\phi'(z)/2\), \(z=v/\sqrt a\), is uniformly bounded. Thus the sum of actual increments \(h_{a_n}(v_{n+1})-h_{a_n}(v_n)\) is \(O(1)\) by telescoping and the finite total variation of a. By (9) their conditional increments sum to \(o(T_N)\).

Taylor expansion with (8) gives, uniformly in the pre-draw state,
\[
 E_n[h_a(v_{n+1})-h_a(v)]
 =-a^{3/2}\phi'(v/\sqrt a)m+\tfrac12 a^2\phi''(v/\sqrt a)E_nX^2+O(a^{5/2}).                 \tag{11}
\]
The remainder is bounded by \(H_3a^{5/2}E_n|X|^3/6\). On \(|v|\le d\sqrt a\), the displayed terms without the remainder are at least \((\sigma^2-2d^2)a^2\ge g a^2\). Elsewhere they are at least \(-C a^2\): the first derivative vanishes for \(|v|\ge2\sqrt a\), and on its support \(|m|\le2\sqrt a\). Since \(a_n\to0\), the total remainder is \(o(T_N)\). Hence, with \(S_N'=\sum a_n^2\mathbf1_{|v_n|>d\sqrt{a_n}}\),
\[
 g(T_N-S_N')-CS_N'\le o(T_N),\qquad \liminf_N S_N'/T_N\ge g/(g+C)\ge\alpha.             \tag{12}
\]
By (10), the weight \(a_n^2\) lost to \(|v_n|>M\sqrt{a_n}\) has limsup fraction at most \(C_0/M^2\). No deterministic radial trajectory or stationarity of the process has been assumed.

## 7. Return after departures: paying for the flat part

The actual vertical map is \(y_{n+1}=\Pi_{[0,1]}(y-aD_y+aZ)\). Because \(Z\ge0\) and \(0\le D_y\le1/4\), including both clips,
\[
 y_{n+1}\le y-\min\{y,aD_y\}+aZ\le y-\kappa a v^2\mathbf1_{y>a}+aZ.
\]
Telescope, retaining initial height at cost at most one. Equations (7)–(10) give
\[
 \kappa\sum a_n v_n^2\mathbf1_{y_n>a_n}\le 1+\sum a_n Z_{J_n}(v_n,y_n)
 \le 1+\eta\sum a_n v_n^2+o(T_N).                                      \tag{13}
\]
This prices all past jumps, even repeated returns from height one, without restricting the law to paths with no earlier marks. On \(|v|>d\sqrt a\) we have \(a^2\le av^2/d^2\). Subtracting the two losses in (3) from (12), the predictable event
\[
 G_n^*=\{d\sqrt{a_n}<|v_n|\le M\sqrt{a_n},\quad y_n\le a_n\}
\]
satisfies
\[
 \liminf_N \frac{1}{T_N}\sum a_n^2\mathbf1_{G_n^*}\ \ge\ \alpha-C_0/M^2-\eta C_0/(\kappa d^2)\ \ge\ \alpha/2>0\quad\text{a.s.}                              \tag{14}
\]
The two costs are charged on the same path. Small distance to S alone would give no such inequality.

## 8. Predictable selection, repeated hits and actual destinations

On \(G_n^*\) select the integer \(j=\lceil\log_2(1/|v_n|)\rceil\), so \(R_j\le|v_n|<2R_j\). Define success to require \(G_n^*\), \(j\ge j_0\) and \(J_n=j\); outside the event no label is needed. On these good sources j tends uniformly to infinity with n since \(|v_n|\le M\sqrt{a_n}\). For all sufficiently late good sources the conditional success probability is therefore
\[
 p_j=R_j^4/\sqrt j\ge d^4a_n^2/(16\sqrt j),\qquad j\le1+\log_2(1/d)+(3/8)\log_2 n.           \tag{15}
\]
At \(N=p'-1\), for sufficiently large cycles all such indices through N satisfy \(j\le2q\) by (1). Hence the sum of the conditional probabilities up to N is at least
\[
 \frac{d^4}{16\sqrt{2q}}\big[(\alpha/2-o(1))T_N-O(1)\big],
\]
which diverges along these endpoints by (1) and \(c\to\infty\). This uses the whole prefix, not an unproved per-cycle count. If \(P_n\) are the conditional probabilities, for each deterministic start k the product of the no-success indicator through N from k with \(\exp(\sum_{n=k}^N P_n)\) has expectation at most 1 by iteration, since \((1-P_n)e^{P_n}\le1\). Fatou's lemma and the divergent sum imply zero probability of no more successes after k. Intersect over k. No independence of occupied times, or conditioning on future occupation, is used.

At a late success \(u(v/R_j)=1\), and
\[
 2=A/M^2\le a_nw_j<4A/d^2,\qquad w_j y_n/\delta_j\le4A/(d^2j^2)\le1.
\]
Thus \(z\ge1\) so \(Z=w_j\). Before vertical projection the destination is at least \(2-a_n/4>1\); projection sets \(y_{n+1}=1\) regardless of the sign or horizontal clipping. Consequently \(\Delta_{n+1}\ge h:=\lambda P(1/2)>0\). At these sources \(y_n\le a_n\le1/2\) eventually, and \((1/2,y_n)\) is stationary. Smoothness gives \(0\le\Delta_n/B_n\le M^2 a_n/(2B_n)=M^2/(2\sqrt n)\to0\). The sources tend to the bottom endpoint, whereas the destinations have distance at least \(1/2\) from S. Since \(B_{n+1}\to0\), the asserted limsup follows. This proves the existence statement for the actual A.4 iterates.

## 9. Separate calculation of the fragile occupation step

This check replaces the compact test and third-order expansion (11) entirely. It is by the same researcher. For \(b=\sqrt a\) use the convex function \(H_b(v)=v^2\) for \(|v|\le b\), and \(2b|v|-b^2\) otherwise. On the feasible interval its derivative in b has magnitude at most 1, so the changing-test increments telescope up to \(O(1)\). Its Lipschitz constant in v is \(2b\le2\), allowing (9).

First test the unprojected point \(v-aX\). The remainder over the tangent at v is nonnegative by convexity. If \(|v|\le d b\) and \(J_n=0\), both points are in the quadratic part for late n since \(|X|\le1/4+\sigma\) there. On this event the remainder equals \(a^2 X^2\); averaging over the independent sign and using \(\Pr(J=0)\ge1/2\) contributes at least \(g a^2\mathbf1_{|v|\le d b}\). The expected tangent cost is at most \(2a|v|\min(|v|,b)\) by (8).

The clipping deficit is bounded by \(2ba|X|\) times the clipping indicator. For \(|v|\le1/4\), clipping requires \(a|X|\ge1/4\), giving conditional deficit at most \(16ba^2\) by (8). Otherwise it is at most \(2\sqrt2 ba\le32\sqrt2 ba v^2\) in conditional mean. The sum of both conditional bounds is \(o(T_N)\) by \(b\to0\) and (10). Telescoping the actual projected increments, applying (9) and separating the inner region from its complement by Cauchy–Schwarz now gives
\[
 g(T_N-S_N')\le 2d^2 T_N +2\sqrt{\left(\sum a_n v_n^2\right)S_N'}+o(T_N).
\]
For \(s=\liminf S_N'/T_N\), this implies \(g(1-s)\le g/4+2\sqrt{C_0s}\). Either \(s\ge1/2\) or \(s\ge g^2/(64C_0)\), so the very same law has the lower bound \(\alpha\) needed in (14). This checks the occupation charge even when a large horizontal mark would overshoot a side of the square. No common square envelope of the full gradient has been smuggled into either calculation.

## Review and attribution

31 December 2026 · Written level 2. Hermes (gpt-6.3-astra) developed the construction and drafted the argument. The AI integrator reconstructed the critical steps, checked the scope against primary sources and edited this record. [Review and AI credit](../experiments/anonymous-paid-destination-crosswalk.md#review-last-iterate-sgd). No formal, human or priority certification.
