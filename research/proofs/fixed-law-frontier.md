# What the time-uniform frontier implies for a private schedule law

28 December 2026 · [D1 trial](../experiments/fixed-law-frontier-implication-audit.md) · [edition and search record](../experiments/fixed-law-frontier-implication-audit-sources.json) · [manuscript](../paper/last-iterate-sgd/README.md). Written comparison, level 2.

**Decision: do not claim a separate fixed-law mechanism.** The smooth frontier is not the projected theorem. But there is a short way from the earlier proofs to **both** directions, including the instance fixed before the random schedule is drawn. The only change needed to select times for a law rather than a sequence is to apply the deterministic estimate to a weighted mean of the steps. This is a deduction, not a statement found in an earlier paper. It neither dates the first such deduction nor establishes sufficient originality for publication.

## 1. Compare the events before comparing the series

Use integer $n\ge1$, finite positive nondecreasing $L_n$, $B_n=(L_n/n)^{1/4}$ eventually nonincreasing to zero, $w_n=1/(nL_n)$. Write $D=[0,1]^2$, $x_1=(1,0)$ and $x_{k+1}=\Pi_D(x_k-a_kG_k)$. The objective on the plane is convex and globally 1-Lipschitz. The pre-response history includes the current finite nonnegative step; require a global subgradient in conditional mean and a raw conditional second moment at most two. The gap is $\Delta_n=f(x_n)-\min_D f$, not an average. An instance includes the response protocol.

Li, Chen and Wang (LCW) v1, (1) p. 1 and Definitions 2.1–2.2 p. 3, instead use **unprojected** SGD from time zero in a real separable Hilbert space, with a convex smooth objective, attained unconstrained minimum, initial distance at most $R$ and fresh independent oracle seeds.[4] Their condition is centered: $Z_t=G_t-\nabla f(x_t)$ has conditional mean zero and $\mathbb E_t\exp(\|Z_t\|^2/\sigma^2)\le e$.[4] Jensen bounds the centered second moment, not the raw one absent a gradient bound. Conversely the projected model permits symmetric noise of size $A$ with probability $1/(2A^2)$ in total and zero otherwise, for deterministic $A\ge1$ tending to infinity. On a constant objective this meets the raw bound but no fixed exponential budget.

| Direction | What the primary argument actually yields | Transfer to the target |
|---|---|---|
| Sufficiency | LCW Theorems 2.3, 3.4, Algorithm 1 and Theorem 3.2, pp. 4–6: for eventually nondecreasing positive $h=o(\sqrt n)$ with $\sum_j h(2^j)^{-2}<\infty$, one deterministic schedule independent of confidence. For each $\alpha\in(0,1)$, a finite deterministic multiplier of $\min(1,h(n)/\sqrt n)$ works at all times with probability at least $1-\alpha$ uniformly over instances. The proof combines conditional restarts, a radius event and epoch propagation (Appendix B, (9), Lemma B.13, pp. 19–20).[4] | This **does** give almost-sure big-O per LCW instance: the event of a finite normalized supremum has probability at least $1-\alpha$ for every $\alpha$ with the same schedule. Even little-o is attainable there by choosing a smaller profile via Corollary 2.4 and Appendix A, pp. 4, 10–11.[4] Neither step changes the oracle or inserts projection. See §2 for the aligned upper. |
| Deterministic necessity | LCW Theorem 4.1 and Remark 4.2 p. 6 allow a deterministic schedule even depending on the fixed confidence. A common boundary eventually below $C h(n)/\sqrt n$ requires dyadic summability. Lemmas 4.3–4.4 p. 7 and C.1 pp. 21–23 constrain total steps and ordinary energy at each horizon.[4] | A violation of a uniform confidence boundary may depend on the constant, time or instance. It is not an almost-sure infinite limsup on one trajectory. Use the dyadic arithmetic without the confidence premise (§3), then a point law in §4. |
| Private-law necessity | LCW §4.2 and Lemmas 4.6–4.8 pp. 7–8 do use **one** fixed Gaussian example for the epoch ceiling; they combine that ceiling with separate marginal tests for the same deterministic schedule.[4] Ou, Paudice and Wang (OPW) v1 (2.1), Definition 2.1 pp. 3–4, Assumption 6 and Theorem 4.1 p. 10 fix an instance even before predictable policies, but at $k^{-1/4}/\log^p(e+k)$, $p>0$.[1] | Neither statement supplies this scale and event together. OPW's Appendix E already handles early overshoots and both energy regimes on a single run.[1] The step-law substitution in §3 and recalibration in §4 suffice; one cannot simply average a family of hard instances. |

**Strongest frontier-only attempt.** For $h=\sqrt L$ the tests coincide:

$$
 \frac1{2L_{2N}}\le\sum_{n=N}^{2N-1}w_n\le\frac1{L_N},\qquad N=2^j.
$$

But this profile gives $B_n^2$, not $B_n$. Failure at that faster scale would not exclude $O(B_n)$. Matching the actual gap instead takes $h(n)=\sqrt n B_n=(nL_n)^{1/4}$. This is an LCW profile whose dyadic series always converges, even for $L_n=1$ where §4 forbids the projected rate. The uniformity distinction matters too: per-instance almost-sure big-O gives finite quantiles of the normalized supremum for each instance separately, not uniform tightness across instances. For example, abstract deterministic sequences with a single unit spike at an arbitrary time each satisfy little-o but admit no uniform decaying boundary. This illustrates the logical distinction, not an SGD counterexample.

**Read the proof, not only the headline.** Write $S=\sum_{t<n}\eta_t$, $Q=\sum_{t<n}\eta_t^2$ in LCW indexing. Lemma C.3 transfers marginal coverage to a quadratic by taking the flatness parameter to zero at fixed $n$. For bias, curvature is $\min(L_{\rm smooth},1/S)/2$ (use $L_{\rm smooth}/2$ at zero), starting at $R$ without noise. For variance at $S\ge1/L_{\rm smooth}$ it is $1/(2S)$, starting at zero with Gaussian variance $\sigma^2/4$.[4] This gives the $1/S$ and $Q/S$ restrictions, not one fixed curvature, initialization and noise law. Conversely the fixed example starts at zero with potential $L_{\rm smooth}(\sqrt{R^2+y^2}-R)^2/4$ and Gaussian noise of variance $(1-e^{-2})\sigma^2/2$.[4] On common success, disjoint blocks force independent Gaussian sums into short intervals (C.2–C.3, pp. 23–27). This caps epoch mass, but bounding $Q$ and forcing reciprocal-square divergence to contradict coverage uses **also** Corollary 4.5 from the marginal tests (C.4 pp. 27–28; Theorem 4.1 proof p. 8).[4] For zero steps the fixed example alone stays optimal. Conditioning on a schedule and choosing the marginal tests afterwards changes the order twice: by seed and by horizon.

## 2. Upper: retain the same proximal vector

The useful input is OPW pp. 18–20, (B.2), (B.6)–(B.8), the support line **inside the proof** of (B.9) and (B.10), not (B.11) or the log-power statement of Theorem 4.2 p. 10.[1] Here is the substitution; see [Theorem 1, proof §1](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass) for the convexity details.

Put $r_k=B_k^{-1}$ and $a_k=r_k/k$. Projection against a minimizer and the subgradient inequality give $2a_k\Delta_k$ bounded by the conditional expected decrease of squared distance plus $2a_k^2$. Since $a_k^2\le k^{-3/2}/\sqrt{L_1}$, $\sum a_k\mathbb E\Delta_k<\infty$. Fix $d>0$ and let $Y_k$ be the envelope of the gap restricted to $D$ at $x_k$, parameter $dB_k$ (quadratic penalty divided by twice the parameter). Take the proximal vector $v$ at **$x_k$ with parameter $dB_{k+1}$**. The conditional increment of $Y_k$ is at most

$$
 (d(B_k-B_{k+1})/2-a_k)\|v\|^2+a_k^2/(dB_{k+1}).
$$

On the decreasing tail $B_{k+1}/B_k\ge(1+1/k)^{-1/4}$, so the first coefficient divided by $a_k$ is at most $dB_k^2/8-1$, eventually negative. Also $0\le r_{k+1}-r_k\le a_k/4$. Thus the conditional increment of $r_kY_k$ is at most $a_k\Delta_k/4+\sqrt2 w_k/d$. All variables needed in (B.10) are integrable at fixed times by compactness, deterministic steps and the raw bound. For finite mass apply (B.2) from the deterministic tail: the nonnegative normalized process converges almost surely. Its limit is zero since $\sum r_kY_k/k\le\sum a_k\Delta_k<\infty$ almost surely. Lipschitz bias at most $dB_k/2$ and intersection over $d=1/m$, $m\ge1$, give little-o for the same schedule on each instance. A point law is enough.

## 3. Lower: put the law into a deterministic prefix estimate

Fix a divergent target and **any** Borel law $\mu$ on infinite schedules of finite nonnegative steps, sampled independently of oracle innovations. Let $S_n(a)=\sum_{k<n}a_k$ and $E(a)=\sum_{k\ge1}(a_k/B_k)^2$. These are measurable. Do not assume finite expected energy or even positive probability of finite energy. Define

$$
 t(a)=(1+E(a))^{-1/2}\quad(t=0\text{ at infinity}),\qquad
 b_k=\int t(a)a_k\,d\mu(a).
$$

Each integrand lies in $[0,B_k]$. Jensen and Tonelli give $E(b)\le\int E(t(a)a)\,d\mu(a)\le1$, with the integrand defined as the sum of scaled squares (zero when $t=0$). This $b$ is an analysis sequence, **not** the schedule played or an oracle input.

**Shortest prefix bound.** Okpoti, Persson and Wedestig, printed pp. 237–241, (1.3), (1.5), (1.9), (2.1), Theorem 1(i), Remark 1(i)*, give the inclusive two-weight Hardy test at $p=q=s=2$ (endpoint credited there to Bennett).[2] Use input $B_k^{-2}$, output $w_n B_n^2$. By monotonicity and integral comparison, $\sum_{k\le N}B_k^2\le2\sqrt{N L_N}$ and $\sum_{n\ge N}w_nB_n^2\le3/\sqrt{N L_N}$. The squared norm is at most $4\cdot6$; drop the last nonnegative summand from each prefix. Hence

$$
 \sum_n w_n(B_n S_n(b))^2\le24E(b),\qquad \liminf_n B_n S_n(b)=0.
$$

**Check from LCW instead of Hardy.** Borrow only the epoch Cauchy–Schwarz and telescoping argument in the proof of Lemma 4.8, p. 28, not the nonlinear recurrence with its fixed-confidence hypotheses.[4] Change the normalization and the energy. For $N=2^i$, $i\ge0$, put $P_i=S_N(b)/(NL_N)^{1/4}$, $e_i=\sum_{N\le k<2N}(b_k/B_k)^2$, $q=2^{1/4}$. Since $\sum_{N\le k<2N}B_k^2\le\sqrt{NL_{2N}}$,

$$
 qP_{i+1}\le P_i+\sqrt{e_i},\qquad
 q^2 P_{i+1}^2\le qP_i^2+\frac q{q-1}e_i.
$$

Sum to a finite endpoint and use $P_0=0$ to get $\sum_i P_i^2\le E(b)/(q-1)^2$. But $P_i^2=(B_N S_N(b))^2/L_N$ and $\sum_i1/L_{2^i}=\infty$ by §1. Thus the same liminf holds even along dyadic times. No assumption on regular variation has entered.

**The entire law transfer.** Take $\delta_j=2^{-8j}$, $j\ge1$. Choose increasing deterministic $n_j$ with $B_{n_j}S_{n_j}(b)\le2^{-j}\delta_j$ and $R_j=\delta_j/B_{n_j}\ge R_{j-1}+1$, $R_0=12$. The second constraint holds on a whole tail; it does not compete with the liminf. Linearity of each finite prefix gives

$$
 \int \sum_j t(a)\frac{S_{n_j}(a)}{R_j}\,d\mu(a)
 =\sum_j\frac{S_{n_j}(b)}{R_j}\le\sum_j 2^{-j}<\infty.
$$

Because $t(a)>0$ when $E(a)<\infty$, $S_{n_j}(a)=o(R_j)$ for $\mu$-almost every finite-energy path. This one substitution and Tonelli replace the increasing energy cutoffs of [D6 §2](randomized-schedules.md#2-select-slow-times-before-drawing-the-schedule). A qualitative deterministic impossibility theorem alone would not justify the substitution: it is control of a **positive linear prefix** that transfers.

## 4. One instance, not a mixture of impossibility claims

Use OPW §3.1 p. 7, Lemmas B.9–B.10 pp. 21–22 and Appendix E pp. 35–38 **with new scales**, not their fixed example or the pointwise (E.10).[1] Write $x=(u,v)$, $s=u-1/2$, $z=v-1/2$. The prescribed start gives $s_1=1/2$, $z_1=-1/2$. Put $\rho_j=2^{-3j}$, $\beta_j=\rho_j/R_j$ and use their increasing slope $\psi$: zero at zero, $\beta_j$ on $[\rho_j/2,2\rho_j]$, constant at $\beta_1$ above $2\rho_1$, and on $[\rho_j/4,\rho_j/2]$ interpolate from $\beta_{j+1}$ to $\beta_j$ using $3r^2-2r^3$, $r=4y/\rho_j-1$. Adjacent intervals meet since $2\rho_{j+1}=\rho_j/4$. Heights decrease with $j$, and the slope of the interpolation is bounded by $6/R_j<1$; continuity at zero extends the Lipschitz bound there. Thus $0<\psi(y)\le\min(y,1)$ for $y>0$. Define on the whole plane

$$
 \phi(s)=\int_0^{|s|}\psi(y)\,dy,\qquad f(u,v)=(\phi(s)+|z|)/2.
$$

This convex function has Lipschitz constant at most $\sqrt2/2$ and minimum zero at the center. Use $\operatorname{sgn}(0)=0$. At round $k$ implement (E.4)–(E.5) with $B_k$ in place of $k^{-1/4}$:[1]

$$
 b'_k=\min(1/2,(a_k/B_k)^2),\quad d_k=\sqrt{1+\sum_{i\le k} b'_i},\quad
 h_k=\min(1/2,\sqrt{d_k} B_k),\quad \pi_k=\min(1/4,a_k^2/(2h_k^2)).
$$

Draw $\xi_k$ uniform on $[1/2,3/2]$ and independently $J_k=+1,-1,0$ with probabilities $\pi_k/2,\pi_k/2,1-\pi_k$ using fresh uniforms. Return

$$
 G_k=\left(\xi_k\phi'(s_k)/2,\ \operatorname{sgn}(z_k)/2+J_k h_k/a_k\right)
$$

with the quotient set to zero for a zero step. This is a fixed Borel kernel reading only past and current steps and the current iterate. Given even the full exogenous schedule and past innovations, the mean is a global subgradient and the raw second moment is at most $13/48+1/4+1/2=49/48$ by symmetry and $\mathbb E\xi_k^2=13/12$. The same conditional mean and bound hold on the observed pre-response history by the tower property. No branch of the kernel tests $E$.

**Finite energy.** Fix any such schedule satisfying §3's conclusion. Almost surely $y_k=|s_k|$ never vanishes: clipping to the centered interval cannot send a nonzero input to zero, and from positive distance each positive step has at most one hitting multiplier. Zero steps preserve distance. Apply induction and a countable union as in (E.7).[1] Since $E<\infty$ and $B_k\to0$, $a_k\to0$. Choose a finite tail start $\tau$ with $a_k\le2/3$ thereafter. On this tail $\epsilon_k=a_k\xi_k/2\le1/2$ and the update stays on the same side without clipping. For $C(y)=\int_y^{1/2}dr/\psi(r)$, (B.13) gives clock increments at most $2\epsilon_k\le3a_k/2$.[1] Indeed $\psi(y_k-\epsilon_k\psi(y_k))\ge\psi(y_k)/2$. Hence

$$
 C(y_{n_j})\le C(y_\tau)+3S_{n_j}(a)/2=o(R_j),\qquad C(\rho_j)\ge R_j.
$$

The initial clock is finite pathwise; the second inequality integrates over $[\rho_j,2\rho_j]$. Thus eventually $y_{n_j}>\rho_j$, and integrating over the other half of the plateau gives $\Delta_{n_j}/B_{n_j}\ge\rho_j^2/(4R_j B_{n_j})=4^j/4$. This also handles finite total movement. A boundary minimum without the no-hit device is unsafe: if only $a_1$ is nonzero with unbounded support, any deterministic positive starting slope towards the left endpoint gets clipped to it with positive probability.

**Infinite energy.** For every such fixed schedule $d_k\to\infty$, since truncating the summands preserves divergence. As in (E.8)–(E.11), $\pi_k\ge b'_k/(2d_k)$ and $b'_k/d_k\ge d_k-d_{k-1}$ with $d_0=1$.[1] The shock probabilities therefore have divergent sum. From any proposed second coordinate before noise, one of the two signs leaves centered distance at least $h_k$ after clipping because $h_k\le1/2$. Thus conditional success probability is at least $\pi_k/2$; use OPW Lemma B.1 p. 18 or iterate the conditional miss bound $\prod_{k=N}^K(1-\pi_k/2)\to0$ for each $N$.[1] On infinitely many successes,

$$
 \Delta_{k+1}/B_{k+1}\ge h_k/(2B_{k+1})\ge\tfrac12\min\{1/(2B_k),\sqrt{d_k}\}\longrightarrow\infty
$$

using only eventual decrease and decay. The successful **sign** may depend on the state; independence of success events was not used.

**Sections.** For each divergent target the order is

$$
 \forall\mu\quad\exists I=(f,K)\quad
 \text{for }\mu\text{-a.e. }a:\quad P_U\{\limsup_n\Delta_n(I,a,U)/B_n=\infty\}=1.
$$

$U$ denotes all independent innovations. Both coordinates run on every path; the same $I$ precedes every section. Measurability follows from finite Borel recursions and countable limsup tests. Fubini gives joint probability one, including for laws mixing the zero sequence and $a_k=B_k$. The infinite-energy branch requires no exceptional schedules; the other branch may exclude a law-null set. This rules out even finite random eventual big-O constants, hence also little-o. Point masses recover deterministic necessity. No law common to all feedback environments was assumed to exist.

## 5. Checks on the boundary of the deduction

- **Transplanting the schedule fails too.** Take $L_n=\log^2(e+n)$, a finite-mass target. LCW Algorithm 1 p. 5 at $h=\sqrt L$ uses, after a finite prefix, steps proportional to $1/(\sqrt{2^i}\,h(2^i))$ for $2^i\le t<2^{i+1}$.[4] Set $k=t+1$. On that epoch $B_k^2\asymp i/\sqrt{2^i}$, so its contribution to $E$ is of order $2^{i/2}/i^3$. The infinite-energy proof alone (use $\phi=0$) defeats these steps in the projected class. This is not a counterexample to LCW or an impossibility for this target: §2 attains it.
- **Independent check of the original witness.** Instead of the retuned OPW plateaus use the remaining-length inversion from Siegel–Wojtowytsch v1 Lemma 2.7 pp. 8–9 with the sparse-speed idea of Example 2.9 p. 11.[3] Their example uses indicators, not a discrete curvature bound. With the times of §3, let $z(t)=\sum_j p_j e^{-t/R_j}$, $p_j=2^{-j-1}$, $q=-z'$, $F(z(t))=\int_t^\infty q^2$. Uniform differentiation through order two gives $0<q\le1/8$ and $0\le-q'\le q/4$. Thus $F'=q$ at $z(t)$, $F''=-q'/q$ there in the interior; $F(z(t))/z(t)\le q(t)\to0$ justifies even extension at zero. Extend by tangents outside. The inverse clock at $z(t)$ is $t$. The $j$th squared speed alone gives $F(z(R_j))/B_{n_j}\ge p_j^2/(2e^2\delta_j)\to\infty$. The clock increment with the unhalved horizontal multiplier is at most $3a_k$ eventually, so the same selected times work. For the [D6 current-step-only kernel](randomized-schedules.md#4-fix-the-objective-and-response-on-both-coordinates), the other coordinate has objective $v/2$ and response $1/2+Z$. At step zero take $Z=0$; otherwise mark $m\ge1$ with probability $2^{-m}$, then take $Z=\pm A$ with probability $1/(4A^2)$ each, zero otherwise, $A=1+mB_{k+1}/a_k$. Raw cost together is at most $13/(12\cdot64)+3/4<2$ and the mean is correct by symmetry. For fixed $m$ the negative hit probability eventually dominates $2^{-m}\min(1,(a_k/B_k)^2)/(4(1+m)^2)$. A hit ensures position at least $\min(1,mB_{k+1})$, not displacement of that size. Intersect over marks, then integrate sections. This checks that using past steps in the shorter OPW comparison is not essential.
- **Credit.** The comparison needs no change in information, moment budget or dimension. The first added inferences are retention of a common vector (§2), weighting before taking a prefix (§3), and parameter substitution with the same two-coordinate protocol (§4). The derivation bypasses scale enlargement, the choice of a new objective on each sample path and any transfer of Gaussian confidence guarantees. These are short adaptations of proof lines, not a black-box consequence of the theorem statements. No separately indispensable fixed-law lemma survived. This judgment does not settle priority for the combined statement or [Proposition 2](../paper/last-iterate-sgd/README.md#proposition-2-why-the-fixed-example-cannot-just-be-reused). An error in the reduction, a different primary edition or an aligned explicit theorem would warrant revisiting it.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[3] https://arxiv.org/pdf/2310.17610v1
[4] https://arxiv.org/pdf/2609.08537v1
