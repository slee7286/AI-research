# Entry and confinement for a unique central optimum

The registered obstruction fails. In fact, for **every** fixed admissible IID law separately,
\[
 \mathbb P\left\{\lim_{n\to\infty}\frac{f(x_n)-f(z)}{B_n}=0,\quad x_n\longrightarrow z\right\}=1,
 \qquad z=(1/2,1/2).
\]
This is the universal finite-limsup alternative, strengthened to little-o. The actual path eventually stays away from the entire boundary. No simultaneous event over laws is claimed.

Fix exactly A.4 below, then the law, then draw the samples. On \(D=[0,1]^2\), \(x_1=(1,0)\), \(G_k=G(x_k,W_k)=\nabla\ell_{W_k}(x_k)\), \(x_{k+1}=\Pi_D(x_k-a_kG_k)\) in Euclidean norm. The \(W_k\) are IID; the replies generally are not. The globally smooth convex sample losses on the plane are integrable at every input, with jointly measurable gradients. Their mean \(f\) and its gradient have global Lipschitz constants at most one; \(z\) is the unique constrained minimizer. At every feasible query the raw second moment is at most two and the squared norms are uniformly integrable over queries. The proof does not need the latter UI assumption. It covers laws **lacking** a simultaneous square-integrable gradient envelope on D. No common sample smoothness, moment off D, interpolation, curvature lower bound or rate of growth away from the optimum is assumed.

31 December 2026 · Source 932d6537969c1cf7dfc1d30dacbdd61e2c774565 · paid-endpoint-redundancy-audit:d83ff7f9ab9220a3d634b310ee2154c40965ded23ba68ab6fc46a8b8ec49be93 · research/experiments/paid-endpoint-redundancy-audit.md:143–149. Only this venue-free arm and this deterministic pair. No feedback result used or counted.

The key is to find a small-gap iterate in **each** late dyadic block without local assumptions, then bound the total rise from there up to and including a possible first exit. The entry estimate uses a different normalization from the exit estimate.

1. **Clock and oracle.** Start at integers \(p=c=1\), set \(q=p4^c,\ p'=q4^q\), take \(L_n=c\) on \([p,q)\) and \(L_n=cn/q\) on \([q,p')\), and repeat with \((p',c4^q)\). Use \(B_n=(L_n/n)^{1/4}\), \(a_n=B_n/\sqrt n\). At the joins the extended formulas agree. Thus \(L_n\uparrow\infty\), while \(L_n/n\) never increases and drops by a factor \(4^c\) per cycle, so \(1\ge B_n\downarrow0\). Each first stretch contributes at least \(\log 4\) to \(\sum 1/(nL_n)\), each second stretch at least \(\sqrt{cq}\log4\) to \(\sum a_n^2\), by integration. See research/proofs/iid-selection.md:21 and stationary-shocks.md:14–20.

   For dyadic \(N\), write \(b=B_N\), \(r_k=a_k/b\), \(S=b^2\sqrt N=\sqrt{L_N}\to\infty\). Even across joins,
   \[
   b/\sqrt2\le B_k\le b,\qquad (8N)^{-1/2}\le r_k\le N^{-1/2}\quad(N\le k\le4N).
   \tag{1}
   \]
   Indeed \((B_k/b)^4\ge N/k\). Write \(\Delta(x)=f(x)-f(z),\ \Delta_k=\Delta(x_k)\), \(g_k=\nabla f(x_k)\), and \(E_k\) for conditioning on the draws strictly before k. At each fixed feasible x the sample support inequality integrates against every fixed comparison point in the plane; the raw bound gives integrability of the supporting vector. Thus \(\mathbb E G(x,W)\in\partial f(x)=\{\nabla f(x)\}\), including at the faces. Fresh draws and measurability give \(E_kG_k=g_k\), \(\|g_k\|\le1\), \(E_k\|G_k\|^2\le2\). This uses neither differentiation under an unproved envelope nor IID replies.

2. **Simultaneous interior bound.** Let \(K=[1/4,3/4]^2\), \(V=\{0,1\}^2\). Fix one convex sample and any \(x\in K\); choose the vertex v coordinatewise in the sign direction of \(G(x,W)\), ties arbitrary. Monotonicity of that same sample's gradient gives
   \[
   \tfrac14\|G(x,W)\|_1\le\langle G(x,W),v-x\rangle
   \le\langle G(v,W),v-x\rangle\le\sqrt2\max_{w\in V}\|G(w,W)\|.
   \]
   Consequently \(H(W)=4\sqrt2\max_{w\in V}\|G(w,W)\|\) dominates **all** gradients on K simultaneously and \(M=\mathbb E H^2\le256\) by bounding the maximum square by the sum. The vertex may depend on the sample; no independence from that choice is needed. The argument is pointwise for each smooth convex sample, not an uncountable intersection of probability-one events. It gives no such estimate on D. Write \(H_k=H(W_k)\). For every \(d>0\), \(\sum_k\Pr(H_k\ge d\sqrt k)=\mathbb E\lfloor H^2/d^2\rfloor\). Borel–Cantelli at \(d=1/j\) and the IID strong law for \(H_k^2\) imply, almost surely,
   \[
   \max_{N\le k<4N} H_k/\sqrt N=o(1),\qquad \sum_{N\le k<4N}H_k^2=O(N).
   \tag{2}
   \]
   In the first assertion use \(\sqrt{k/N}\le2\). These are statements about marks regardless of where the path is.

3. **Global entry, even after boundary visits.** On \(J=[N,2N)\), expand the projected square against z using nonexpansiveness and convexity. Pathwise,
   \[
   \sum_J a_k\Delta_k\le\tfrac12\|x_N-z\|^2+U_N+Q_N,\quad
   U_N=\sum_J a_k\langle g_k-G_k,x_k-z\rangle,\quad Q_N=\tfrac12\sum_J a_k^2\|G_k\|^2.
   \tag{3}
   \]
   The first term is at most one. Orthogonality of the martingale differences, diameter \(\sqrt2\), and \(E_k\|G_k-g_k\|^2\le2\) give \(\mathbb E U_N^2\le4b^2\); \(\mathbb E Q_N\le b^2\). For any fixed \(e>0\),
   \[
   \Pr(|U_N|>eS)\le\frac{4}{e^2\sqrt{NL_N}},\qquad
   \Pr(Q_N>eS)\le\frac{1}{e\sqrt N}.
   \]
   Both sum over dyadic N, independently of the plateau lengths. Intersect over \(e=1/j\). Since \(1/S\to0\), (3) is \(o(S)\) as an upper bound. By (1), \(b\sum_J a_k\ge S/\sqrt8\). Hence the index \(s=s_N\) of the first minimum of the gap over J satisfies
   \[
   \Delta_s/b\le\sqrt8\,\sum_J a_k\Delta_k/S=o(1)\quad\text{a.s.}
   \tag{4}
   \]
   This is an analysis index, not a new output or a stopping time. By continuity, compactness and uniqueness, \(m=\min_{D\setminus\operatorname{int}K}\Delta>0\). Eventually \(x_s\in\operatorname{int}K\). No envelope was used in (3)–(4); in particular nothing requires entry before a deterministic deadline common to all instances.

4. **A bound on cumulative noise with a pre-draw mask.** On \([N,4N)\) put \(I_k=\mathbf1_{\{x_k\in K\}}\), \(Y_k=I_kG_k\), \(u_k=I_kg_k\). Then \(E_kY_k=u_k,\ \|u_k\|\le1,\ \|Y_k\|\le H_k\) everywhere, even during visits outside K. Only the analysis is masked. We prove almost surely, uniformly over integer \(N\le l\le t\le4N\),
   \[
   \sum_{k=l}^{t-1} r_k\langle u_k-Y_k,u_k\rangle
   \le \tfrac12\sum_{k=l}^{t-1}r_k\|u_k\|^2+o(1).
   \tag{5}
   \]
   This localizes the compensated-window method in research/proofs/enveloped-accumulation.md:48–76, not its global conclusion.

   Fix \(\eta>0, A=4/\eta,h=1/(8A),\theta=A\log N\). Set \(C_k=\{H_k\le h\sqrt N\}\), \(T_k=Y_k\mathbf1_{C_k}\), \(X_k=r_k\langle E_kT_k-T_k,u_k\rangle\). Then \(E_k X_k=0,\ |X_k|\le2h,\ E_kX_k^2\le2r_k^2\|u_k\|^2\). Taylor's inequality \(e^v\le1+v+v^2e^{|v|}/2\) gives
   \[
   \log E_k e^{\theta X_k}\le\theta^2 N^{1/4}r_k^2\|u_k\|^2
   \le(\theta/2)r_k\|u_k\|^2
   \]
   eventually since \(\theta N^{-1/4}\to0\). Iteration for each deterministic interval and exponential Markov bound the probability of any interval with \(\sum (X_k-r_k\|u_k\|^2/2)>\eta\) by \((3N+1)^2N^{-4}\), summable over dyadic N. By (2) eventually all its \(C_k\) hold. The **conditional means** still differ:
   \[
   \|u_k-E_kT_k\|\le\mathbb E[H\mathbf1_{H>h\sqrt N}]
   \le\frac{\mathbb E[H^2\mathbf1_{H>h\sqrt N}]}{h\sqrt N}=o(N^{-1/2}).
   \]
   Here \(W_k\) is independent of the pre-draw history. The total bias is \(o(1)\) since \(\sum_{[N,4N)}r_k\le3\sqrt N\). Borel–Cantelli and intersection over \(\eta=1/j\) prove (5) before selecting any random interval. No exponential moment or algorithmic truncation is imposed.

5. **First exit and every destination.** For all late blocks, every update whose **source** is in K has length before projection at most \(bH_k/\sqrt N=o(b)<1/4\) by (2). Thus projection on D is inactive on that update, even if the destination were outside K. Smoothness yields
   \[
   \Delta_{k+1}-\Delta_k\le -a_k\|g_k\|^2+a_k\langle g_k-G_k,g_k\rangle+\tfrac12a_k^2\|G_k\|^2.
   \]
   For any interval \([l,t)\subset[N,4N)\) with all sources in K, divide the sum by b and use (5):
   \[
   (\Delta_t-\Delta_l)/b\le-\tfrac12\sum_{[l,t)}r_k\|g_k\|^2+o(1)+\frac{b}{2N}\sum_{[N,4N)}H_k^2\le o(1).
   \tag{6}
   \]
   The last cost is \(O(b)\) even on the whole block. This is what rules out cumulative excursions; small individual jumps would not suffice.

   On the intersection of the preceding full-probability events take s from (4). If \(t\in(s,4N]\) is the first destination outside \(\operatorname{int}K\), all sources from s through \(t-1\) are in K. Thus (6) includes the offending edge and implies \(m\le\Delta_t\le\Delta_s+o(b)=o(b)\), impossible eventually. So (6) applies from s to **every** \(2N\le t\le4N\). It gives \(\max_{2N\le t\le4N}\Delta_t/B_t=o(1)\) by (1). These ranges overlap and cover the tail, including endpoints straddling any join. Hence there cannot be rare later returns to the boundary between blocks. Compactness and the positive minimum of the gap outside each fixed ball about z now give \(x_n\to z\). No quantitative error bound relating distance to gap was used.

**Controls and attempts to defeat the conclusion.** The stationary example in research/proofs/stationary-shocks.md:5–18,94–98,120–152 and research/experiments/anonymous-paid-separation-reconstruction.md:291–309 has minimizer \((1/2,0)\), nonzero sample noise there and recurrent height one. The older smooth gates (smooth-shocks.md:45–84) exploit one-sided feasible supports; iid-selection.md:23–45 uses a kink. Translating the stationary gates by replacing y with \(y-1/2\) fails already at \((1/2,0)\): the argument of \(\theta\) is \(w_j/(2\delta_j)\to\infty\) there, so infinitely many marks give a vertical magnitude at least \(w_j/2\), costing \(\sum p_jw_j^2/4=\infty\). That failure is not the proof.

The no-envelope control is nonempty. Instead of moving any gate, subtract \(y/16\) from every stationary sample (same note :28–38,40–72,74–98). On D the mean, up to a constant, is \(H_{\rm base}(t-1/2)+(y-1/2)^2/16+\sum p_jF_j(t-1/2,y)\) in that note's notation. The marked terms are nonnegative and vanish at the center, and the first two terms have exactly the required joint zero. The tilt preserves smooth convex samples, integrability and the gradient Lipschitz bound \(25/32\); population Lipschitz is at most \(19/32\). The squared norm is bounded by twice the old one plus \(2/16^2\), preserving UI and giving raw bound \(1185/1024<2\). An envelope for the tilted gradients plus \(1/16\) would dominate the old gradients, a contradiction. Thus even the same rare face marks can remain present; the path loses access to them. The universal proof does not depend on this illustration.

## Scope and independent audit · 31 December 2026

Written proof, maturity 2. Internal locators refer to revision `932d6537969c1cf7dfc1d30dacbdd61e2c774565`. [Registered question, checks and credit](../experiments/paid-endpoint-redundancy-audit.md#review-last-iterate-sgd).

Stationary-shocks lines 5–18 and 94–152 use the face; enveloped-accumulation lines 48–76 uses global domination. Ou, Paudice and Wang 2611.24151v1 Thms 3.1–2 and App D.6 use different schedules or hypotheses. The new inference is repeated global entry coupled to local first-exit control, not a general IID frontier.

For every sample apply gradient monotonicity toward a vertex chosen by the gradient signs. The interior margin converts this into a single random bound using four vertex norms. Globally the entry denominator is b squared times sqrt N, namely sqrt L_N, diverging even through plateaus. The variance ratio is at most 4/sqrt(N L_N) and the quadratic ratio at most 1/sqrt N. I checked the clock joins by cancelling the common power in the next numerator and denominator; an attempted direct expansion of huge integers was abandoned and is not evidence. On the interior, keep the source mask before truncation, restore the conditional tail mean and intersect all deterministic interval bounds. The would-be exiting step starts inside and is shorter than the boundary margin, so the smooth descent inequality includes its destination. Compactness then forbids that exit. Entry alone or a bound on isolated jumps would not suffice.

Circular localization would invalidate the proof without unconditional repeated entry and all-interval exit control. The argument uses interior confinement and one deterministic profile, not every minimizer geometry, general conditional kernels or a feedback comparison.

Hermes gpt-6.3-astra derived global entry and the localized compensation proof. The AI integrator independently reconstructed the argument, checked controls and edited the proof and claim record. Human review outstanding.
