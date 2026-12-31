# AS11 · The predictable endpoint and the cost of prescribing a modulus

[Decision and independent review](../experiments/square-print-only-theorem-recovery.md#review-adaptive-sgd) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, proof development, adversarial checks and drafting. The AI integrator reconstructed and edited the arguments. No formal or human verification or priority claim.

AS11: every admissible profile works. Divergence of L_n is sufficient but not necessary. In particular L_n ≡ 1 is a counterexample to necessity. No change to the AS10 constant-scale policy is needed.

Write D=[0,1]², S=argmin_D F, h=F−min_D F. There is one deterministic horizon-free feedback rule, chosen before the instance and independent even of L, such that for each fixed admissible F and oracle protocol,

    E ∑_{i≥1} √i a_i² < ∞,      P(lim_{n→∞} n^{1/4} h(x_n) = 0) = 1.

On this same event for that instance, h(x_n)=o((L_n/n)^{1/4}) for every finite positive nondecreasing L_n with L_n/n eventually nonincreasing to zero. There is no common null-set assertion across instances. There is also no universal prescribed speed of decay of n^{1/4}h(x_n): for each deterministic positive c_n→0, a single fixed square instance suffices against every predictable policy for infinite limsup relative to c_n n^{−1/4}, almost surely per policy. This last distinction is a calibration of the inverse-log control, not a lower bound against any admissible L.

The key estimate is that eventually, at dyadic N, the entire tail from 2N has gap at most (3/8)N^{−1/4} dist(x_N,S) plus an o(N^{−1/4}) shadow error. Compactness then improves the coefficient without specifying a modulus.

## Proof

The [AS10 analysis](shadow-excursions.md) supplies steps 1–4; the new upper argument is in 5–6. The last comparison is for a preassigned factor outside the target class. It adapts an existing lower proof and is not a separate allocation.

1. Model and explicit rule (research/proofs/shadow-excursions.md:14–32). Start x₁=(1,0). Use only x_{i+1}=Π_D(x_i−a_iG_i), Euclidean projection. F is globally convex and Euclidean 1-Lipschitz on the plane. In the pre-response field ℱ_i are the history, iterate and committed finite nonnegative step; G_i is available by ℱ_{i+1}. At every call, even at zero, g_i=E_i G_i∈∂F(x_i) globally and E_i‖G_i‖²≤2. The kernel may see the step, not future private coins. No independence or common subgradient selection is assumed.

Set a₁=0. For each N=2^j, j≥1, put b=N^{−1/4}, P=N/2, m=⌈N^{5/8}⌉, J=⌊P/m⌋, t_l=N+P+lm. Pay for P zero steps on [N,N+P). Let T be the mean of their replies. Open iff ‖T‖>b/4. On [t_i,t_{i+1}), 0≤i<J, spend step 32/(Nb) throughout iff open and every preceding completed prefix l=1,…,i passed

    ‖x_{t_l}−x_N‖ ≥ 2lm/N − b/4.                                      (G)

Test every executed chunk, including the last. After failure, when closed, and on the leftover [t_J,2N), take paid zero steps. Empty tests are vacuous. The update into t_l is over before using x_{t_l}; the opening decision uses only earlier replies. No extra oracle, clipping, averaged output, restarts, function values or knowledge of S.

Let C be the number of executed chunks, r_j=Cm/N, D_j=max_{N≤s≤2N}‖x_s−x_N‖. Prefix C−1 passed when C≥2; for C=0,1 the same bound is immediate. Thus

    r_j ≤ min(1/2, D_j/2 + b/8 + m/N),
    ∑_{N≤i<2N} a_i² = 1024 r_j/√N ≤ 512/√N,
    ∑_{N≤i<2N} √i a_i² ≤ 1024√2 r_j.                                (1)

This pays for the first failure, even if no movement occurred. Both b and m/N≤N^{−3/8}+1/N are dyadically summable. The cap alone does not prove summability in the last line.

2. Conditional shadow audit (shadow-excursions.md:34–60). For each dyadic N, start y_N=x_N and, for the entire tail, minimize a_i F(w)+‖w−y_i‖²/2 over w∈D to define y_{i+1}. This is analysis only, with the steps actually made on x. Strong convexity gives uniqueness, and compactness and continuity give continuous dependence on (a_i,y_i) by subsequences. Thus y_{i+1} is ℱ_i-measurable, including the identity at zero. Comparison along a segment to any w∈D, dividing by its fractional length and taking that length to zero, gives

    ‖y_{i+1}−w‖² + ‖y_{i+1}−y_i‖² + 2a_i(F(y_{i+1})−F(w)) ≤ ‖y_i−w‖².   (2)

F(y_i) is nonincreasing. Pathwise, using w=y_s before r gives ‖y_r−y_s‖≤‖x_N−y_s‖ for N≤r≤s. This future choice is never used for conditioning. Instead expand the projected step against y_{i+1}, apply conditional support and the raw bound, then (2) with w=x_i:

    E_i‖x_{i+1}−y_{i+1}‖²
      ≤ ‖x_i−y_{i+1}‖² + 2a_i(F(y_{i+1})−F(x_i)) + 2a_i²
      ≤ ‖x_i−y_i‖² − ‖y_{i+1}−y_i‖² + 2a_i².

For R_j=sup_{s≥N}‖x_s−y_s‖ and Q_j=E∑_{i≥N}a_i², mask increments up to a finite horizon by no distance >u through i, retaining the crossing update. The initial square is zero. Send the horizon to infinity and integrate the resulting bound:

    P(R_j>u) ≤ min(1,2Q_j/u²),       E R_j ≤ 2√(2Q_j).                (3)

By the ordinary cap in (1), Q_j≤512 N^{−1/2}/(1−2^{−1/2}); hence ∑_j E R_j<∞ without any success assumption.

3. Actual-tail transfer (shadow-excursions.md:62–78). For the eight unit directions U spaced by π/4, put p_N(u)=inf_{s≥N}⟨u,x_s⟩ and W_j=∑_{u∈U}(p_{2N}(u)−p_N(u)). Each increment is nonnegative; ∑_j W_j≤8√2 by telescoping on the same actual path. These countable infima are purely pathwise.

Take t attaining D_j and write d=‖y_t−x_N‖≥D_j−R_j. If d=0 then D_j≤R_j. Otherwise for s≥2N set v_s=y_s−x_N. The preceding contraction gives d≤2‖v_s‖, even at t=2N, and 2⟨v_r,v_s⟩≥‖v_r‖² for 2N≤r≤s. The directions lie in an arc of width at most π/2: center angles at any one of them, then all lie in [−π/2,π/2] and pairwise differences there are at most π/2. Use infimum and supremum for an infinite tail. A grid point within π/8 of the midpoint gives ⟨u,v_s⟩≥cos(3π/8)d/2≥d/8 for all s≥2N. Hence p_{2N}(u)≥⟨u,x_N⟩+d/8−R_j whereas p_N(u)≤⟨u,x_N⟩. It follows that

    D_j ≤ 8W_j+9R_j.

Thus E∑D_j<∞, E∑r_j<∞ and E∑√i a_i²<∞ by (1). Telescoping different shadows' own supports instead would be invalid. Neither turns inside a block nor a stalled clock need an extra assumption.

4. Relative accuracy (shadow-excursions.md:80–89). Now, and not from the cap alone,

    ∑_j Q_j/b_j² = E∑_{i≥2} a_i² ∑_{j≥1:2^j≤i} 2^{j/2}
                  ≤ E∑_{i≥2} √i a_i² /(1−2^{−1/2}) < ∞,

where b_j=2^{−j/4}. Apply (3) at u=ε b_j and first Borel–Cantelli over rational ε>0: R_j/b_j→0 a.s. For the probes let ḡ be the realized mean of their conditional means. All support at the unchanged x_N, so ḡ∈∂F(x_N). Conditional orthogonality of the differences G_i−g_i gives E_N‖T−ḡ‖²≤2/P, irrespective of adaptation. Thus P(‖T−ḡ‖>b/8)≤128/(Pb²), summable over dyadics. We do not replace ḡ by E_N T. Work henceforth on the probability-one event where eventually both R_j≤b/4 and the probe bound hold, and R_j/b→0.

5. Local coefficient instead of the square diameter. Let z=Π_S(x_N) and δ=‖x_N−z‖. The minimizer set is nonempty compact convex; z is continuous in x_N and used only for analysis. For all large N, Jm/N≥1/2−m/N≥1/4. Set H=h(y_{2N}).

   (a) Closed: H≤h(x_N)≤⟨ḡ,x_N−z⟩≤3bδ/8.

   (b) Open: for any executed prefix l≥1 write q=lm/N. All post-step shadow gaps through t_l are at least H, and the step sum through t_l−1 is 32q/b. Summing (2) yields

    (64q/b) H ≤ δ²−‖y_{t_l}−z‖² ≤ min(δ², 2δ‖x_N−y_{t_l}‖).           (4)

The last bound follows by expanding the square. If a test fails, take that prefix, including a failure at l=J. By (G) and R_j≤b/4,

    ‖x_N−y_{t_l}‖ < 2q−b/4+R_j ≤ 2q.

Thus H≤bδ/16. The margin cancels the noise before division by q; no R_j/q estimate is assumed. If no test fails, take l=J. Then H≤bδ²/16≤(√2/16)bδ. This also handles δ=0 by (4) without dividing by δ. Empty early caps do not enter the asymptotic argument.

   (c) The same shadow is defined after 2N, with nonincreasing objective. Lipschitz transfer therefore gives the simultaneous bound

    sup_{t≥2N} h(x_t) ≤ H+R_j ≤ (3/8)b dist(x_N,S)+R_j.               (5)

In particular no exit after the block, probe, remainder, or next-block first update is discarded. The fixed diameter in AS10:91–97 was sufficient for big-O, but keeping it in (4) would lose the vanishing factor.

6. Bootstrap without a rate assumption. Since δ≤√2, (5) first implies h(x_n)→0. If dist(x_N,S) did not tend to zero, compactness would give a limit point away from S with zero gap, contradicting continuity. Thus the right side of (5) is o(b). For 2N≤n≤4N, n^{1/4}b≤√2. These windows cover every late index. This proves the claim at L=1. In general

    0 ≤ h(x_n)/B_n = n^{1/4}h(x_n)/L_n^{1/4} ≤ n^{1/4}h(x_n)/L₁^{1/4}.

A bounded limit is strictly positive and only changes scale; arbitrarily slow divergence already follows from AS10 big-O. There is no length or spacing restriction on plateaus and no interchange of uncountably many exceptional events. For example, set n_j=2^{2^j}, j≥1, L_n=1 through n₁ and L_n=min(jn/n_j,j+1) on [n_j,n_{j+1}]. Values match at the joins, L_n/n=min(j/n_j,(j+1)/n) on each piece decreases weakly to zero, and the flat parts have unbounded lengths. The proof uses only the positive lower bound to transfer the endpoint.

7. Fixed-instance check of the prescribed-rate distinction. Primary: W. Ou, A. Paudice and X. Wang, Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD, arXiv:2611.24151v1, 18 Nov 2026, https://arxiv.org/pdf/2611.24151v1, data/sources/opw.pdf, 425955 bytes, SHA-256 5993026255fe6d8140f9cd9419d2d12b8ba31a395fc5cc46aa30d61aa002b104. Pages 3–5, (2.1), Assumptions 1–2, Definitions 2.1–2.2; p.10 Assumption 6 and Theorem 4.1: S_fin permits zeros, no deterministic cap; one rectangle instance precedes the policies. The statement excludes a.s. little-o at n^{−1/4}log(e+n)^{−p}, p>0. Appendix E pp.35–38 proves infinite normalized limsup a.s. per policy. Their rectangle and start are not ours. The following checks the square substitution and identifies the only spacing change needed to test a prescribed c_n; neither is asserted as the printed theorem.

   (a) Center the actual square: u=x^{(1)}−1/2, v=x^{(2)}−1/2, so the start is (1/2,−1/2) and each projection clips at ±1/2. Use OPW §3.1 p.7, Lemmas B.9–10 pp.21–22 and (E.1)–(E.3). Write ρ_j=2^{−3j}, A_j=4 exp(2^{j²}) for the original inverse-log comparison, β_j=ρ_j/A_j, T_j=⌈A_j⁴⌉. For any prescribed positive c_n→0 one can instead increase A_j deterministically, strictly increasing and at least these original values, until c_{T_j}≤ρ_j³ at each j. Fix the entire sequence before draws, independently of any policy. Set ψ(0)=0, ψ=β_j on [ρ_j/2,2ρ_j], ψ=β₁ beyond 2ρ₁; on [ρ_j/4,ρ_j/2] interpolate from β_{j+1} to β_j with 3s²−2s³, s=4w/ρ_j−1. These pieces meet since 2ρ_{j+1}=ρ_j/4. Slopes on transitions lie in [0,6/A_j]⊂[0,1], and continuity at zero follows from β_j→0. Thus 0<ψ(w)≤min(w,β₁) for w>0. Put φ(v)=∫₀^{|v|}ψ(w)dw and F=(|u|+φ(v))/2 globally. It is convex, Lipschitz constant at most √(1+β₁²)/2<1, minimum zero at the center.

   (b) Use exactly the step-visible OPW kernel (E.4)–(E.7). Put e_k=√k a_k², b'_k=min(1/2,e_k), d_k=√(1+∑_{i≤k}b'_i), s_k=min(1/2,√d_k k^{−1/4}), π_k=min(1/4,a_k²/(2s_k²)). Conditionally draw J_k=+1,−1,0 with probabilities π_k/2,π_k/2,1−π_k and independently ξ_k uniform on [1/2,3/2]. Return (sgn(u_k)/2+J_k s_k/a_k, ξ_k φ′(v_k)/2), with zero quotient at zero step and sgn(0)=0. The global supporting mean follows by symmetry and E_i ξ_i=1. The conditional raw bound is 1/4+1/2+13/48=49/48<2 including zeros. Since zero is interior and v₁≠0, hitting v=0 from v≠0 needs exactly one multiplier value at a positive step, conditionally null; the countable no-hit event has probability one.

   (c) On ∑e_k=∞, d_k→∞ and b'_k/d_k≥d_k−d_{k−1} with d₀=1. As s_k²≤d_k/√k, π_k≥b'_k/(2d_k). At least one of the two projected shock signs leaves |u_{k+1}|≥s_k: choose the sign increasing the magnitude of the pre-shock proposal, and clipping preserves the threshold s_k≤1/2. Thus the next-state hit has conditional probability ≥π_k/2. For any starting index, mask these probabilities by no hit so far from that index; the expected masked sum is at most one by counting the first hit. This proves recurrence on divergence without conditioning on future steps (OPW p.18 B.1, pp.36–37 E.8–E.11; research/proofs/marked-recurrence.md:15–19). Along hits, (k+1)^{1/4}h(x_{k+1})≥min(k^{1/4}/2,√d_k)/2→∞.

   (d) On ∑e_k<∞, a_k→0 and ∑_{k<n}a_k=o(n^{1/4}) by Cauchy–Schwarz on a tail with weights √k, using ∑_{k<n}k^{−1/2}≤2√n, then sending the tail start to infinity. Eventually w_k=|v_k|>0 updates without projection to w_k−η_kψ(w_k), η_k=a_k ξ_k/2≤1/2. The clock C(w)=∫_w^{1/2}ds/ψ(s) increases by at most 2η_k≤3a_k/2 since ψ(w_{k+1})≥ψ(w_k)/2. Its value at this late start is finite, hence C(w_n)=o(n^{1/4}). The upper limit 1/2 still covers every [ρ_j,2ρ_j]. Thus C(ρ_j)≥A_j, T_j^{1/4}/A_j→1, w_{T_j}>ρ_j eventually, and

    T_j^{1/4}h(x_{T_j}) ≥ T_j^{1/4}ρ_j β_j/4 ≥ ρ_j²/4.                (6)

This is precisely the shrinking coefficient in OPW (E.12)–(E.13) p.38. By (E.2), log(e+T_j)≥4·2^{j²}, so every positive log power makes the certificate diverge, but p=0 does not. With the prescribed spacing it instead suffices to divide by c_{T_j}, giving at least 1/(4ρ_j)→∞. The two cases use one and the same pre-draw instance, including against private mixtures. Taking c_n→0 after seeing a realized rate would reverse the quantifiers. In particular the AS10 rule can have normalized error tending to zero on this very instance while missing each positive inverse-log power. No lower witness is needed inside the admissible class.

## Integrator check

I summed the shadow inequality to a nearest minimizer at the dyadic start rather than using the diameter. At a failed prefix the noise must be canceled by the test margin before division by its length. The support charges telescope only on the actual path. Their summability even makes the dyadic starts Cauchy; the initial vanishing gap places their limit in the minimizer set. This makes the factor in the full tail estimate vanish. For the converse, an index chosen using the realized path would be invalid. The prescribed multiplier fixes all plateau times first, and no conditioning on the future energy event enters the shock argument. This is not a lower bound at the constant profile.
