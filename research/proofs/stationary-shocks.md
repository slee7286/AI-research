# Stationary mean gradients do not preclude recurrent IID shocks

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/a2f3f5dd3fbd60cbf45ebc6d79305ea82ed96531/research/experiments/anonymous-paid-separation-reconstruction.md) · [Review](../experiments/anonymous-paid-separation-reconstruction.md#review-last-iterate-sgd) · Written level 2 for the scoped implications only. Hermes gpt-6.3-astra constructed the stationary losses and supplied two return calculations. The AI integrator independently rebuilt the critical steps, compared primary texts and edited the proof record. Human review pending.

On the exact deterministic A.4 pair there exists one fixed law of globally convex \(C^\infty\) losses on \(\mathbb R^2\), chosen before any draws, with the following properties. Let \(D=[0,1]^2\), \(x_1=(1,0)\), \(x_{n+1}=\Pi_D(x_n-a_n\nabla\ell_{W_n}(x_n))\) in the Euclidean norm, and \(W_n\) be IID from this law. The losses are integrable at every point. Their mean \(f\) is globally convex, \(\operatorname{Lip}(f)\le17/32\), \(\operatorname{Lip}(\nabla f)\le25/32\), and \(\nabla f=\mathbb E\nabla\ell_W\) globally. On all of D the raw second moment is at most \(1177/2048<2\) and the squared norms are uniformly integrable. There is no common square-integrable gradient envelope. The unique constrained minimizer is \(x^*=(1/2,0)\), with \(\nabla f(x^*)=0\) but \(\|\nabla\ell_W(x^*)\|=1/16\) almost surely. In particular this is not interpolation.

Write \(x_n=(t_n,y_n)\) and \(\Delta_n=f(x_n)-f(x^*)\). In fact
\[
 \Pr\{y_{n+1}=1,\ \Delta_{n+1}\ge 1/16\ \text{infinitely often}\}=1,
 \qquad \Pr\{\limsup_n \Delta_n/B_n=+\infty\}=1.
\]
The law uses the given deterministic pair to set spatial scales; the sampled functions have no time, step or history argument. The actual replies need not be IID. This answers the existence alternative only, not a lower bound for all schedules.

1. Why the profile matters. Start with integers \(p=c=1\); put \(q=p4^c,\ p'=q4^q\), take \(L_n=c\) on \([p,q)\), \(L_n=cn/q\) on \([q,p')\), and restart with \((p',c4^q)\). Use exactly
\[
 B_n=(L_n/n)^{1/4},\quad a_n=B_n/\sqrt n,\quad A_n=\sum_{k<n}a_k.
\]
The values at the joins agree with the preceding formulas extended to the endpoints. \(L_n\) is nondecreasing, \(L_n/n\) is nonincreasing and drops by a factor \(4^c\) each cycle. Thus \(1\ge B_n\downarrow0\), \(a_n\) is nonincreasing, \(n^{-3/4}\le a_n\le n^{-1/2}\), and \(A_n\to\infty\). On \([q,p')\), \(B_n=b=(c/q)^{1/4}\) and \(\sum_{q\le n<p'}a_n^2\ge b^2 q\log 4=\sqrt{cq}\log 4\). In particular the raw square sum diverges.

Stationarity and global 1-smoothness imply \(0\le \Delta(x)\le\|x-x^*\|^2/2\). More locally, applying descent at \(x-\nabla f(x)\) and using global minimality gives \(\|\nabla f(x)\|\le\sqrt{2\Delta(x)}\). Applying smoothness again and using projection yields \(\sqrt{2\Delta_{n+1}}\le\sqrt{2\Delta_n}+a_n\|G_n\|\), where \(G_n\) is the raw reply. A jump of order \(B_n\) from negligible gap no longer suffices; the relevant scale is at least order \(\sqrt{B_n}\). A fixed square-integrable additive innovation Z cannot even supply recurrent order-\(B_n\) jumps: \(\sum_n\Pr(\|Z\|>h\sqrt n)\le \mathbb E\|Z\|^2/h^2\) for \(h>0\). This alone says nothing about cumulative excursions.

Instead put \(N_j=2^{192j}\). In each sufficiently late cycle select the integer set
\[
 I_q=\{j:\lceil q/192\rceil\le j\le\lfloor q/128\rfloor\}.
\]
For \(j\in I_q\), \(q\le 2^q\le N_j\) and \(3N_j\le3\cdot 2^{3q/2}<q2^{2q}=p'\). Thus even the destinations in a block of calls \([N_j,3N_j)\) are in the same constant-target segment. The sets of indices are disjoint across cycles, \(|I_q|\ge q/384-1\ge q/768\) eventually, and \(b^4 j\ge c/192\). Consequently the selected indices have divergent harmonic sum and \(b j^{1/4}\to\infty\) along them since \(c\to\infty\). This is the extra price of the quadratic gap: the old argument using just \(B_n\downarrow0\) would not control the unsaturated ratio \(B_n\sqrt j\).

2. Space, amplitude and thickness. Fix \(\lambda=1/32,\ \kappa=1/8,\ \sigma=1/16\). For all integers \(j\ge j_0\) (not only the selected ones), write \(N=N_j\) and set
\[
 R_j=(8\lambda A_N)^{-1/8},\quad p_j=\frac1{jN},\quad w_j=\sqrt N\,j^{1/4},\quad
 \delta_j=N^{1/3},\quad h_j=\delta_j/w_j=N^{-1/6}j^{-1/4}.
\]
The mark probability is \(p_j\), not the cycle endpoint p. For \(m\ge n\ge2\),
\[
 (n-1)a_n\le A_n\le4na_n,\quad A_n\le2\sqrt n,\quad
 A_m/A_n\ge(m/n)^{1/4}/8,\quad A_{3n}\le5A_n.
\]
Use decreasing steps for the lower bound and \(A_{3n}-A_n\le2na_n\); for the upper bounds sum \(L_n^{1/4}k^{-3/4}\) or \(k^{-1/2}\) for \(k<n\). The ratio follows by \(L_m\ge L_n\). Thus \(R_j^{-1}=O(N^{1/16})\), \(R_j\to0\), and \(R_j/R_{j+1}\ge 2^{45/8}>16\), so \([R_j/4,4R_j]\) are disjoint. We will take \(j_0\ge4\) sufficiently large, with \(R_{j_0}<1/8\).

3. One global loss per draw. Let \(\theta\) be the cumulative integral of the normalized density proportional to \(\exp(-1/[z(1-z)])\) on \((0,1)\), zero density elsewhere. It is smooth, nondecreasing, zero up to 0 and one from 1 onward. Set \(P(z)=\int_0^z\theta(s)\,ds\), convex and nonnegative. Use smooth even cutoffs in \([0,1]\), built from rescaled rising and reflected falling copies of \(\theta\) in the absolute coordinate, constant near zero:

- \(\chi=1\) for \(|v|\le1/2\), zero for \(|v|\ge1\);
- \(u=1\) for \(1/2\le |s|\le2\), zero outside \(1/4<|s|<4\);
- \(\psi=1\) for \(1/4\le|s|\le4\), zero outside \(1/8<|s|<8\).

Define H, V and K by zero values and first derivatives at zero and
\[
 H''(v)=9\lambda v^8\chi(v),\qquad V''(y)=\kappa\chi(y/2),\qquad
 K''(s)=(1+2\|u''\|_\infty)\psi(s).
\]
These functions are convex, even and nonnegative. Globally \(|H'|\le\lambda,\ H''\le9\lambda,\ |V'|\le2\kappa,\ V''\le\kappa\), and K' is bounded with \(K=K'=0\) on \([-1/8,1/8]\). On D with \(v=t-1/2\), \(H'(v)=\lambda v^9\), \(V(y)=\kappa y^2/2\).

Take \(W=(J,U,S)\) with independent entries, \(\Pr(J=j)=p_j\) for retained j, remaining mass at 0, \(U\) uniform on \([1/2,3/2]\), and S an equiprobable sign. Set \(F_0=0\) and
\[
 s=v/R_j,\qquad z=2u(s)-w_j y/\delta_j,\qquad F_j(v,y)=\delta_j[K(s)+P(z)],
 \qquad \ell_W(t,y)=U H(v)+V(y)+\sigma S y+F_J(v,y).
\]
All functions and gradients are jointly Borel. For positive marks,
\[
 \nabla F_j=\left(\frac{\delta_j}{R_j}(K'(s)+2\theta(z)u'(s)),-w_j\theta(z)\right),
\]
\[
 \nabla^2 F_j=\operatorname{diag}\!\left(\frac{\delta_j}{R_j^2}(K''(s)+2\theta(z)u''(s)),0\right)
 +\delta_j\theta'(z)dd^\top,\qquad d=(2u'(s)/R_j,-w_j/\delta_j)^\top.
\]
Both parts are positive semidefinite everywhere since \(K''\ge2|u''|\). The rank-one term includes the mixed derivative, also below the feasible face. Each loss is globally convex and smooth with its own bounded Hessian. By evenness and convexity in v, write \(\partial_v F_j=\operatorname{sgn}(v)D_j(|v|,y)\), \(D_j\ge0\), \(D_0=0\). For a fixed finite cutoff-dependent C,
\[
 D_j\le C\delta_j/R_j,\quad D_j=0\ \text{if } |v|\le R_j/8,\quad
 \|\nabla F_j\|\le C\delta_j/R_j+w_j,\quad
 \|\nabla^2F_j\|_{\rm op}\le C(\delta_j/R_j^2+w_j^2/\delta_j).
\]
In particular the horizontal cost is not treated as localized to the bump: K' can persist beyond it.

4. Global and feasible bounds. In order, the following charges have the indicated upper bounds, dropping favorable powers of j:
\[
\begin{array}{c|ccccc}
 &p_j\delta_j/R_j &p_jw_j &p_j\delta_j/R_j^2 &p_jw_j^2/\delta_j&p_j\delta_j^2/R_j^2\\ \hline
 O(\cdot)& N^{-29/48}& N^{-1/2}& N^{-13/24}&N^{-1/3}&N^{-5/24}.
\end{array}
\]
They are summable, whereas \(p_jw_j^2=j^{-1/2}\). Choose \(j_0\) once so \(\sum p_j<1\), the radius requirement holds, and over all retained marks
\[
 \sum p_j(C\delta_j/R_j+w_j)\le1/4,\quad
 \sum p_j C(\delta_j/R_j^2+w_j^2/\delta_j)\le1/2,\quad
 \sum p_j C^2\delta_j^2/R_j^2+\sup_j p_jw_j^2\le1/4.
\]
All losses vanish at \(x^*\); the integrable global first-power gradient majorant ensures absolute integrability at every input and differentiation under the expectation. Thus the mean gradient supports f globally. Since \(\mathbb EU=1,\ \mathbb ES=0\),
\[
 \|\nabla f\|\le\lambda+2\kappa+1/4=17/32,\qquad
 \operatorname{Lip}(\nabla f)\le\max(9\lambda,\kappa)+1/2=25/32.
\]
The mean is \(H+V+\sum p_jF_j\); all terms are nonnegative and H and V have unique zeros. At \(x^*\), \(\nabla F_j=0\) for every j, so the sample gradient is \((0,\sigma S)\). Its expectation is zero; for \(S=-1\) the loss even decreases into D there. In D, \(f\ge\kappa y^2/2=y^2/16\).

For \(y\ge0\), a nonzero marked vertical derivative requires \(u(v/R_j)>0\), possible for at most one j at every location. Hence \(\sup_D\mathbb E\|\nabla F_J\|^2\le1/4\), and
\[
 \sup_D\mathbb E\|\nabla\ell_W\|^2\le2[(3\lambda/2)^2+(\kappa+\sigma)^2]+1/2=1177/2048.
\]
With the indicator \(J\ge m\) the base term gains the factor \(\Pr(J\ge m)\), and the horizontal sum and vertical supremum are restricted to \(j\ge m\); all three tend to zero. Finitely many remaining marks have uniformly bounded gradients over U, S and D. This proves uniform integrability of squared norms. Conversely at the countable tests \((1/2+R_j,0)\), mark j has normal magnitude at least \(w_j-\sigma\ge w_j/2\), so any simultaneous squared envelope has expectation at least \(\sum_j p_jw_j^2/4=\infty\). Fresh IID samples give the stated conditional bounds at the pre-draw measurable iterate for the filtration generated by earlier triples. No second moment off D is used.

5. Horizontal occupation despite perturbations. Let \(r_n=|t_n-1/2|\). Starting at \(r_1=1/2\), almost surely \(r_n>0\) at every finite n. Given the past and mark with \(r_n>0\), landing at the interior center would require one particular \(U_n\) since \(a_n\lambda v_n^9\ne0\), and projection cannot otherwise map to it. A countable union suffices. At positive radius r, uniformly in y,
\[
 D_j/r\le Z_j:=8C\delta_j/R_j^2,\qquad
 D_j/r^9\le M_j:=8^9 C\delta_j/R_j^{10},
\]
using the zero region, with both majorants zero at mark 0. Now \(p_j Z_j^2=O(N^{-1/12})\) and \(p_j M_j=O(N^{-1/24})\). Thus \(\mathbb E Z_J^2,\mathbb E M_J<\infty\). The integer-counting bound of step 1 with \(Z_J\), followed by Borel–Cantelli at thresholds \(1/m\), gives \(a_n Z_{J_n}\to0\) almost surely.

Write \(D_n^*=D_{J_n}(r_n,y_n)\), \(e_n=a_n(\lambda U_n r_n^8+D_n^*/r_n)\). Then \(0<e_n\to0\) almost surely. Eventually no crossing or horizontal clipping occurs: the update lies between the current point and the center. Thus
\[
 r_{n+1}=r_n(1-e_n),\qquad
 r_{n+1}^{-8}-r_n^{-8}=a_n(\lambda U_n+D_n^*/r_n^9)\frac{(1-e_n)^{-8}-1}{e_n}.
\]
The quotient is at least 8 and tends to 8. Since \(U_n\ge1/2\) and \(A_n\to\infty\), this gives \(r_n\to0\).

For integrable IID \(X_k\) the weighted average \(A_n^{-1}\sum_{k<n}a_kX_k\) converges almost surely to its mean: if centered prefix sums are \(S_i'=o(i)\) by the strong law, the centered numerator equals \(a_{n-1}S'_{n-1}+\sum_{i=1}^{n-2}(a_i-a_{i+1})S'_i\). Coefficients are nonnegative and replacing \(S'_i\) by i yields \(A_n\); the finite head divided by \(A_n\) vanishes. Apply this simultaneously to U and each \(M_{J_k}\mathbf1_{J_k\ge m}\). For fixed m, all smaller marks eventually have zero perturbation since \(r_n\to0\). The weighted limsup for \(D_k^*/r_k^9\) is thus at most \(\mathbb E[M_J\mathbf1_{J\ge m}]\to0\). No IID assumption is made on the evaluated perturbations. Telescoping, squeezing the quotient between 8 and \(8+o(1)\) on the tail, gives
\[
 r_n^{-8}/(8\lambda A_n)\to1\quad\text{almost surely}.
\]
Finite earlier crossings contribute only a finite starting value. By step 2, eventually on every entire \([N_j,3N_j]\), \((R_j/r_n)^8\in[1/2,10]\). Hence \(1/2<r_n/R_j<2\), so \(u=1\) for mark j and every other marked vertical derivative vanishes on D. This occupation statement holds on a single probability-one event; it is not a conditioning event for the block probabilities.

6. Noisy return from arbitrary past excursions. On \([N,3N)\) define an analytical upper process using only the signs of that block:
\[
 Y_N=1,\qquad Y_{k+1}=\Pi_{[0,1]}(b_kY_k-\sigma a_k S_k),\qquad b_k=1-\kappa a_k\in[0,1].
\]
This does not reset the algorithm. On an occupied block before its first j, these are exactly the maps applied to the actual height. They are nondecreasing and \(y_N\le1\), so \(y_k\le Y_k\) through the pre-hit state, regardless of earlier shocks, repeats or partial-layer excursions. For the auxiliary process alone, either projection endpoint only reduces the square compared to the tentative value. Independence and centering give
\[
 \mathbb E Y_{k+1}^2\le b_k^2\mathbb E Y_k^2+\sigma^2 a_k^2
 \le b_k\mathbb E Y_k^2+(1-b_k)\sigma^2 a_N/\kappa.
\]
For \(2N\le n<3N\), iteration gives
\[
 \mathbb E Y_n^2\le e^{-\kappa\sum_{k=N}^{n-1}a_k}+\sigma^2 a_N/\kappa
 \le e^{-\kappa N^{1/4}/3}+N^{-1/2}/32.
\]
Indeed the first N steps each exceed or equal \((3N)^{-3/4}\). A cumulative step sum of order \(\log(1/h_j)\) suffices to suppress the initial height; the prefix supplies much more. Uniformly for deterministic n in the second half, Markov's inequality gives \(\Pr(Y_n>h_j)=O(\sqrt j\,N^{-1/6})=o(1)\), since \(h_j^2=N^{-1/3}/\sqrt j\). This is a bound per candidate time, not a union over N times. The old deterministic subtraction to zero fails with a stationary quadratic: even noiseless contraction from positive y stays positive at finite times. The old thickness \(j^{7/4}/\sqrt N\) also gives no vanishing bound by this second-moment test with sign noise. We instead widened the layer and flattened the horizontal drift so the costs in steps 4–5 still sum.

7. Recurrence without selection bias. Let \(E_j\) be the event of exactly one occurrence of mark j in \([N,3N)\), at some \(n\in[2N,3N)\), with \(Y_n\le h_j\). For each n the mark event is independent of the auxiliary sign process. The choices of n are disjoint. For all sufficiently large j,
\[
 \Pr(E_j)=p_j(1-p_j)^{2N-1}\sum_{n=2N}^{3N-1}\Pr(Y_n\le h_j)
 \ge \tfrac12 Np_j(1-2/j)\ge1/(4j).
\]
These events use disjoint deterministic blocks of independent triples. Over \(I_q\) their probabilities sum to at least \((q/768)\,128/(4q)=1/24\) eventually. Independent Borel–Cantelli gives infinitely many selected successes almost surely. Intersect with step 5; do not condition the draws on future occupation. Step 6 then ensures the actual pre-hit height is at most \(h_j\) in every sufficiently late successful block.

8. The actual destination and both branches. At that draw \(z\ge2-w_jh_j/\delta_j=1\), so \(\theta(z)=1\). In particular for either sign
\[
 y_{n+1}=\Pi_{[0,1]}((1-\kappa a_n)y_n+a_n(w_j-\sigma S_n))
 \ge\min\{1,a_n w_j/2\}\ge\min\{1,b j^{1/4}/(2\sqrt3)\}.
\]
The lower clip is impossible here; equality at the upper clip is harmless. Horizontal projection cannot reduce the normal gap bound. As \(B_{n+1}=B_n=b\),
\[
 \frac{\Delta_{n+1}}{B_{n+1}}\ge\min\left\{\frac1{16b},\frac{b\sqrt j}{192}\right\}.
\]
Both expressions diverge along the selected indices: \(b\downarrow0\) along cycles and \(b\sqrt j\ge(c/192)^{1/4}j^{1/4}\). In fact \(b j^{1/4}\ge(c/192)^{1/4}\) eventually forces saturation, whence \(y_{n+1}=1\) and \(\Delta_{n+1}\ge1/16\). By contrast \(\Delta_n\le(4R_j^2+h_j^2)/2=o(b)\) at these pre-hit points: \(A_N\gtrsim N^{1/4}\), so \(R_j^2=O(N^{-1/16})\), and \(b^{-1}\le(192j)^{1/4}\). Thus these are genuine jumps from small gap, not pre-existing large errors attributed to a draw. This proves the claim.

## A second return estimate

Separate calculation by the same researcher, not external review. In step 6 discard just the upper projection to dominate \(Y_n\). With \(P_{s,n}=\prod_{i=s}^{n-1}b_i\) (empty product one), iteration of the positive part gives the maximum over \(N\le s\le n\) of
\[
 \mathbf1_{s=N}P_{N,n}-\sigma\sum_{i=s}^{n-1}a_i S_i P_{i+1,n}.
\]
Indeed each map multiplies all old candidates by the nonnegative \(b_i\), adds the innovation and appends zero. For each suffix the squared coefficient sum is at most
\[
 \sigma^2 a_N\sum_{i=s}^{n-1}a_iP_{i+1,n}
 =\sigma^2 a_N(1-P_{s,n})/\kappa\le\sigma^2 a_N/\kappa,
\]
since \(P^2\le P\). The independent sign moment generating function satisfies \(\cosh z\le e^{z^2/2}\); exponential Markov at the optimizing tilt bounds each noise sum exceeding \(h_j/2\) by \(\exp[-\kappa h_j^2/(8\sigma^2 a_N)]\). The starting product is at most \(e^{-\kappa N^{1/4}/3}<h_j/2\) eventually for the second half. Even a union over all suffixes and second-half times costs at most \((2N+1)^2\exp[-\kappa N^{1/6}/(8\sigma^2\sqrt j)]\), summable over j. Thus on a probability-one event the auxiliary return works for every second-half candidate eventually, independently of how the successful index is located. One could intersect this with recurrence of mark-only blocks instead. This checks the main potential selection error without the per-candidate second-moment argument.

## Scope and attribution

Ou, Paudice and Wang 2611.24151v1 §3.1, Thm 3.1(i) is a boundary example under different hypotheses; their Appendix E oracle sees steps. Smooth-population already compensates curvature but uses a nonzero normal slope. New here are the stationary noisy return and the selected plateau charge, not a lower against all learners.
