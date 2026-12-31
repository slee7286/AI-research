# The blind price at growing paid contact

31 December 2026 · [Registered test, independent review and AI credit](../experiments/notice-safe-paid-proof-recovery.md#review-reward-blind-rl) · Source b83bd390112ac93107b1565b01204c3a90f7bd78. Written level 2 for the scoped statements below. No formal, priority or human clearance.

In the registered shared-route experiment the minimum hard blind cap satisfies

    B_D = (1/(2 ln 2) + o(1)) D ln D.

In fact, for natural logarithms, put L=ln D, w=ln L, a=1/2, b=1/L and

    λ = ln((1−b)/b),   q = ln(2(1−b))/λ,
    C = kl(q || a) = kl(q || b),

where kl is binary relative entropy. The proof gives the more precise bracket

    ln m − w/2 − (ln w)/2 − O(1)  ≤  C B_D/D  ≤  ln m − w/2 + 3 ln w + O(1).       (1)

Keep C at its D-dependent value in (1). It tends to ln 2, but replacing it by the limit in (1) is not justified. The leading coefficient is about 0.72134752. In contrast to fixed-m equality, the affordable probability of an unresolved route is now on the scale 1/m, not an inverse iterated logarithm.

Quantifiers: for every sufficiently large integer D take K=D, m=⌊√D⌋, d=d* the unique interior root of the m-slot paid half-tie error A₀(d)=1/10, and ε=d/4. Nature fixes I,j∈[D] and the entire μ∈[0,1]^(D×2) before any randomness. At (i,k) the gate opens to k at rate a if i=I and b otherwise. On opening, action u gives a fresh Bernoulli state of mean μₖᵤ. Only success in j pays. The learner commits jointly to its blind list before seeing any observations; it can react within an episode, see states, then learn j, reuse trajectories and adapt in paid play. Both caps count blanks. For each triple separately, probability of fresh expected value loss strictly greater than ε must be ≤1/10, integrating the returned policy's deployment randomness. The lower bound is for every such learner, the upper is one learner per D for all triples. No simultaneous guarantee, sequential blind exploration or general MDP claim.

## Main proof

1. **Paid experiment and uniform scale.** On a task opening take a fair action and record 2Y−1 on action 1 and 1−2Y on action 2. The resulting sign has mean θ=μⱼ₁−μⱼ₂ even with arbitrary baseline. Aiming at (I,j) gives iid slots of law Pθ=(1/2,(1+θ)/4,(1−θ)/4) on blank,+,−. Deployment there with action-1 probability x has loss ℓ(θ,x)=[θ⁺(1−x)+(−θ)⁺x]/2. Let W sum m slots, blanks zero, A₀(t)=Pr_t(W<0)+Pr_t(W=0)/2, h(t)=Pr_t(W=0), and δ=.1, s=.9.

   We use the exact zero-supply rule at the root, not a neighborhood or remainder estimate. [Moving contact](moving-contact.md), lines 49–74, 76–90, 92–145 and 153–155, proves uniqueness and feasibility at each m≥13: the jittered reflected inverse has failure A₀(d) on d/2<|θ|≤d, and its reflected inequality (5) controls larger contrasts. The central-cell ratio and the two velocity endpoints are essential; the two-point test alone is insufficient. See also the separate straight-cutoff proof at the end of this note. We may therefore use one paid-word kernel K_m of worst failure ≤δ for each such m. The finite identity is applicable along this sequence; neither the fixed-m derivative in that note nor research/proofs/critical-risk.md:7–15 is being used as a uniform bound.

   To see the scale directly, the likelihood ratio of the ±t words is ((1+t)/(1−t))^W, so TV(P_d^m,P_{−d}^m)=1−2A₀(d)=.8. Their one-slot affinity ρ=(1+√(1−d²))/2 is at least 1−d²/2. Cauchy–Schwarz on the sum and difference of square roots gives TV²≤1−ρ^(2m)≤m d². Conversely E_d W=md/2, Var_d W≤m/2, so .1≤Pr_d(W≤0)≤2/(md²). Thus

       16/25 ≤ m d² ≤ 20.                                                    (2)

   In particular ε→0 and gate mistakes costing a fixed amount force failure. Only the alternative cutoff check uses the sharper root certificate m d²<24/7.

2. **What an arbitrary blind list can buy on the terminal test.** Fix a single d<t<1. Draw I,J independently uniformly and a single fair sign σ, all before the list, and set μ_J=((1+σt)/2,(1−σt)/2) and every other pair fair. This averages legal fixed instances. No parameter is fitted to the realized list, paid data, or exposure. On these tables any returned policy can be improved for analysis by moving its mass aiming at J to route I, preserving each forced-open action, and filling unused mass with action 2 at (I,J). The extracted x is the original mass aiming at J and choosing 1 if forced open. It is parameter-free, and success implies success for ℓ. The acceptable x intervals for ±t lie strictly on opposite sides of 1/2. Also if total root mass on I is ≤1/2 the value is ≤(a+b) max_u μ_Ju/2, hence loss ≥(a−b)/4>ε eventually. Success thus requires decoding I by largest root mass, with a fixed tie convention. These are joint necessary conditions, not independent events (critical-risk.md:17–33).

   Pad the list to n with ignored preassigned slots. Condition on I,J, the independent policy tape and blind gates. The roots are fixed given the tape. Let H be the number of openings to J, N the number of probes of route I and X its openings. Gate information, including H, is independent of σ. Give the analyst H independent signs of mean σt for the blind task openings plus an independent full m-slot paid word. For the chosen action invert the sign coding on each task opening, and use fresh fair states elsewhere. For each paid request keep a word opening on I, and on a wrong route thin it at rate b/a. Choose actions before exposing terminal states. This simulates any adaptive paid strategy by successive conditioning, including relabeling, early stopping and ignored slots. Other random bits do not inform σ. In particular conditioning here is not conditioning on a paid success event.

   Let A^{[k]}(t) be equal-prior test error with the full word and k extra signs. Majority with half ties is optimal. With r signs, adding one lowers error by t/2 times the tie probability: for even r only ties matter and for odd r the two changes from ±1 cancel by the odds (1+t)/(1−t). Average over the word's sign count. The tie probability after k extras is at most h(t): with v=√(1−t²) cos u and u uniform on [0,π], it is

       E_u [ ((1+v)/2)^m v^k ] ≤ E_u [ ((1+v)/2)^m ] = h(t).

   Indeed E v^r is exactly the r-sign tie probability by the even cosine moments (zero for odd r), and the paid factor is nonnegative. Moreover h(t)≤h(0)=binom(2m,m)/4^m=O(m^−1/2) by conditioning on sign count and the central binomial bound. Consequently, simultaneously for every integer k≥0,

       0 ≤ A₀(t)−A^{[k]}(t) ≤ k t h(t)/2.                                   (3)

   This finite-count argument from moving-contact.md:31–45 handles exceptional huge blocks as well as single signs. Slotwise averaging gives E H=n v_D/D with v_D=b+(a−b)/D, and E N=n/D. For n=O(DL), (2)–(3) at the limiting t=d allow only O(1/m) average surplus. Granting free success whenever H>0 would lose this scale.

3. **Uniform joint bound including paid search.** Let F be any event determined by I,J, the exogenous design and blind gates on which the prefix likelihood against the all-b null is ≤1. Keep the same table, learner, labels and prior in the null. On Fᶜ, conditional on the ancillary variables above, success is bounded by the best sign-test success. By (3) its unconditional contribution is at most

       (1−A₀(t)) Pr(Fᶜ) + (t h(t)/2) E[H 1_{Fᶜ}].

   On F instead run an all-b paid continuation from the real prefix with the same learner coins and terminal laws. Let S contain the paid routes tried there and the final decoded route, so |S|≤m+1. Couple real and simulated play until the first request of I, including the choice to make that request. If there is no such request their outputs agree. Hence real success implies I∈S. Under an all-b prefix as well, S is independent of I even when it uses signs and J. In changing just the prefix law the terminal kernels and continuation cancel; the density is

       (a/b)^X ((1−a)/(1−b))^(N−X) = exp{λ(X−qN)}.                            (4)

   Thus Pr(success,F)≤(m+1)/D. This uses the null continuation of research/proofs/list-constant.md:15–21, not an exponential likelihood bound for m additional openings. Adding the two contributions, imposing feasibility and only now taking t↓d for this fixed D gives

       s Pr(F) ≤ (m+1)/D + (d h(d)/2) n v_D/D.                              (5)

   At t=d the intervals touch and x=1/2 works for both; we took the limit of the bound, never tested that pair at contact. No independence of sign success and route success was assumed. At n≤2DL the right side is O(1/m); larger n already exceed the required lower bound.

4. **Pricing the low-likelihood prefixes.** Use F={X≤qN}. For large D, b<q<a, q∼(ln 2)/w. The equality of the two divergences follows by expanding (4) at X=qN, and C=ln 2+q ln q+(1−q)ln(1−q)→ln 2. Write α=ln((1−q)/q), β=λ−α. For p_r^N(x)=Pr(Bin(N,r)=x), z=x−qN, direct division gives

       p_a^N(x)=p_q^N(x) exp(−CN+αz),    p_b^N(x)=p_q^N(x) exp(−CN−βz).        (6)

   We need constants uniform as q→0. For q≤1/2, max_x p_q^N(x)≲(1+Nq)^−1/2 and p_q^N(⌊Nq⌋)≳(1+Nq)^−1/2. For the upper bound use Fourier inversion and |1−q+qe^{iu}|^N≤exp(−2Nq(1−q)sin²(u/2)), integrating with sin(|u|/2)≥|u|/π for |u|≤π; also use the trivial bound one. For the lower, Chebyshev puts at least 3/4 of the mass within 2√(Nq) of the mean for N>0. A mode is ⌊(N+1)q⌋, at most one above ⌊Nq⌋, and the adjacent upward mass ratio from ⌊Nq⌋ is at most 1/(1−q)≤2. The case N=0 is immediate.

   Conditional on I and tape, X∼Bin(N,a). The cell ⌊qN⌋ has z>−1. Since e^{−α}≍1/w,

       Pr(F) ≳ w^−1 E[exp(−CN)/√(1+qN)]
             ≥ w^−1 exp(−Cn/D)/√(1+qn/D)    up to the same absolute factor.

   Jensen applies because the displayed function of N has convex logarithm. This is where correlated, extremely uneven lists are charged. For n≤2DL the denominator including w is O(√(Lw)). Combining with (5) gives the left side of (1).

5. **A hard list and its terminal reserve.** Set

       T=⌈(ln m−w/2+3 ln w)/C⌉,    M=⌈5L/ε²⌉,    r=⌊DT/M⌋,    p=r/D.

   Then T∼L/(2 ln 2), M≍mL by (2), r≍D/m→∞ and p≍1/m. Give every route T slots. Independently choose a uniform r-subset of columns and give each selected column a disjoint block of M of the DT slots, in any fixed order, leaving the assigned route labels intact. Fill leftovers with column 1 and ignore them for terminal estimation. Precommit fair actions on openings. This is the same-slot subset idea in research/proofs/equality-risk.md:38–59 with a different reserve and route rule. No additional blind budget is used.

   If j was selected, use the sign of its block sum, blanks zero, for a pure choice on the eventual accepted route and j. With the true route for deployment, condition only on the assignment. The independent signed sum has mean θV and variance ≤V, where V is the sum of its opening probabilities and V≥M/L≥5/ε². For |θ|≤2ε either action succeeds; otherwise Chebyshev gives error ≤1/(4ε²V)≤1/20. If not selected, an ideal full paid word at (I,j) uses K_m. Averaging the inclusion probability of this very j, the ideal failure is ≤δ−p/20. No conditioning on route rank, screening success or acceptance was used in the selected-column estimate.

6. **Paid validation without throwing away the true-route block.** Rank routes by decreasing blind openings, breaking ties deterministically. Set k=⌈128L⌉; eventually k≤m/2 and b≤1/8. While the total R spent on rejected routes is ≤m/2 and candidates remain, test the next with k paid episodes at column j. Use fair actions. Reject if the open fraction is below 1/4. On acceptance spend the remaining slots on that route and j. Use that route for deployment; keep *all* m−R paid symbols from it, including the confirming k. If j was not selected, append R private iid draws from the empirical ternary law of those m−R symbols and apply K_m. These draws are computations, not new observations. If the loop ends without acceptance return a fixed fallback. There are never more than m real episodes, including blanks on every rejected candidate; padding can be ignored.

   For analysis pre-generate independent streams per route. The probability that any first k gates would give a wrong classification is ≤D exp(−k/32)≤D^−3 by Hoeffding. Let Z be the number of bad routes ranked before I and R₀=kZ. Compare before conditioning on classification to an oracle that rejects exactly the bad routes and accepts I. On R₀≤m/2 it uses the first m−R₀ independent symbols of the true stream, including its test. It agrees with actual decisions whenever all classifications are right. On R₀>m/2 allow failure. In particular **no** k-slot debit is imposed on the overwhelmingly likely rank-one case, and no successful test is treated as if its conditioned symbols were fresh.

   Given the prefix, for R₀≤m/2 let n′=m−R₀, P=Pθ, and P̂ the empirical distribution of the n′ oracle symbols. In the direction completed word versus true full word, the relative entropy by the chain rule is

       R₀ E KL(P̂ || P) ≤ R₀ E χ²(P̂ || P) = R₀ (|supp P|−1)/n′ ≤ 2R₀/n′.

   The equality follows by summing multinomial variances divided by the probabilities on the support. Zero-probability symbols are never sampled, including at θ=±1. Pinsker gives TV≤√(R₀/n′). Therefore for each triple the actual failure is at most

       δ−p/20 + D^−3 + E min{1,√(2kZ/m)}.                                   (7)

   This charges truncation as well as the reduced information on successful rescues. The bound is uniform in the probability kernel applied to the word. Reversing KL could give infinity.

7. **The rank debit fits inside the reserve.** Given X=x true-route openings, E[Z|x]≤D Pr_b(Bin(T,b)≥x), including worst ties. Use the bound one or Jensen for the square root in (7). Put U=exp(−CT)/√(1+Tq). By the choice of T and q≍1/w,

       U=O(1/(m w^{5/2})),   e^α≍w,   e^{−β}≍w/L.

   For z=x−qT≤1, charge one: by (6) and the upper mass bound the total contribution is O(U e^α/(1−e^−α))=O(Uw). For z>1, (6) gives good mass ≤const·U e^{αz} and bad upper tail ≤const·U e^{−βz}/(1−e^−β). Summing the conditional square-root charges over this unit-spaced lattice gives at most

       const·U √(k D U/m)  Σ_{z>1} exp((α−β/2)z)
         = O(U √L · w^{3/2}/√L) = O(1/(mw)).                               (8)

   Indeed D/m² is bounded, U=O(1/m), and the geometric ratio exp(α−β/2)=exp(3α/2)/√(L−1)=O(w^{3/2}/√L) tends to zero; the first z>1 contributes at most one ratio, regardless of rounding. Thus (7) is ≤δ for every sufficiently large D since p≍1/m. The cap is exactly DT, proving the right side of (1). Since ln m=L/2+o(1), (1) proves the claim. At this construction's cap the uniform success surplus has order 1/m: (7)–(8) attain it and (3) with no route requirement upper-bounds it. No small-m constant or Poisson error term was extrapolated.

## Alternative leading-order arguments

1. **Different lower argument at leading order.** On the full simulated data in step 2, including the labels and learner tape but not σ, let u≥1/2 be the larger posterior sign mass. Conditional success is at most u times the indicator that the largest-mass route is correct. Thus it is at most E u minus half the *unconditional* route error after averaging, even for a policy that sacrifices only histories where its sign decision looks unreliable. Here E u=1−E A^{[H]}(t). On the all-blank event for probes of I, the likelihood is [1/(2(1−b))]^N≤1. By the first-request coupling, even correct decoding there has probability mass ≤(m+1)/D. So route error is ≥E 2^−N−(m+1)/D≥2^(−n/D)−(m+1)/D. Apply (3) and take t↓d. For n≤2DL this forces 2^(−n/D)=O(1/m), giving liminf B_D/(DL)≥1/(2 ln 2). This posterior calculation permits overlap between the two failures instead of assuming disjointness. It also checks the critical direction of (5).

2. **No paid search needed for the leading upper bound.** For any fixed η>0 take T′=⌈(1/2+η)L/ln 2⌉ and the same reserve blocks with T′. Nominate the unique route with ≥h′=⌈2L/w⌉ openings or use a fixed fallback. The true miss is at most 2^−T′ Σ_{x<h′} binom(T′,x)=exp(−(1/2+η)L+o(L)); use h′ ln(eT′/h′)=o(L). A bad pass somewhere costs ≤D binom(T′,h′) b^h′=exp(−L+o(L)). Both are o(1/m). Put all m paid slots on the nomination and compare unconditionally to I; the same p/20 margin works. Let η decrease after taking the limsup. This proof avoids both the rank estimate and empirical completion; it does not prove the finer bracket. In particular a defect restricted to step 6 or 7 would not by itself undo the registered order.

## Direct scalar check at zero supply

This verifies the scalar rule needed in the growing-D upper bound by a different cutoff from research/proofs/moving-contact.md:76–90. We use its paid-cell identities (6)–(8), rederived below, and only the bound (3) from its root certificate (for which we give a second argument), not any neighborhood in m. No claim for perturbed accuracy, extra data, or all small m.

Let m grow, d=d*, A(d)=1/10. The slot law is (blank,+,−) with masses (1/2,(1+t)/4,(1−t)/4), W the sum with blanks zero. Let U be independent uniform on [−1/2,1/2], G(t,z)=Pr_t(W+U<z), A(t)=G(t,0), h(t)=Pr_t(W=0). We use

    16/25 ≤ m d² < 24/7.

The lower bound is from the affinity calculation above. For the upper bound, moving-contact.md:57–74 uses the integral for A in lines 35–43. Indeed the tie after n signs is the mean of v^n for v=√(1−t²) cos u, u uniform on [0,π]. Telescoping sign gains gives A=(t/2) mean[((1+v)/2)^m/(1−v)] for t>0 (absolute geometric convergence). With tan(u/2)=t tan(φ/2)/(1+√(1−t²)), put H=1+√(1−t²) cos φ. Direct substitution gives 1−v=t²/H and du/dφ=t/H. So A is at most half the mean of exp(−mt²/(2H)). If mt²≥24/7, pairing φ and π−φ and applying (4) there gives A<(37+3(1−t²))/400≤.1. For that inequality the two exponentials are bounded above by reciprocals of degree-five positive Taylor sums. After clearing denominators their proposed upper bound minus those reciprocals has positive homogeneous coefficients exactly as in lines 65–74, which may also be checked by interpolation at thirteen distinct rational arguments for degree at most twelve. Thus d→0 with m d² bounded away both from zero and from four.

An independent asymptotic check avoids the polynomial certificate. Test the half-tie risk at t=1.30√(2/m). The m summands have mean t/2, variance 1/2−t²/4 and magnitude at most one. The centered sum in standard deviation units converges to a standard normal by the triangular array CLT (the Lindeberg tails vanish); its uncentered shift in these units tends to 1.30. The probability of equality at the threshold vanishes by sandwiching it in fixed neighborhoods and using continuity of the limit. The limiting half-tie error is Φ(−1.30)<.1: integrating the alternating series for exp(−x²/2) from 0 to 1.30 through the negative term of index 5 gives a lower bound Σ_{j=0}^5 (−1)^j 1.30^(2j+1)/(2^j j!(2j+1)) > 1.0106 > .4√(2π), using π<22/7. The half-tie risk decreases strictly (couple the signs monotonically; exactly one nonblank has positive probability). Thus eventually m d² < 3.38 < 24/7. This argument justifies the bound along the sequence used here, not the finite onset at m=13.

1. **Cell calculus.** In a cell z=j−1/2+f, 0<f<1, write V_j=−G_t/G_z, the speed of a fixed-level cutoff, and B_k(t) for the conditional expected blank count at W=±k. For 0<t<1 all cells in support have positive density. Let P be the paid sum law and Q that after deleting one slot. Then G_z=P_j and −G_t=(m/4)[Q_j+(1−f)Q_{j−1}+fQ_{j+1}] by varying one slot and summing. Given W=j, expected counts of blanks, pluses and minuses are respectively m Q_j/(2P_j), m(1+t)Q_{j−1}/(4P_j), m(1−t)Q_{j+1}/(4P_j). Hence, with k=|j| and B=B_k(t),

       2V_j = B + (1−f)(m+j−B)/(1+t) + f(m−j−B)/(1−t).

   At W=±k, the number J of cancelling pairs has weights proportional to [(1−t²)/4]^J / [(m−k−2J)!(k+J)!J!]. This follows by counting permutations; the unmatched signs give a common factor. As t increases the weights tilt to smaller J, hence B=m−k−2 E J increases. At t=0 the sum is Bin(2m,1/2)−m, and the deletion ratio gives B_k(0)=(m²−k²)/(2m−1). Always B≤m−k.

2. **A straight cutoff through the central cell.** Write s(t)=−A′(t)/h(t). At j=0, f=1/2, the preceding speed is

       s(t)=m/2+t² E[J | W=0]/(1−t²).

   It is nondecreasing: shifting the k=0 weights by one index identifies E[J | W=0]/(1−t²) with the conditional expectation of (m−2J)(m−2J−1)/(4(J+1)), nonincreasing in J, under the same downward tilt. Also h is nonincreasing by conditioning on sign count. Put s=s(d)=(m/2)(1+O(d²)). Use the clipped linear rule

       2x−1 = clip((W+U)/(s d), −1, 1).

   By symmetry only positive t matters. Every output is safe at t≤d/2. Above that, failure means W+U < s d (1−d/t); clipping does not change this event for the interior threshold. Thus with z=s d y, y≥0, it suffices to bound G(t₋,−z) and G(t₊,z) by .1, where t₋=d/(1+y), 0≤y<1, and t₊=d/(1−y), 0≤y≤1−d. These ranges need not end at the same y. While z≤1/2, use G(t,z)=A(t)+h(t)z and

       A(t₋)−A(d) ≤ h(t₋) s(d−t₋) ≤ h(t₋) z,
       A(d)−A(t₊) ≥ h(t₊) s(t₊−d) ≥ h(t₊) z.

   These follow by integrating s(t)h(t). In particular the straight cutoff lies between the two feasible bounds even for arbitrarily small y. There is no additive approximation error here.

3. **Outer cells.** For z≥1/2, y≥1/(2s d)≥(7/24−o(1))d≥.28d eventually. The current cell index k for z satisfies k≤z+1/2≤2z, so k/m=O(d y); all used cells are interior to the support for large m. Uniformly B/m≥1/2−O(d²). We verify

       V_{−k}(t₋,f) ≤ s(1+y)²,       V_k(t₊,f) ≥ s(1−y)²,

   each on its own range, first with t₊<1. It suffices to check f=0,1 by affinity. All estimates that follow are for the normalized velocity 2V/m.

   At −k, f=0 gives at most 1. At f=1 it gives at most

       1+O(d y)+(1/2+O(d))d.

   This is ≤(1+y)² since d≤y/.28 and 1/(2·.28)<2, while 2s/m≥1. At k, f=1 gives at least 1−k/m≥1−O(d y), which dominates (2s/m)(1−y)² since 2y−y²≥y and d²=O(d y). At f=0 we have at least

       1−(1/2+O(d²)) t₊/(1+t₊).

   For .28d≤y≤√d the subtracted term is ≤(1/2+o(1))d, while 2y−y²≥(.56−o(1))d. For √d≤y≤1/2 the subtraction is O(d) and 2y−y²≥√d. For y≥1/2 the velocity is at least 1/2 by its exact formula and (2s/m)(1−y)²≤1/4+O(d²). This establishes both inequalities with uniform slack for all sufficiently large m. The implicit constants use only the displayed bounds on m d².

   Differentiation now makes each relevant failure probability nonincreasing in y on every outer cell: divide its derivative by d G_z to get −s+V_{−k}/(1+y)² or s−V_k/(1−y)². Use continuity at the finitely many cell boundaries and at t₊=1. For t<0 reflect W+U. This proves a single legal risk ≤1/10 at exact contact for every sufficiently large m. The strict-pair argument above supplies necessity. Grid checks of this alternative do not certify its continuum guarantee; the inequalities above do.
