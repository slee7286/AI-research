# Smooth population risk does not exclude recurrent IID shocks

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/315c11e8a6c43f9d3249a065d3181dbbbbf0bca0/research/experiments/paid-feedback-quantifier-bridge.md) · [Integrator review](../experiments/paid-feedback-quantifier-bridge.md#review-last-iterate-sgd) · Written level 2 only for the supported claims. Hermes gpt-6.3-astra constructed compensated losses and the occupation argument. The AI integrator independently reconstructed the critical steps, compared primary texts and edited the evidence. Human verification pending. No priority claim.

Yes. Fix the exact deterministic A.4 pair first. There is one probability law of globally convex, everywhere smooth losses on the plane, fixed before the draws, for which, with fresh IID losses and their actual gradients,
\[
 D=[0,1]^2,\quad x_1=(1,0),\quad x_{n+1}=\Pi_D(x_n-a_n\nabla\ell_n(x_n)),\qquad
 \Pr\left(\limsup_{n\to\infty}\frac{f(x_n)-\min_D f}{B_n}=+\infty\right)=1.
\]
Here projection and norms are Euclidean. The losses are integrable at each input, their expectation f is globally convex and 1-Lipschitz, its gradient is globally 1-Lipschitz and equals the globally supporting expected gradient. The raw gradient second moment is at most two everywhere on D and the squares are uniformly integrable there. No common square-integrable envelope exists. This is the registered existence alternative, for this pair only.

The old gates are too thin. Instead, pay for each broad horizontal gate with convex curvature in that same rare sample. A flat horizontal potential makes the distance to an interior horizontal coordinate predictable to relative error tending to zero. The sample perturbations need not vanish at the queries. A block with a clean first half clears any remaining vertical displacement before a shock.

## Derivation and primary comparisons

Source line numbers and local edition names in this edited researcher derivation refer to the registered packet, not to later drafts.

1. Pair and failed direct transfer. Start p=c=1, set q=p4^c and p'=q4^q. Use L_n=c on [p,q) and cn/q on [q,p'), then restart at (p',c4^q). Take
\[
 B_n=(L_n/n)^{1/4},\qquad a_n=B_n/\sqrt n=L_n^{1/4}n^{-3/4},\qquad A_n=\sum_{k<n}a_k.
\]
As in research/proofs/iid-selection.md:21 and enveloped-accumulation.md:18–29, L is nondecreasing, L_n/n decreases or stays constant including the joins (c4^q/p'=c/q), and it falls by a factor 4^c per cycle. Thus B_n decreases weakly to zero, a_n is nonincreasing, \(n^{-3/4}\le a_n\le n^{-1/2}\), and \(A_n\to\infty\). These sequences will not be changed.

For the previous witness only, use the notation of research/proofs/smooth-shocks.md:15–25,35–55,59–68. At \(t=s_{2N}\), increasing y from 0 to \(\delta_j/w_j\) raises the mean vertical derivative by \(p_jw_j\): no other gate contributes on that segment. The slope-change/thickness ratio is
\[
 \frac{p_jw_j^2}{\delta_j}=\frac{1}{4\sqrt j\,\delta_j}\ge \frac{4\|u'_j\|_\infty}{\sqrt j}\longrightarrow\infty,
\]
since a unit transition fits inside \(s_{2N-1}-s_{2N}\le 1/(2\sqrt{2N-1})\), with \(N=4^{j-1}\). This refutes that transfer, not the conjecture. A fixed additive finite-variance shock also fails the single-jump test at \(a_n/B_n=1/\sqrt n\) (iid-selection.md:13–21). Neither argument controls accumulation for arbitrary moving queries. In particular uniform integrability cannot be substituted for the common envelope in enveloped-accumulation.md:22–46.

2. New spatial scales. In the rest of the proof let \(\lambda=1/16\). For integers j starting at a sufficiently large fixed \(j_0\ge4\), define
\[
 N_j=2^{96j},\quad R_j=(4\lambda A_{N_j})^{-1/4},\quad
 p_j=\frac1{jN_j},\quad w_j=\sqrt{N_j}\,j^{1/4},\quad \delta_j=j^2.
\]
These are constants of the losses and law, not time arguments. For \(m\ge n\ge2\),
\[
 (n-1)a_n\le A_n\le 4na_n,\qquad A_n\le 2\sqrt n,\qquad
 \frac{A_m}{A_n}\ge\frac18(m/n)^{1/4},\qquad A_{3n}\le5 A_n.
\]
Indeed use monotonicity of a for the lower bound and \(A_{3n}-A_n\le2na_n\); use \(L_k\le L_n\) and the integral bound on \(\sum_{k<n} k^{-3/4}\) for the first upper bound, and \(a_k\le k^{-1/2}\) for the second. The ratio follows from \(L_m\ge L_n\). In particular \(R_j^{-1}=O(N_j^{1/8})\), and \(R_{j+1}<R_j/16\) since \(2^{24}/8>16^4\). Thus the closed radial intervals \([R_j/4,4R_j]\) are disjoint. Take \(R_{j_0}<1/8\). No regularity of a plateau's location was assumed.

3. A globally convex loss for each draw. Write \(x=(t,y),\ v=t-1/2,\ r=|v|\). Use the smooth nondecreasing step \(\theta\) from smooth-shocks.md:27 (integrate the normalized density proportional to \(\exp[-1/(z(1-z))]\) on (0,1), zero elsewhere). It is zero up to 0 and one from 1 on. Let \(P(z)=\int_0^z\theta(b)\,db\). Use smooth even cutoffs taking values in [0,1]:

- \(\chi=1\) on \(|v|\le1/2\), zero for \(|v|\ge1\);
- \(u=1\) on \(1/2\le |s|\le2\), zero outside \(1/4<|s|<4\);
- \(\psi=1\) on \(1/4\le |s|\le4\), zero outside \(1/8<|s|<8\).

Use rescaled copies of \(\theta\) on each increasing transition in absolute value and its reflected copy on each decreasing transition, constant elsewhere. Define H and K by zero value and first derivative at zero and
\[
 H''(v)=5\lambda v^4\chi(v),\qquad K''(s)=(1+\|u''\|_\infty)\psi(s).
\]
Thus \(H'(v)=\lambda v^5\) on the feasible horizontal range, \(|H'|\le\lambda,\ 0\le H''\le5\lambda\) globally, \(K''\ge|u''|\), K' is bounded, and K vanishes for \(|s|\le1/8\).

Draw J with masses \(p_j\) for \(j\ge j_0\), all remaining mass at 0. Independently draw U uniform on [1/2,3/2]. The pair is a single IID sample label, including U as a coefficient of the sampled function. Set \(F_0=0\) and
\[
 F_j(v,y)=\delta_j\left[K(s)+P(z)\right],\qquad s=v/R_j,\quad z=u(s)-w_jy/\delta_j,
 \qquad \ell_{J,U}(t,y)=U H(v)+y/2+F_J(v,y).
\]
The functions and gradients are jointly Borel. For positive j,
\[
 \nabla F_j=\left(\frac{\delta_j}{R_j}[K'(s)+\theta(z)u'(s)],-w_j\theta(z)\right),
\]
\[
 \nabla^2 F_j=\operatorname{diag}\left(\frac{\delta_j}{R_j^2}[K''(s)+\theta(z)u''(s)],0\right)
 +\delta_j\theta'(z)dd^\top,\qquad d=(u'(s)/R_j,-w_j/\delta_j)^\top.
\]
Both terms are positive semidefinite on the whole plane. In particular the extra horizontal derivative points outwards (the update points inwards): by evenness and convexity in v it is \(\operatorname{sgn}(v)D_j(r,y)\) with \(D_j\ge0\). Set \(D_0=0\). For an absolute finite C depending only on the chosen cutoffs, enlarged to cover all bounds below,
\[
 D_j\le C\delta_j/R_j,\quad D_j=0\text{ if }r\le R_j/8,\quad
 \|\nabla F_j\|\le C\delta_j/R_j+w_j,\quad
 \|\nabla^2F_j\|_{\rm op}\le C(\delta_j/R_j^2+w_j^2/\delta_j).
\]
The horizontal term need not vanish to the right of a gate. Its full cost is included below.

4. Population curvature, support, moment and tails. At a plateau the mean normal slope rises by \(p_jw_j\) across thickness \(\delta_j/w_j=j^{7/4}/\sqrt{N_j}\). Its ratio is now \(p_jw_j^2/\delta_j=j^{-5/2}\), summable even if many transitions coexist below the face. In contrast \(p_jw_j^2=j^{-1/2}\) and \(N_jp_j=1/j\). For \(N=N_j\), the other charges satisfy
\[
 p_j\delta_j/R_j=O(jN^{-7/8}),\quad p_jw_j=j^{-3/4}N^{-1/2},\quad
 p_j\delta_j/R_j^2=O(jN^{-3/4}),\quad p_j\delta_j^2/R_j^2=O(j^3 N^{-3/4}).
\]
All these series converge. Fix \(j_0\) large enough, once, for \(\sum p_j<1\), the radius condition in step 2 and
\[
 \sum p_j(C\delta_j/R_j+w_j)\le1/4,\qquad
 \sum p_j C(\delta_j/R_j^2+w_j^2/\delta_j)\le1/2,\qquad
 \sum p_j C^2\delta_j^2/R_j^2+\sup_{j\ge j_0}p_jw_j^2\le1/4.
\]
All sums here run over the retained positive marks. Every loss vanishes at \((1/2,0)\); the integrable global gradient majorant from the first bound and the bounded base gives absolute integrability at every point and differentiation under expectation. Convexity gives global support. With \(\mathbb EU=1\),
\[
 \|\nabla f\|\le\sqrt{\lambda^2+1/4}+1/4<1,\qquad
 \operatorname{Lip}(\nabla f)\le 5\lambda+1/2=13/16.
\]
In particular this estimate covers the accumulation line \(v=0\) and the entire infeasible half-plane. On D, \(f\ge y/2\) since H, K, P are nonnegative; its minimum is zero at \((1/2,0)\).

For \(y\ge0\), the normal perturbation is zero unless \(u(v/R_j)>0\), hence at most one mark contributes to that component at any feasible point. The last bound on \(j_0\) gives \(\sup_D\mathbb E\|\nabla F_J\|^2\le1/4\). The full raw second moment is at most
\[
 2[(3\lambda/2)^2+1/4]+2(1/4)=521/512<2.
\]
Restricting the same estimate to \(J\ge m\) multiplies the base term by \(\Pr(J\ge m)\) and replaces the horizontal sum and normal supremum by their tails, all tending to zero. The remaining finitely many labels J have bounded gradients uniformly in U. This proves uniform integrability of squared norms. Conversely test the countable points \((1/2+R_j,0)\): on label j the normal magnitude is \(w_j-1/2\), so any common squared envelope costs at least \(\sum p_j(w_j-1/2)^2=\infty\). Nor is there a common sample gradient Lipschitz constant: the plateau normal quotient is \(w_j^2/\delta_j\) for sample j. Fresh IID labels give the mean, moment and tail assertions conditionally on the past at the actual query. No square moment outside D is needed.

5. Horizontal drift and occupation. Write \(v_n=t_n-1/2,\ r_n=|v_n|\). Almost surely \(r_n>0\) for all n: given the past and J_n with \(v_n\ne0\), a tentative horizontal coordinate exactly 1/2 requires at most one U_n since \(a_n\lambda v_n^5\ne0\). Projection can map only that input to 1/2. Induct from \(r_1=1/2\). This interior center matters: a large early horizontal update could otherwise project onto an absorbing endpoint.

For positive j set \(Z_j=8C\delta_j/R_j^2\) and \(M_j=8^5 C\delta_j/R_j^6\), both zero at j=0. At any positive r, including for arbitrary y,
\[
 0\le D_j/r\le Z_j,\qquad 0\le D_j/r^5\le M_j,
\]
because nonzero perturbations require \(r>R_j/8\). Crucially
\[
 p_j Z_j^2=O(j^3N_j^{-1/2}),\qquad p_jM_j=O(jN_j^{-1/4}).
\]
Thus \(\mathbb E Z_J^2<\infty\) and \(\mathbb E M_J<\infty\). For any \(h>0\), \(\sum_n\Pr(Z_{J_n}>h\sqrt n)\le\mathbb E Z_J^2/h^2\), by counting integers under a fixed squared draw. Borel–Cantelli at countably many h gives \(a_n Z_{J_n}\to0\) a.s. This uses domination only for the relative horizontal change, not the full gradient.

Let \(D_n^*=D_{J_n}(r_n,y_n)\) and \(e_n=a_n(\lambda U_n r_n^4+D_n^*/r_n)\). We have \(0<e_n\to0\) almost surely. Eventually the horizontal step stays between its current position and the center, with no projection or crossing, so
\[
 r_{n+1}=r_n(1-e_n),\qquad
 r_{n+1}^{-4}-r_n^{-4}=a_n(\lambda U_n+D_n^*/r_n^5)\frac{(1-e_n)^{-4}-1}{e_n}.
\]
The quotient is at least 4 and tends to 4. Hence \(r_n\to0\) since \(U_n\ge1/2\) and \(A_n\to\infty\).

For any fixed integrable IID sequence \(X_k\), \(A_n^{-1}\sum_{k<n}a_kX_k\to\mathbb E X_1\) a.s.: apply summation by parts to the centered prefix sums \(S_i=o(i)\) from the strong law. The weighted sum is \(a_{n-1}S_{n-1}+\sum_{i=1}^{n-2}(a_i-a_{i+1})S_i\); the coefficients are nonnegative and replacing \(S_i\) by i gives \(A_n\). Use this on U and simultaneously on \(M_{J_k}\mathbf1_{J_k\ge m}\) for each integer m. For any fixed m all smaller marked perturbations eventually vanish since \(r_n\to0\). Thus the limsup of the weighted average of \(D_k^*/r_k^5\) is at most \(\mathbb E[M_J\mathbf1_{J\ge m}]\), tending to zero. This does not treat the query-dependent errors as IID. Telescoping the preceding display, using nonnegativity and the limiting quotient on the tail, gives
\[
 \frac{r_n^{-4}}{4\lambda A_n}\longrightarrow 1\quad\text{a.s.}
\]
Finite initial overshoots contribute only a finite path-dependent initial value. For all sufficiently late j and every \(N_j\le n\le3N_j\), \((R_j/r_n)^4\) therefore lies between \(1/2\) and 10 by step 2. In particular \(1/2<r_n/R_j<2\). All those queries are on the j plateau, on either side of the center, whatever the vertical history. This is the required occupation assertion, not an assumption of a deterministic horizontal path.

6. Accumulation, recurrence and output. For each \(N=N_j\), take the event of exactly one j among the draws on \([N,3N)\), occurring in \([2N,3N)\). These events depend on disjoint deterministic blocks and are independent, with probabilities
\[
 Np_j(1-p_j)^{2N-1}\ge j^{-1}(1-2/j)\ge 1/(2j).
\]
They recur a.s. Intersect this probability-one event with step 5, without conditioning the draws on future occupation. In every sufficiently late successful block, only j can change the normal derivative on D; before its draw all vertical steps therefore subtract \(a_n/2\) down to zero. The prefix alone subtracts at least \(N(2N)^{-3/4}/2=(N/128)^{1/4}\), eventually more than the full feasible height. Thus no earlier accumulation or partial traversal of a normal layer can spoil the hit. At the unique matching n, \(y_n=0,\ u=1,\ \theta(z)=1\), and
\[
 y_{n+1}=\min\{1,a_n(w_j-1/2)\},\qquad
 \frac{f(x_{n+1})-\min_D f}{B_{n+1}}
 \ge\frac12\min\left\{\frac1{B_n},\frac{w_j-1/2}{\sqrt n}\right\}
 \ge\frac12\min\left\{\frac1{B_n},\frac{j^{1/4}}{2\sqrt3}\right\}.
\]
Here \(n<3N\) and \(B_{n+1}\le B_n\), including at joins. Both alternatives diverge. No independence of hits, absence of clipping, or general upper bound against accumulation was used. This completes the witness.

7. Primary comparison and search record. Checked the local data/sources/arxiv-2611.24151v1.pdf, Ou, Paudice and Wang, “Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD,” https://arxiv.org/abs/2611.24151v1, 18 Nov 2026, 425955 bytes, SHA256 5993026255fe6d8140f9cd9419d2d12b8ba31a395fc5cc46aa30d61aa002b104 (registration:77). First pass: document extraction lines 1–17, 35–106, 110–199, 201–219, 918–958. Second pass: PDF page text via pdftotext -layout pp. 1, 3–6, 7–10, 35–36, plus pdfinfo and sha256sum. The page-1 font warning did not obscure the version. The layout pass resolves the square root in the innovation and the rate exponents.

- §2 pp. 3–5, (2.1), Definitions 2.1–2.2 and ensuing paragraph; §3 Assumptions 3–5 and Theorem 3.1(i) p. 5: smooth population, conditionally unbiased oracle with abc moment, no stationary optimum required in (i). One example on [0,1] × [−2,2] for all finite nonnegative predictable steps and all p>0, with infinite limsup at \(k^{-1/4}\log(e+k)^{-p}\) a.s. per policy. §3.1 pp. 7–10 uses start (0,2), linear feasible boundary gap, fixed finite-variance additive normal innovation \(\zeta=(\Xi/2)\sqrt{Y_b}\) and continuous horizontal multiplier. Its feasible replies are bounded by a constant plus \(|\zeta|\). Divergence at that smaller denominator does not give divergence at A.4. Theorem 3.2(i) p. 6 gives an upper guarantee for a chosen stepsize sequence, not every prescribed pair.
- Thm 4.1 p. 10 and Appendix E (E.3)–(E.7), pp. 35–36: nonsmooth objective and conditional step-dependent thresholds, explicitly not an assertion of IID losses. Credit the linear boundary shock and the continuous-coefficient avoidance of exact zero (§3.1 pp. 8–9 and Lemma E.1 proof p. 36). Neither source gives the moving gates or the occupation estimate here. Conversely this witness treats only A.4, not their policy quantifiers. No conditional-to-IID or feedback transfer. The gate primitive and cleared height argument adapt smooth-shocks.md:27–55,70–84, the thinning idea uniform-shocks.md:19–25, and the horizontal tail count enveloped-accumulation.md:22–29. The latter file's proximal accumulation theorem is not invoked.

## Additional checks on the derivation

These are separate calculations by the same researcher, not external review.

1. Without differentiating any infinite sum, write \(P(z)=\sup_b[P(b)+\theta(b)(z-b)]\). For a fixed b the horizontal part of the resulting supporting expression is \(K+\theta(b)u\), convex by \(K''\ge|u''|\); the y part is affine. The supremum is convex even for y<0. For two inputs use \(|\Delta\theta|\le\|\theta'\|_\infty(\|u'\|_\infty |\Delta v|/R_j+w_j|\Delta y|/\delta_j)\). The two derivative differences are bounded componentwise by a constant times the matrix with diagonal \(\delta_j/R_j^2,w_j^2/\delta_j\) and both off-diagonals \(w_j/R_j\), applied to the absolute coordinate differences. The off-diagonal is the geometric mean of the diagonal entries, so the trace controls the norm. This recovers global summable curvature directly, without relying on disjointness below the face or suppressing the mixed term.

## Integrator check and boundary

I separated curvature from amplitude: the marked normal Hessian charge is j^(−5/2) after averaging, while feasible squared normal height costs j^(−1/2) on disjoint supports. Horizontal compensation persists outside the support and must be summed. Including it gives population gradient Lipschitz constant at most 13/16 and raw second moment at most 521/512 on the square. The continuous multiplier avoids the exact center. Summation by parts for the nonincreasing deterministic weights applies to each IID majorant tail, not to the position-dependent perturbations; deleting any finite head then gives the radial equivalent. Disjoint deterministic blocks have clean-hit probabilities at least 1/(2j). Intersect recurrence with eventual occupation instead of conditioning on it. Prefix clearing uses the nonzero boundary drift. Both the clipped and unclipped normalized lower bounds diverge.

Fixed deterministic pair, nonstationary constrained minimum, unbounded sample smoothness constants. No feedback or common envelope conclusion.

A nonsummable compensation charge, positive absorption probability, missed plateau or bounded clipped ratio would invalidate the witness.
