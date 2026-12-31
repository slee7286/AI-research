# A paid last-iterate endpoint for projected stochastic subgradient descent

## Abstract

How small can the objective gap at the actual iterate be almost surely when every oracle reply costs time? We study projected stochastic subgradient descent on the unit square from $(1,0)$ for convex, globally Euclidean 1-Lipschitz objectives. A public history-dependent oracle sees the committed step and returns a vector with a conditional supporting mean and conditional raw second moment at most two. One deterministic horizon-free feedback rule attains gap $o(t^{-1/4})$ almost surely on each instance after $t$ replies, including all zero-step probes. A displacement test pays for active steps, including failed tests, and also certifies progress. The cost of restarting the analysis is bounded using suffixes of a single observed path. Adapting the shocks of Ou, Paudice and Wang, we show that for each prescribed deterministic $c_t>0$ tending to zero, one fixed instance forces infinite limsup of the gap divided by $c_t t^{-1/4}$ almost surely for each predictable policy separately.

## 1. The experiment and the endpoint

A small step can limit the damage from a large reply, but taking no steps at all also limits damage. What makes a step worth taking? Our rule tests displacement from a fixed point in each block. Large displacement justifies continued spending. Small displacement, after enough attempted movement, instead certifies a small gap. This second conclusion must still hold if the test fails early, and the certificate must remain useful while the clock runs through the next block.

Let $D=[0,1]^2$, $X_0=(1,0)$, and let $F:\mathbb R^2\to\mathbb R$ be convex and globally 1-Lipschitz in Euclidean norm. Write $S=\arg\min_D F$, a nonempty compact convex set, and $h=F-\min_D F$. A policy commits $0\le a_i<\infty$ from the public past and optionally private randomness independent of oracle innovations. An instance $I$ is $F$ and a fixed Borel reply kernel at each call, with inputs the public history (states, steps and raw replies) through $X_{i-1}$ and the current commitment $a_i$, not hidden coins or future choices. Given the pre-reply information $\mathcal H_i$, including available learner randomness and this commitment, the reply has that kernel as its law. Write $E_i=\mathbb E[\cdot\mid\mathcal H_i]$; $G_i$ is known by $\mathcal H_{i+1}$. Require at every call

$$
 g_i=E_iG_i\in\partial F(X_{i-1}),\qquad E_i\|G_i\|^2\le2,\qquad
 X_i=\Pi_D(X_{i-1}-a_iG_i). \tag{1}
$$

Support is on the whole plane. Projection is Euclidean. There are no values, resets, modified gradients or extra samples. Each reply costs one, even at zero step or when projection erases a move. The output after $t$ calls is $X_t$, not an average or a selected earlier point.

**Theorem 1.** Put $R_t=t^{1/4}h(X_t)$ for $t\ge1$. There is a single deterministic horizon-free feedback rule $\pi_*$ with

$$
 \forall I,\qquad \mathbb P_{I,\pi_*}(R_t\longrightarrow0)=1. \tag{U}
$$

For every deterministic sequence $c_t>0$ with $c_t\to0$, without monotonicity, there is one admissible instance $I_c$ with

$$
 \forall\text{ predictable policies }\pi,\qquad
 \mathbb P_{I_c,\pi}\!\left(\limsup_{t\to\infty} R_t/c_t=+\infty\right)=1. \tag{L}
$$

The instance in (L) precedes the policy and its seed. The probability-one statements are separate, not intersections over policies or instances. Both limits hold together under $(I_c,\pi_*)$.

**Relation to earlier results.** Ou, Paudice and Wang (OPW, p.10, Theorems 4.1–4.2) study projected updates under conditional support and a raw second-moment bound. Their state at $k$ is our $X_{k-1}$. Their upper result in a more general Hilbert-space setting gives the almost-sure last gap $o(k^{-1/4}\log^{1/2+\eta} k)$ for each $\eta>0$, using positive deterministic steps. Their §4.1 prices step times gap; their (B.10) compares a single noisy edge to a proximal competitor at the current point. Neither estimate supplies the cost of following and repeatedly restarting a whole comparison path. Dropping the logs in their (B.19)–(B.22) gives normalizer $r_k\asymp k^{1/4}$, smoothing $\lambda_k\asymp k^{-1/4}$ and step $\Gamma_k\asymp k^{-3/4}$: the bias bound scales as $r_k\lambda_k\asymp1$ and the noise budget as $r_{k+1}\Gamma_k^2/\lambda_{k+1}\asymp1/k$. Here we trade scope for the endpoint on the square.

Li and Orabona (LO, (2), §4) already exclude the current sample from scalar scaling. With unprojected steps, unbiased gradients and smooth objectives, their Theorem 1 assumes also Lipschitz objectives and bounded noise for almost-sure gradient convergence; Theorem 3 uses convexity and an exponential squared-noise condition for a moment bound on the gap at the average iterate. Neither output is (U). The exact geometric argument below follows the quantitative suffix loss of Daniilidis et al. (DDCL, proof of Theorem 3.3). The lower mechanism, including visibility of the step, is OPW's. Their proof gives an inverse-log-power obstruction on a rectangle. We change the spacings, box, start and paid indices, not the polynomial exponent.

## 2. When to stop spending

Pay $a_1=0$. For each dyadic $M=2,4,8,\ldots$ use calls $M,\ldots,2M-1$, anchor $X_{M-1}$ and parameters

$$
 b_M=M^{-1/4},\quad P=M/2,\quad m=\lceil M^{5/8}\rceil,\quad J=\lfloor P/m\rfloor,
 \qquad r_\ell=M-1+P+\ell m\ (0\le\ell\le J),\quad \alpha_M=32/(M b_M). \tag{2}
$$

All local parameters refer to this block. Take $P$ zero-step probes and let $T=P^{-1}\sum_{i=M}^{r_0}G_i$. Open if $O=1$. If open, run successive slots of $m$ calls each at step $\alpha_M$. Test each reached slot, even the last, **after** its final projection:

$$
 O=\mathbf1\{\|T\|>b_M/4\},\qquad
 B_\ell=\mathbf1\{\|X_{r_\ell}-X_{M-1}\|\ge 2\ell m/M-b_M/4\},\qquad
 a_i=\alpha_M O\prod_{d<\ell}B_d\quad(r_{\ell-1}<i\le r_\ell). \tag{3}
$$

Stop the active phase at the first failure or exhaustion. The product stops at the first zero; no unreached test is evaluated. Pay zero steps for all idle slots and the remainder through $2M-1$. If $J=0$ the second half is idle. Carry the actual destination into the next block. Thus a tie closes the gate but passes a motion test. This specifies $\pi_*$ without access to $F$.

## 3. Why the same test buys progress

Fix an instance. For each dyadic $N\ge2$ start a comparison at $Y^N_{N-1}=X_{N-1}$, then continue forever on the **actual committed steps**, not steps selected on the comparison:

$$
 Y_i^N=\arg\min_{w\in D}\{a_iF(w)+\tfrac12\|w-Y_{i-1}^N\|^2\}\quad(i\ge N),\qquad
 E_N^*=\sup_{s\ge N-1}\|X_s-Y_s^N\|. \tag{4}
$$

Only the proof uses these points. Lemmas 1–4 in the supplement establish, in order, an ordinary square budget including a possible failed slot, summable **absolute** comparison errors, a bound on $\mathbb E\sum_i\sqrt i\,a_i^2$ from displacements, and only then $E_N^*/b_N\to0$ almost surely. The distinction matters: the ordinary budget alone permits a constant relative error cost at every scale. To sum across restarts, Lemma 3 transfers each exact excursion to directional minima of the same actual path. No contraction of the noisy iterates is assumed.

**Lemma 5 (renewal at every block).** Write $\delta_N=\operatorname{dist}(X_{N-1},S)$. Almost surely, for all sufficiently large dyadic $N$,

$$
 H_N:=h(Y^N_{2N-1})\le\tfrac38 b_N\delta_N. \tag{5}
$$

**Proof.** Work on the simultaneous event of Lemma 4 before choosing any test endpoint. Use (2)–(3) with $M=N$, write $b=b_N$, $z=\Pi_S X_{N-1}$, and suppress the superscript on $Y$. Eventually $E_N^*\le b/4$, the probe average is within $b/8$ of the average $\bar g$ of its conditional means, and $Jm/N\ge1/2-m/N\ge1/4$. By (A3) the comparison gap never increases. If closed, $\bar g$ supports at the unchanged anchor, so $H_N\le h(X_{N-1})\le\|\bar g\|\delta_N\le3b\delta_N/8$.

If open, at every reached slot end set $q=\ell m/N>0$. The step sum through that slot in the block is $32q/b$. Sum (A3) at $z$, retaining every post-step gap, each at least $H_N$. Expansion of the last square gives

$$
 \frac{64q}{b}H_N\le\delta_N^2-\|Y_{r_\ell}-z\|^2
 \le\min\{\delta_N^2,\ 2\delta_N\|Y_{r_\ell}-X_{N-1}\|\}. \tag{6}
$$

If a slot fails, use that slot, even at capacity. Its last call was included. The displacement on the right is $<2q-b/4+E_N^*\le2q$. The margin absorbs the error **before** division by $q$, giving $H_N\le b\delta_N/16$. Otherwise take $\ell=J$ and get $H_N\le b\delta_N^2/16$. Both imply (5) since $\delta_N\le\sqrt2$. No division by distance or lower bound on actual movement is needed. $\square$

**Proof of (U).** The same comparison continues through every subsequent call, with nonincreasing gap. Lipschitzness transfers (5) to $h(X_t)\le H_N+E_N^*$ for every $t\ge2N-1$. In particular

$$
 \max_{2N\le t<4N} R_t\le(4-1/N)^{1/4}\left(E_N^*/b_N+\tfrac38\delta_N\right). \tag{7}
$$

These windows partition the late paid destinations. Call $2N-1$ belongs to the preceding window when present, $2N$ is the next probe, $4N-1$ still uses $N$, and $4N$ switches to $2N$. A hold can follow a very old move; its certificate is recent. First bound $\delta_N$ by the diameter in (7), obtaining $h(X_t)\to0$. By compactness and continuity, any subsequence a positive distance from $S$ would have a limit point outside $S$ with zero gap. Thus $\delta_N\to0$ at the source dates $N-1$. Reusing (7) proves (U). $\square$

## 4. Why a prescribed smaller scale can fail

Fix $c$ first. Put $C_t=\sup_{s\ge t}c_s$, finite and nonincreasing with limit zero. For $j\ge1$ set $\rho_j=8^{-j}$ and choose the least even integer $A_j>A_{j-1}$, starting at $A_0=0$, such that

$$
 A_j\ge4\exp(2^{j^2}),\qquad C_{A_j^4-1}\le\rho_j^3.
 \qquad \beta_j=\rho_j/A_j,\quad T_j=A_j^4,\quad t_j=T_j-1. \tag{8}
$$

Convergence of $c$ ensures existence. The date $t_j$ counts replies, not changes of position. With centered coordinates $(u,v)=x-(1/2,1/2)$ take

$$
 F(x)=\tfrac12(|u|+\phi(v)),\qquad \phi(v)=\int_0^{|v|}\psi(w)\,dw, \tag{9}
$$

where (B1) joins plateaus of height $\beta_j$ on $[\rho_j/2,2\rho_j]$. Write $(U_t,V_t)$ for the centered coordinates of $X_t$. On every history use the committed steps through $i$ to set

$$
 e_i=\sqrt i\,a_i^2,\quad b'_i=\min(1/2,e_i),\quad d_i=\sqrt{1+\sum_{k\le i} b'_k},\quad d_0=1,
 \qquad s_i=\min(1/2,\sqrt{d_i}\,i^{-1/4}),\quad p_i=\min(1/4,a_i^2/(2s_i^2)). \tag{10}
$$

Draw $J_i=1,-1,0$ with masses $p_i/2,p_i/2,1-p_i$ and independently $L_i$ uniform on $[1/2,3/2)$, using fresh randomness. With $q_i=s_i/a_i$ at positive steps and zero otherwise, return

$$
 G_i=\big(\operatorname{sgn}(U_{i-1})/2+J_i q_i,\ L_i\phi'(V_{i-1})/2\big),\qquad \operatorname{sgn}(0)=0. \tag{11}
$$

This is OPW's step-dependent shock rule (E.4)–(E.5). It tests no future event. Lemma 6 verifies (1) on the square, including the changed start.

**Proof of (L).** Only now fix any policy. Partition paths by $\mathcal E=\sum_{i\ge1}e_i$. On a probability-one event for this law, Lemmas 7 and 8 give respectively

$$
 \begin{aligned}
 \mathcal E=\infty&\ \Longrightarrow\ R_i\to\infty\text{ along an infinite sequence of paid shocks},\\
 \mathcal E<\infty&\ \Longrightarrow\ R_{t_j}/c_{t_j}\ge 1/(8\rho_j)\text{ eventually}.
 \end{aligned} \tag{12}
$$

In the first case $c_i\le1$ eventually. Thus $\bigcap_{m,n\ge1}\bigcup_{t\ge n}\{R_t>m c_t\}$ has probability one for this policy. Both branches used the same instance. $\square$

The order in (L) matters. For a fixed $I$ under $\pi_*$, (U) lets us choose increasing deterministic $n_j$ with $\mathbb P(\sup_{t\ge n_j}R_t>j^{-2})\le2^{-j}$. The factor $1/j$ on $[n_j,n_{j+1})$ and one before $n_1$ then gives ratio tending to zero almost surely by summability. Thus (L) is a qualification across instances, not an obstruction to an instance-dependent speed.

## 5. Clause-to-proof crosswalk

| Abstract clause | Assumptions, paid indices and conditioning | Proof and event | Primary credit |
|---|---|---|---|
| U: one feedback rule | (1)–(3); call $i$ ends at $X_i$; only earlier tests set its step | Lemma 1 (A1)–(A2): all prefixes, including failure and holds | LO (2), §4: past-only scaling |
| U: restart cost | (4) on actual steps; pre-reply comparison and pre-exit mask | Lemmas 2–3 (A3)–(A9): absolute error, common actual suffixes, finite expected weighted cost | OPW §4.1, (B.10): local comparison; DDCL (3.6), (3.22): exact geometry |
| U: all last points | Per-instance event before selecting a failure; $N-1$ to $[2N,4N)$ | Lemma 4 (A10)–(A12), Lemma 5 (5)–(6), then (7) twice → (U) | Compare OPW Theorem 4.2, not a limit in its log parameter |
| L: one instance per factor | (8)–(11) before policy and seed; fresh pair after commitment | Lemma 6 (B1)–(B3): global support, raw bound, projection and nonzero vertical path | OPW §3.1, (E.3)–(E.7) |
| L: infinite limsup | Same law, no conditioning on final energy; $i$ or $A_j^4-1$ paid calls | Lemma 7 (B4)–(B6) and Lemma 8 (B7)–(B10) → (12) → (L) separately for each policy | OPW Theorem 4.1, (E.8)–(E.13): both branches |

## References

DDCL. A. Daniilidis, G. David, E. Durand-Cartagena and A. Lemenant. Rectifiability of self-contracted curves in the Euclidean space and applications. arXiv:1211.3227v1, 2012.

LO. X. Li and F. Orabona. On the Convergence of Stochastic Gradient Descent with Adaptive Stepsizes. AISTATS, PMLR 89, 2019.

OPW. W. Ou, A. Paudice and X. Wang. Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD. arXiv:2611.24151v1, 2026.
