# What exact contraction buys in the feedback proof

[Decision and sources](../experiments/colt-square-counter-dependency-cut.md#review-adaptive-sgd) · 31 December 2026 · Level 2. File locations and PDF pins refer to registration `e32cba828a8fc6606347ffaaae3b343edf147df8`.

No direct implication of the full observed-motion charge from the specified primaries. There is, however, a short inheritance of its geometric core. Daniilidis–David–Durand-Cartagena–Lemenant (DDCL) already prove a quantitative loss of width between two tails, not just finite length. Given summable absolute tracking errors, two width comparisons suffice. Do not claim the width argument, self-contraction, or the planar grid as a new rectifiability result.

What remains is to earn that tracking budget on the actual, predictably stopped run, transfer the charge across restarts, and convert observed displacement into paid steps including a possible failure. Actual iterates, even dyadic starts and the endpoints of restarted comparisons, need not satisfy even the rough triple condition eventually. Conversely, a stationary trajectory alone cannot price the steps. These are failures of direct applications, not counterexamples to the charge.

Precisely, for the one rule below, fixed before the instance, for each admissible fixed objective and protocol separately, with expectation over the resulting run,

    E Σ_{j≥1} D_j < ∞,       E Σ_{i≥1} √i a_i² < ∞,
    D_j = max_{N≤s≤2N} ||x_s−x_N||,   N=2^j.

The nonnegative sums are therefore finite almost surely per instance. No assertion about total variation of all iterates, arbitrary feedback rules, a prescribed rate, global priority, or manuscript readiness. Target: research/paper/adaptive-sgd/README.md:9,21; research/proofs/shadow-excursions.md:14–78, adaptive-endpoint.md:19–64, adaptive-separation-review.md:15–41,85–103. The former AS12 review at research/experiments/burst-suffix-prediction-separation.md:261–275 left this specific attribution open.

## Argument

D, T and O denote the cited PDF versions. For example D9.18–20 means page 9, nonempty lines 18 to 20 in layout extraction.

1. Strongest geometric objection. D = 1211.3227v1.pdf, Daniilidis, David, Durand-Cartagena & Lemenant, Rectifiability of Self-Contracted Curves in the Euclidean Space and Applications, arXiv:1211.3227v1, 14 Nov 2012, D1.1–4. In finite-dimensional Euclidean space the interval map need not be continuous or injective; length is the supremum of finite ordered sums, W the average projection length (p.5 (2.2), Def. 2.1). For all ordered triples require d23≤d13 (Def. 2.5, D6.18–24). Thm 3.3, D9.2–6, gives length ≤ C_n W(cl conv image). A discrete exact sequence qualifies via a step function, not by assuming arbitrary linear interpolation preserves the condition.

   More importantly, for the closed convex hull Ω(z) of the tail from z, their proof establishes

       ε_n ||z'−z|| ≤ W(Ω(z))−W(Ω(z'))     (z before z').                 (A)

   See Claim 1 (3.6), D9.15–30; Claim 2 (3.9)–(3.11), D10.3–23; (3.12) and integration D11.11–20. This is not just a proposed sufficient condition: the half-space (3.17), nonobtuse secants (3.21)–(3.22), perturbed directions and hemisphere argument (3.23)–(3.26) on pp.12–14 close Claim 2. In checking the final normalization after (3.26), divide the scalar product by √(1+δ²) as in (3.14); even 3^(−2n)/√(1+δ²) ≥ 3^(−3n)=δ suffices. The planar check below avoids any dependence on that last display's typography.

   D21.27–46 (4.19)–(4.20), D22.2–31 Lemma 4.15 and Prop. 4.16: finite real convex f bounded below on R^n, positive parameters in (0,1], exact implicit minimizations. Projection onto the next sublevel gives (4.22) and polygonal self-contraction. Thm 4.17, D22.34–40 and D23.2–10, prices one proximal path by distance to its limit. Our indicator constraint, zeros and possibly large early steps are not literally that setup. The variational argument in step 5 covers them. Adaptation itself is not an obstacle to pathwise geometry once the steps have been realized.

2. Strongest rough alternative. T = 2504.03362v2.pdf, Durand Cartagena & Tyson, Metric Spaces with Small Rough Angles and the Rectifiability of Rough Self-Contracting Curves, arXiv:2504.03362v2, 30 Apr 2025 stamp, May 2 title date (T1.1–4,32). Def. 4.1 (4.1), T24.48–51, T25.2–12: for every ordered triple d23≤d13+λd12, not an additive tolerance. Finite ordered fragments are allowed; remove constant stretches, not excursions. Reverse order gives self-expansion. Use (4.1), not the inconsistent unnumbered λd13 on T28.29–30: the red/blue test T30.33–35 and reversed (4.25) T37.24–28 use the former convention.

   SRA(α) requires d(x,y)≤max{d(x,z)+αd(z,y),αd(x,z)+d(z,y)} for all permutations (p.5 (2.1)). SRA-free means a uniform cardinality bound on such subsets; Euclidean space qualifies by Remark 2.4, Prop. 2.7 and Cor. 2.8, pp.5–7 (angle bound and existence of a larger angle in sufficiently large sets). For 1/2<α<1, Thms 1.3 and 4.6 (T4.24–26, T26.37–39) give a positive threshold λ₀ and length ≤ C′ diam for bounded rough self-monotone curves, −1≤λ<λ₀. Precisely for finite lists use Def. 4.11 and Thm 4.13 (T27.27–42, T28.2–13): fix K exceeding the SRA bound; with its same λ₀(α,K),C(α,K), length is at most C times the first-to-last distance or else a forbidden K-subset exists.

   Proof check: reverse to expanding order; bounded turning (Lemma 4.4), Prop. 4.17 and Ramsey selection give a medial subset and a monochromatic triple set; Prop. 4.18 rules out the blue case by (4.11)–(4.12), and the red case supplies the remaining SRA inequalities (pp.29–31, (4.9)–(4.10)). In Prop. 4.17 the weighted finite-set potential (4.16)–(4.17) incurs λ times distances of moving indices via Lemma 4.22 (4.25); the other pieces use bounded turning (pp.35–38). Their sum costs at most m C₁ λ L, absorbed at (4.19)–(4.21), T33.26–36, T34.28–37,58–68, T35.2–7. This is not an estimate for arbitrary accumulated noise at each restart. This is why one needs a comparison path instead of applying the theorem directly to the observations.

3. Stochastic control. O = opw.pdf, Ou, Paudice & Wang, Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD, arXiv:2611.24151v1, 18 Nov 2026 (O1.1–6). Assumptions 1,2,6, (2.1), Def. 2.1 (O3.30–39, O4.1–20, O10.19–22) admit our projection, filtration and conditional raw bound σ²=2; S_fin allows zero, S_α does not. Thm 4.2 (O10.35–41) proves almost-sure little-o at (k+t₀)^(−1/4) log^(1/2+η)(k+t₀), η>0, using a deterministic positive schedule. Projected drift (4.2) transfers with random steps inside expectations; (4.3) prices step times gap, not movement. Lemma B.7 (O20.11–41) uses the current proximal competitor before conditioning and permits predictable zeros. But (4.4) and O12.27–58 invoke B.3 (O18.22–48) with positive deterministic θ_k=Γ_k and summable normalized errors. Substituting the stopped a_k fails that hypothesis and the increment bound for increasing k^(1/4) at probes. Removing the log in B.11 (B.19)–(B.22), O22.18–54, makes r_{k+1}Γ_k²/λ_{k+1} of order 1/k and r_kλ_k constant. For λ_k proportional to k^(−1/4), the analogous raw-moment upper budget for the stopped rule already requires the √k-weighted squares we seek. This is a failed substitution, not a lower bound.

   The opposite direction in Thm 4.1 (O10.24–29) uses one rectangle and p>0. Appendix E (E.3)–(E.11), pp.35–37, calibrates recurrent shocks on divergence of the weighted squares; on convergence (E.10),(E.12)–(E.13), pp.37–38, leave a shrinking ϱ_j²/4 certificate before log amplification. This split does not prove finite expected energy for this policy on every square instance.

4. Freeze the rule and the bill. Start at (1,0) in D=[0,1]². F is globally convex and Euclidean 1-Lipschitz. Given the pre-reply field ℱ_i containing history, x_i and the committed finite a_i≥0, G_i is available by ℱ_{i+1}, g_i=E_iG_i∈∂F(x_i) globally and E_i||G_i||²≤2. The protocol may see the step, not future private coins. No IID assumption. Use only x_{i+1}=Π_D(x_i−a_iG_i), including paid zeros. Set a₁=0. In [N,2N), b=N^(−1/4), P=N/2, m=ceil(N^(5/8)), J=floor(P/m), t_l=N+P+lm. Take P zero-step probes; open iff the norm of their average reply exceeds b/4. If open run whole m-call chunks at a=32/(Nb), testing after each, even J. Continue only if ||x_{t_l}−x_N||≥2lm/N−b/4. Pay zeros on closure, after failure and for the remainder. Thus the test cannot set the step into its own observation.

   If C chunks ran and r_j=Cm/N, prefix C−1 passed for C≥2. For C≤1 use r_j≤m/N. In all cases

       r_j ≤ min{1/2, D_j/2+b/8+m/N},
       Σ_block a_i² = 1024 r_j/√N ≤ 512/√N,
       Σ_block √i a_i² ≤ 1024√2 r_j.                                  (B)

   The m/N term includes the whole possibly failed chunk. The ordinary cap alone permits a constant normalized bill each block. Neither opening nor the unobserved number C is used in a conditional drift calculation.

5. Earn an absolute error budget. For each start N separately set y_N=x_N and y'=y_{i+1}=argmin_{w∈D}(a_iF(w)+||w−y_i||²/2) forever, using the real steps, not a policy rerun on y. Compactness, continuity and uniqueness imply continuous dependence by subsequences, hence y' is ℱ_i-measurable; a_i=0 gives the identity. Comparing to y'+τ(w−y'), using convexity, dividing by τ and sending τ down to zero gives

       ||y'−w||²+||y'−y_i||²+2a_i(F(y')−F(w)) ≤ ||y_i−w||².             (C)

   F(y_i) never increases. Apply (C) to a future y_s only pathwise to obtain every exact ordered triple on this shadow. For stochastic tracking instead expand projection against y', condition and use support at x_i. The upper bound is ||x_i−y'||²+2a_i(F(y')−F(x_i))+2a_i². By (C) at w=x_i this gives

       E_i Z_{i+1} ≤ Z_i−||y'−y_i||²+2a_i²,   Z_i=||x_i−y_i||².

   For u>0 multiply increments through any finite horizon by 1{max_{N≤s≤i} Z_s≤u²}. This includes the crossing edge, and the stopped square starts at zero and is nonnegative. Increasing horizons and integrating the resulting tail bound gives, for R_j=sup_{s≥N}||x_s−y_s||,

       P(R_j>u) ≤ min(1,2Q_j/u²),   E R_j ≤ 2√(2Q_j),
       Q_j=E Σ_{i≥N}a_i² ≤ 512 b²/(1−2^(−1/2)).

   Split the integral at √(2Q_j), with zero immediate. Thus Σ E R_j<∞ from the ordinary cap alone. Not R_j=o(b) yet. Conditioning on the entire step schedule, a future maximizer, or the test outcome would not justify the drift.

6. How much of the transfer is inherited? Let A_s=W(cl conv{x_i:i≥s}) and B_s the corresponding width for this one shadow. Every directional supremum and infimum differs by at most R_j between paired tails, so |A_s−B_s|≤2R_j for s≥N. These are pathwise quantities (countable extrema, bounded directional integral). Choose t attaining D_j, put d=||y_t−x_N||≥D_j−R_j. By DDCL (A) and inclusion of tails,

       ε₂ d ≤ B_N−B_t ≤ B_N−B_{2N} ≤ A_N−A_{2N}+4R_j.                 (D)

   This is the short competing derivation. The A terms telescope on one actual run, with sum of drops at most √2. Reusing a fresh diameter bound for each shadow would sum a constant infinitely often; identifying B_{2N} with the next shadow's initial width would omit restart error. Even a fixed initial shadow uniformly close by R₁ would charge the same error infinitely often under a naive termwise comparison. Equation (D) pays only once per dyadic start.

   Check the precise manuscript constants independently of DDCL's dimension constants. For d>0 every s≥t has v_s=y_s−x_N of length ≥d/2 by the triangle inequality and self-contraction. For t≤r≤s, 2⟨v_r,v_s⟩≥||v_r||² by squaring the same triple, as in DDCL (3.22). Directions occupy an arc of width ≤π/2: unwrap about any one into [−π/2,π/2] and use all pairwise products, taking infimum and supremum. Within π/8 of the midpoint each projection is ≥cos(3π/8)d/2≥d/8. This arc of test directions has 1/8 of the circle, giving (A) here with ε₂=1/64. Alternatively one of the eight fixed grid directions works. With p_s(u)=inf_{i≥s}⟨u,x_i⟩ and W_j=Σ_grid(p_{2N}(u)−p_N(u)), that direction gains ≥d/8−R_j since the start coincides. Other gains are nonnegative. Hence D_j≤8W_j+9R_j and Σ W_j≤8√2. For d=0 use D_j≤R_j. This covers a turn, t=2N, and perpetual stalls. The grid sum is not DDCL's integral.

   Either bound gives E Σ D_j<∞. Apply (B), using m/N≤N^(−3/8)+1/N and dyadic summability of b, to obtain the energy claim. Only afterwards can one sum Q_j/b² by reversing the nonnegative sums and bounding Σ_{2^j≤i}2^(j/2)≤√i/(1−2^(−1/2)). Relative tracking is not a premise.

**Falsification on the registered rule.** Take F(u,v)=v/2, ordinary reply (0,1/2); vertical projection pins v=0 and all gates open. For each k≥1 set N=2^(8k), d=N^(−3/4). In blocks M=N,2N,4N only, on the last update of the first chunk add a fresh fair horizontal sign times s/a_M, with s=d,d,2d respectively and a_M=32M^(−3/4). These are fixed calendar calls with deterministic amplitudes. The global mean is unchanged; (s/a_M)²≤1/32, raw moment ≤9/32. Every such first chunk exists; Jm/M≥1/2−m/M>1/4 for M≥256, so even the last threshold exceeds the displacement ≤2d. A failure occurs, and there is no further horizontal motion in that block. Total possible left travel is ≤Σ4d=4/63, so no lower clipping.

On signs +,+,− (probability 1/8 independently per group), from horizontal start X the next three dyadic starts are X−d, X−2d, X. These distinct points have d23=2d, d13=d12=d: (4.1) requires λ≥1. Including X at the beginning also rules out the reverse orientation by a nonconstant return. Such groups occur infinitely often almost surely by independence. The same three values occur at the corresponding failed test points. Each exact shadow here is constant at its own start, so its individual length is zero; concatenating the restarted shadow endpoints reproduces the bad triples. Deleting adjacent stalls cannot fix this.

## Attribution and limits

Daniilidis et al. (arXiv:1211.3227v1, proof of Theorem 3.3, (3.6)) already charge exact tails by mean width. Durand Cartagena and Tyson (2504.03362v2, Definition 4.1) require a relative triple test. Ou, Paudice and Wang (2611.24151v1, Theorem 4.2 and Lemma B.3) do not price this feedback rule. Credit only the stochastic transfer and spending argument as candidates.

Independent reconstruction. Reconstructed the one-step projected versus proximal comparison before each reply, not conditional on the realized schedule. The ordinary dyadic energy cap suffices for the stopped maximum. Since cos(3π/8)/2 exceeds 1/8, one of eight supports gives D_j ≤ 8W_j + 9R_j on actual tails. Charging the last successful prefix plus m/N covers even a first failure. A legal reversal requires relative constant at least one.

Not a new endpoint or length theorem. A direct stochastic implication elsewhere or a failure of predictable accounting could erase the residual. No uniform rate multiplier or enlarged domain.

Hermes (gpt-6.3-astra) assisted in deriving, challenging and drafting the argument. An AI integrator reconstructed the proof, checked primary passages and revised scope and attribution. These are informal checks, not external, human, formal or priority verification.
