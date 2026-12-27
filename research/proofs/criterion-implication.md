# What transfers from the closest proof, and what does not?

ICML · `last-iterate-sgd` · D1 · 27 December 2026 · [trial](../experiments/last-gap-criterion-prior-implication.md) · [primary record](../experiments/last-gap-criterion-prior-implication-sources.json) · [manuscript](../paper/last-iterate-sgd/README.md). Written comparison and counterexample (level 2), not a referee report or a priority determination. OPW denotes Ou, Paudice and Wang, arXiv:2611.24151, v1, the only revision listed at access.[1][2]

**Verdict.** The upper half follows by combining two lines of OPW before a relaxation. The large-energy half of the obstruction also transfers with a change of scale. The finite-energy half does **not** transfer by substituting a new rate into Lemma E.3, even if the plateau times are changed in advance. For the specific instance in Appendix E [1], §5 below proves an escaping schedule with almost-sure last gap $o(n^{-1/4})$. The missing step is a weighted movement estimate **with subsequent choice of the profile**. It has a short proof and a classical Hardy interpretation. The enlargement lemma is not needed for this deduction. Credit the synthesis cautiously, not a new envelope, shock or series inequality.

## 1. Comparison and quantifiers

For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero, set $B_n=(L_n/n)^{1/4}$, $w_n=1/(nL_n)$. Compare the two directions of Theorem 1: finite $\sum w_n$ gives one schedule attaining almost-sure little-o (hence big-O) on every instance; divergence gives, **for each** deterministic schedule, **one** instance fixed before drawing randomness with infinite normalized limsup almost surely.

| Item | Primary text | Aligned test |
|---|---|---|
| Geometry and loss | Assumptions 1–2 pp. 3–4, (2.1), (E.3) p. 35: real separable Hilbert space, finite convex objective, closed convex feasible set with minimizer, deterministic start, orthogonal projection. Lower example on $[-1,1]\times[-2,2]$ from $(0,2)$.[1] | Upper specializes to the unit square from $(1,0)$ with globally convex 1-Lipschitz loss. Lower: a corner is not the midpoint of an edge. Use a translated kink and a positive flat coordinate, not an asserted similarity of boxes (§3). |
| Information | pp. 3–4 and Assumption 6 p. 10: $X_k,\Gamma_k$ measurable before response, response measurable at $k+1$; conditional mean in the global subdifferential and conditional **raw** second moment at most $\sigma^2$.[1] | Same filtration, $\sigma^2=2$, step $k$ produces $X_{k+1}$. The kernel may use the step, time and past. A fresh uniform is not a stationary sample-loss assumption. |
| Schedules | Definition 2.1 p. 4, Theorems 4.1–4.2 p. 10, proof p. 11: one hard instance before all finite nonnegative predictable policies; upper uses positive bounded deterministic steps.[1] | Restrict lower policies to deterministic sequences, including zeros, then allow the instance to depend on that sequence. Upper steps precede all instances. Events are per run law, not simultaneous across policies or instances. |
| Last gap | Definition 2.2 and following display p. 4, p. 10 and pp. 37–38: failure of a.s. little-o at $n^{-1/4}\log^{-p}(e+n)$ for each $p>0$, in fact infinite limsup a.s.; upper little-o at shifted log powers $1/2+\eta$, $\eta>0$.[1] | Infinite limsup for a smaller denominator does not transfer up. A fixed shift preserves a rate up to equivalence for these powers, not equality of trajectories. Neither statement settles the mass boundary. |

## 2. Finite mass: a short consequence

Take $r_k=1/B_k$, $a_k=r_k/k$. These steps are positive, bounded and square summable since $a_k^2\le k^{-3/2}/\sqrt{L_1}$. Projection and the subgradient inequality give $2\sum a_k\mathbb E\Delta_k\le\|X_1-x_*\|^2+2\sum a_k^2$ exactly as in (4.1)–(4.3), pp. 11–12.[1] This is not a last-iterate bound by itself.

Use OPW (B.4)–(B.8) p. 19: the objective is continuous so closure adds nothing to the constrained function $\Phi$; the prox and envelope are continuous, the envelope gap is between zero and the bounded feasible gap at a feasible argument, and all second-moment terms in Lemma B.7 are integrable at each fixed index.[1] For fixed $d>0$ put $Y_k=\Phi_{dB_k}(X_k)-f_*$. On the monotone tail take $\lambda=dB_k$, $\mu=dB_{k+1}$ and $v=v_\mu(X_k)$. The unnumbered support line proving (B.9) on p. 20 bounds the increase at $X_k$ by $(\lambda-\mu)\|v\|^2/2$. **At the same parameter $\mu$**, (B.10) subtracts $a_k\|v\|^2$.[1] Hence

$$
 \mathbb E_kY_{k+1}\le Y_k+[(\lambda-\mu)/2-a_k]\|v\|^2+a_k^2/\mu.
$$

Since $1\le r_{k+1}/r_k\le(1+1/k)^{1/4}$ eventually, the ratio $(\lambda-\mu)/(2a_k)\le d B_k^2/8$ tends to zero, $r_{k+1}-r_k\le a_k/4$, and $r_{k+1}a_k^2/\mu\le\sqrt2 w_k/d$. Apply Lemma B.3, (B.3) p. 18, with $G_k=Y_k$, zero multiplicative error, additive error $a_k^2/\mu$, $\theta_k=a_k$ and $\sum\theta_k/r_k=\sum1/k=\infty$.[1] Thus $r_kY_k\to0$ a.s. By (B.8) and global Lipschitzness the normalized bias is at most $d/2$.[1] Intersect over $d=1/q$, positive integers $q$: smoothing is analytical, not part of the schedule or oracle. This proves the claimed little-o.

**Pressure test.** Using (B.11) or (4.4) instead loses this cancellation. For $L_k=\log^{3/2}(e+k)$ the target mass converges but the deterministic variation cost with $dB_k$ sums to infinity: $r_{k+1}(B_k-B_{k+1})=r_{k+1}/r_k-1\ge\log(r_{k+1}/r_k)$. Even the smoothing order from (B.19) with log exponent $3/8$ makes the normalized variance budget comparable to $1/(k\log^{3/4}k)$, nonsummable in (B.22), p. 22.[1] This tests an attempted extension outside Lemma B.11's range, not a failed SGD trajectory. See the [coarse-test audit](upper-attribution.md).

## 3. Reading Appendix E in order

Let $A_n=\sum_{k<n}a_k$, $E_0=\sum\sqrt{k}a_k^2$ and $E_B=\sum(a_k/B_k)^2$. The last two may have different finiteness. Use $(u,v)$ for kink displacement and flat position. For the square use $(u,v)=(x^{(2)}-1/2,x^{(1)})$, starting at $(-1/2,1)$, with kink interval $[-1/2,1/2]$ and flat interval $[0,1]$. The original uses $(0,2)$ and the rectangle in §1. In either case the gap is $(|u|+\phi(v))/2$ with $\phi(v)=\int_0^{|v|}\psi(s)\,ds$; the minimum zero is feasible. Projection acts separately in these coordinates.

| OPW v1 [1] | Test and outcome |
|---|---|
| §3.1 p. 7, (B.14)–(B.18) pp. 21–22; (E.1)–(E.3) p. 35 | $\rho_j=2^{-3j}$, $R_j=4\exp(2^{j^2})$, $\beta_j=\rho_j/R_j$, $T_j=\lceil R_j^4\rceil$. These times and heights are fixed **before** the schedule. (E.2) amplifies by a positive log power; dividing the (E.13) certificate by $L_{T_j}^{1/4}$ instead leaves only $\rho_j^2/(4L_{T_j}^{1/4})\to0$. This alone would not prove the instance fails. |
| (E.4)–(E.5) p. 35 | Replace $k^{-1/4}$ by $B_k$ throughout the calibration: $e_k=(a_k/B_k)^2$, $b_k=\min(1/2,e_k)$, $d_k=(1+\sum_{i\le k}b_i)^{1/2}$, $h_k=\min(1/2,\sqrt{d_k}B_k)$, $\pi_k=\min(1/4,a_k^2/(2h_k^2))$. Use the same response law below. |
| (E.6)–(E.7) p. 36 | Mean and raw moment survive. For the square, projection can send a negative input exactly to zero. Do **not** import the no-hit argument across that boundary. In the only branch needing a flat barrier we prevent overshooting deterministically. |
| (E.8)–(E.9) p. 36 | Lemma E.2 applies to arbitrary nonnegative $e_k$ of divergent sum. The two-sign bound holds on the centered half-width interval since $h_k\le1/2$: either a clipped value has magnitude $1/2$ or the two inputs differ by $2h_k$. |
| (E.10) p. 37 | **First failed numerical substitution.** $E_B<\infty$ does not give $A_n=o(1/B_n)$, or even the needed bound at the original $T_j$ (§4). Scaling steps by $L_k^{-1/4}$ to invoke (E.10) gives at best $A_n=o(n^{1/4}L_n^{1/4})$ by monotonicity, in the wrong direction. |
| (E.11) p. 37 | For $E_B=\infty$, the changed calibration gives infinite limsup directly, without an enlargement lemma. |
| (E.12)–(E.13) p. 38 | The clock increment survives, not its comparison with a prescribed level. Even changing all fixed levels within this profile class cannot suffice (§5). Select times from the weighted liminf **before specifying heights** (§6). |

**Oracle and divergent energy.** Use independent fresh draws conditionally at each step: $J_k=+1,-1,0$ with probabilities $\pi_k/2,\pi_k/2,1-\pi_k$ and $\xi_k$ uniform on $[1/2,3/2]$. In $(u,v)$ coordinates return

$$
 (\tfrac12\operatorname{sgn}(u_k)+J_kh_k/a_k,\;\tfrac12\xi_k\phi'(v_k)),
$$

using zero sign at zero and zero noise at zero step. Swap components back on the square. The thresholds use only pre-response information; the next point is measurable by induction. For a continuous nondecreasing profile with $\psi(0)=0$ and $0<\psi(s)\le\min(s,1)$ for $s>0$, this objective is convex and globally $1/\sqrt2$-Lipschitz; the conditional mean is its selected global subgradient. The raw moment is at most $1/4+1/2+13/48=49/48$ by symmetry, the cap on noise variance and $\mathbb E\xi_k^2=13/12$, as in (E.6).[1]

If $E_B=\infty$, (E.8) and (E.11) give $d_k\to\infty$ and $\sum\pi_k\ge\sum b_k/(2d_k)=\infty$.[1] Conditional on the past, at least one sign puts $|u_{k+1}|\ge h_k$, irrespective of the drift. Lemma B.1, (B.1) p. 18, gives recurrence a.s.[1] On those late indices the ratio is at least

$$
 \frac{h_k}{2B_{k+1}}\ge\tfrac12\min\{1/(2B_k),\sqrt{d_k}\}\longrightarrow\infty.
$$

The original profile suffices in this branch. This argument concerns the retuned law, not a change of units for an unchanged trajectory.

## 4. Why the old times cannot be used

Take $L_n=\log(e+n)$, so the target mass diverges. On each disjoint block $\lceil T_j/2\rceil\le k<T_j$ distribute $jT_j^{1/4}$ equally in steps, otherwise zero (discard finitely many indices if needed). Each block has at least $T_j/3$ terms, $L_k\ge L_{T_j}/2$ there, and $L_{T_j}\ge4\cdot2^{j^2}$. Its $E_B$ cost is at most $3\sqrt2 j^2/\sqrt{L_{T_j}}$, summable. Yet $A_{T_j}/R_j\ge j$, and $B_{T_j}A_{T_j}\ge j L_{T_j}^{1/4}$. This is the [earlier block obstruction](fixed-instance-audit.md#falsifying-the-fixed-clock-shortcut) to the **inference** from (E.10) to (E.12), not a claim about the gap. The smooth finite-hazard substitutes in Lemmas C.3 and C.8, pp. 24 and 28, require their own noise laws and prescribed clocks, not just $E_B<\infty$.[1]

## 5. Stronger test: the actual hard example admits an escaping schedule

**Proposition.** Fix the instance and protocol of (E.3)–(E.5), pp. 35–36.[1] There exists a deterministic horizon-free schedule with $E_0<\infty$ and $\Delta_n=o(n^{-1/4})$ almost surely. This also holds on the recentered square of §3, for any fixed profile as specified there, and with either the original calibration or the $B$ calibration of §3. In particular this defeats use of these fixed witnesses at $L=1$ and at $L_n=\log(e+n)$, not OPW's negative log powers. No assertion about arbitrary oracle protocols follows.

**Proof.** Let $V$ be the starting flat coordinate (2 or 1). The key fact is a bound on the cost of reaching **all** objective levels, not just plateau endpoints. Define

$$
 H(s)=\int_s^V\frac{dt}{\psi(t)}\quad(0<s\le V),\qquad
 r_m=2^{-m/4},\quad y_m=\phi^{-1}(\min\{r_m,\phi(V)\}),\quad H_m=H(y_m)\qquad(m\ge0),
$$

using the strictly increasing branch of $\phi$. Each clock value is finite. By nonnegative interchange, a geometric sum and $\phi(t)\le t\psi(t)$,

$$
 \sum_m r_m H_m
 =\int_0^V\frac{\sum_{m:r_m\le\phi(t)}r_m}{\psi(t)}\,dt
 \le\frac{1}{1-2^{-1/4}}\int_0^V\frac{\phi(t)}{\psi(t)}\,dt
 \le\frac{V^2}{2(1-2^{-1/4})}.
$$

Endpoints do not affect the integral. Put $z_m=r_m(1+H_m)$ and choose

$$
 c_m=\left(\sum_{i\ge0}2^{-i}z_{m+i}\right)^{1/2},\qquad
 D_m=4\,2^{m/4}c_m,\qquad a_k=D_m/2^m\quad(2^m\le k<2^{m+1}).
$$

These numbers use the fixed profile but no realized randomness or terminal horizon. We have $\sum_m c_m^2\le2\sum_m z_m<\infty$. Set the steps to zero on a finite initial set of whole blocks so that every step is at most one. Each remaining block contributes at most $16\sqrt2 c_m^2$ to $E_0$. Also $D_m\ge4\,2^{m/8}\to\infty$. Crucially, for every fixed integer $j\ge0$,

$$
 \frac{D_m/4}{1+H_{m+j}}=\frac{2^{-j/4}c_m}{z_{m+j}}
 \ge\frac{2^{-3j/4}}{\sqrt{z_{m+j}}}\longrightarrow\infty.
$$

The square root and the geometric look-ahead make one schedule pay for every fixed shift, instead of choosing a schedule for each accuracy.

*Flat coordinate.* Since $\psi(v)\le v$ and $1/4\le\xi_k/2\le3/4$, the iterate stays positive, nonincreasing and unprojected. Monotonicity gives a **lower** clock increment, complementary to (B.13) p. 21:[1]

$$
 H(v_{k+1})-H(v_k)\ge(v_k-v_{k+1})/\psi(v_k)\ge a_k/4.
$$

Thus at the end of block $m$, $H(v_{2^{m+1}})\ge D_m/4\ge H_{m+j}$ eventually for each $j$. Throughout the next block $n^{1/4}\phi(v_n)\le 2^{(2-j)/4}$. First take the limsup over **all** $n$, then let $j\to\infty$.

*Kink coordinate.* Both laws have $h_k\ge C k^{-1/4}$ eventually for some $C>0$ by $d_k\ge1$ and $L_k\ge L_1>0$. Thus $\sum\Pr(J_k\ne0)\le\text{finite prefix}+ E_0/(2C^2)<\infty$. Almost surely only finitely many shocks occur; independence is unnecessary. Afterwards the centered absolute displacement obeys

$$
 |u_{k+1}|\le\max\{|u_k|-a_k/2,\ a_k/2\}
$$

by projection and the sign rule, also at zero. Write $s_m=D_m/2^m$. Over any full sufficiently late block without shocks this gives $|u_{2^{m+1}}|\le\max\{1-D_m/2,s_m/2\}=s_m/2$. Throughout the next block its magnitude is at most $\max(s_m,s_{m+1})/2=O(2^{-3m/4})$ since $c_m$ is bounded. Both terms in the gap are therefore $o(n^{-1/4})$ almost surely. This proves the proposition.

**Checks on scope.** The original $\psi$ satisfies the hypotheses by (B.14)–(B.15) p. 21.[1] Reading the proof with the original two intervals needs no square reduction. For the square, the flat projection is inactive and the centered kink has less room, not more. A constant change of units cannot fix the rate: the proof only needs bounded kink radius, positive fixed restoring coefficient, flat multiplier bounded above and away from zero (shrink the step cap accordingly), and the indicated probability bound. Conversely it does not cover an arbitrary redesign of the conditional law. Choosing a schedule *after* a proposed profile is legitimate for testing that witness. It never constructs a schedule working on every instance.

## 6. Shortest repair found, and its price

For $E_B<\infty$ and $\sum w_n=\infty$ a **different** conclusion replaces (E.10): $\liminf B_n A_n=0$. Indeed, with $W_N=\sum_{n\le N}w_n$,

$$
 \sum_{n\le N} w_n B_n A_n
 =\sum_{k<N}\frac{a_k}{B_k}\left(B_k\sum_{k<n\le N}n^{-5/4}L_n^{-3/4}\right)
 \le 4\sqrt{E_B W_N}.
$$

The bracket is at most $4B_k k^{-1/4}L_k^{-3/4}=4\sqrt{w_k}$ by monotonicity of $L$ and integration. Divide by $W_N\to\infty$. This is the [strict-prefix lemma](weighted-movement.md), not a pointwise Cauchy bound from Lemma E.3. It is elementary; the [existing Hardy comparison](weighted-movement.md#3-independent-forward-checks) is an alternative, not a new primary check in this study.

Now retain the cubic interpolation of OPW §3.1 p. 7 and clock of Lemma B.9 p. 21.[1] Put $P=\max(1,\sup_k a_k)<\infty$ since $a_k\le\sqrt{E_B}B_k$. For the same $\rho_j$ as in §3, choose increasing $n_j$ with

$$
 m_j=4j B_{n_j}/\rho_j,\qquad m_j\le\min\{m_{j-1}/2,\rho_j/(12P)\},\qquad m_j A_{n_j}\le\rho_j/4,\qquad m_0=1.
$$

For each fixed $j$ the height constraints hold on a whole tail, and $B_n A_n\le\rho_j^2/(16j)$ holds arbitrarily far out. There is no uniformity assumption in $j$. Set $\psi=m_j$ on $[\rho_j/2,2\rho_j]$, constant above $2\rho_1$ at $m_1$, zero at zero. On $[\rho_j/4,\rho_j/2]$ interpolate from $m_{j+1}$ to $m_j$ using $3z^2-2z^3$ with $z=4s/\rho_j-1$. Endpoints match, and $0\le\psi'\le6m_j/\rho_j\le1/(2P)$ on each transition. Continuity at zero extends this Lipschitz bound to the whole half-line. This verifies the profile conditions in §3 without importing (B.18) for changed heights.

For this **single** square instance, fixed using the deterministic schedule before any draws, use the oracle of §3. Each flat update has multiplier $\epsilon=a_k\xi_k/2$ with $\epsilon/(2P)\le3/8$, so (B.13) guarantees positivity, inactive projection and clock increment at most $2\epsilon$.[1] Consequently

$$
 H(v_{n_j})\le 3A_{n_j}/2 < \rho_j/m_j\le H(\rho_j),\qquad
 \Delta_{n_j}\ge\phi(\rho_j)/2\ge\rho_j m_j/4=j B_{n_j}.
$$

Here $V=1$; the two plateau integrals use $[\rho_j,2\rho_j]$ and $[\rho_j/2,\rho_j]$, respectively. This is the [manuscript selection step](../paper/last-iterate-sgd/README.md#3-one-fixed-instance-at-the-enlarged-scale) with the factor $j$ paid only on selected times. In contrast, §3 pays a diverging multiplier through (E.8) in the infinite-energy case. The [uniform enlargement](tail-capped-enlargement.md) is sufficient but **not indispensable**. Even if $L_n/n$ ties on arbitrarily long intervals, no strict decrease or inversion of that clock was used. For example on $k=2^i$, $i\ge1$, multiply $L_{k+1}$ by $(k+1)/k$ relative to $L_k$, keeping it constant on other steps. The product is bounded by $\exp(\sum_i2^{-i})$ from $L_1=1$; this admissible divergent example has infinitely many ties.

## 7. Independent checks and attribution decision

- For $Z_n=\Delta_n/B_n$, the big-O event is $\bigcup_{M,N\ge1}\bigcap_{n\ge N}\{Z_n\le M\}$ over integers. Its complement requires **every** $M,N$ to admit some $n\ge N$ with $Z_n>M$. Failure of probability one alone would give only positive probability for that complement. Instead §3 gives recurrence on one full event and §6 gives the entire selected sequence on one full event. Either implies the complement has probability one; no varying instance, subsequence of probability bounds, or uniform random constant is used.
- Alternative check of §5: the continuous inverse cost $g(y)=\int_0^V\mathbf{1}_{\{\phi(t)\ge y\}}\,dt/\psi(t)$ has area $\int_0^V\phi(t)/\psi(t)\,dt\le V^2/2$. On $[r_{m+1},r_m]$, $g\ge H_m$, giving the same summability independently by rectangles. In particular the escaping schedule itself has $A_n=o(n^{1/4})$ by (E.10), consistent with OPW.[1] It clears each required *objective* level without needing to clear their spatial plateau at their test time.
- The first absent inference in the aligned lower argument is the replacement of (E.10) needed for (E.12), **not** a missing Borel–Cantelli theorem. §4 rules out the pointwise replacement and §5 rules out solving it just by picking a better fixed flat profile in this family. §6 supplies a weighted liminf and schedule-dependent choice. This is a substantive change to the lower argument relative to OPW alone: the mass condition enters at a new lemma and the profile has to be chosen in the other order for this route. The registered comparison passes. But with weighted Hardy supplied, the residual choice is a short diagonal argument. Neither this finding nor the counterexample establishes priority, excludes a different short reduction, or settles whether a different universal hard instance exists. Check other primary sources before claiming originality.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
