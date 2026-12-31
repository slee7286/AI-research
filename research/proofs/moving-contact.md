# One extra sign prices the scalar disclosure boundary

31 December 2026 · [Review, sources and AI contributions](../experiments/paid-endpoint-first-print-audit.md#review-reward-blind-rl) · Base 752bbcffe1036037a50d4704adbd80b0e0f8e49b. Written level 2 for the stated result only, not formal or human verification.

The argument is self-contained for the scalar result. Only the final substitution into the list formula uses the [previous transfer](critical-risk.md).

## Statement

Fix an integer m≥0, set δ=1/10 and write d=4ε∈(0,1/2). A single θ∈[−1,1] governs the entire experiment. The paid word has m independent blank,+,− symbols of probabilities 1/2,(1+θ)/4,(1−θ)/4. At extra exposure Λ≥0, chosen independently of θ and the word and revealed to the learner, there are independently Poi(Λ) further signs of mean θ (iid given the count and θ). The rule is any randomized kernel from the data to x∈[0,1]. Failure means

    [θ⁺(1−x)+(−θ)⁺x]/2 > ε.

Write R_m(ε) for the infimum of worst failure without extras, and C_m(ε) for the infimum of EΛ over finite-mean laws and rules keeping worst failure at most δ. In both cases the supremum over θ is outside all randomization.

Let W be the sum, blanks zero, with constant extra intensity λ. Equivalently, sum Bin(m,1/2)+Poi(λ) signs, with the counts independent. For positive t let

    A_λ(t) = Pr_t(W<0) + Pr_t(W=0)/2,     h_λ(t) = Pr_t(W=0).

There is an interior crossing if and only if m≥13. For each such m it is unique: ε*=d*/4 where A_0(d*)=δ. In a neighborhood of d*,

    R_m(d/4) = A_0(d).

For Δ=R_m(ε)−δ>0 tending to zero there,

    C_m(ε) = κ_m Δ + O_m(Δ²),     κ_m = 2/[d* h_0(d*)] ∈ (0,∞).             (S)

In particular the constant is independent of the sequence, not of m. The gain per unit mean intensity is the advantage of one additional **nonblank** sign on a tied paid word, averaged over all paid words. No differentiability of an optimized value is assumed.

## Proof

### 1. An envelope valid for every design

Fix t>d, t<1. The successful x intervals for ±t are disjoint. Any answer induces a test correct on success, by assigning each successful interval its sign and making an arbitrary decision on the remainder. Conditional on the ancillary design and counts, the equal-prior likelihood ratio is ((1+t)/(1−t))^W. Comparing the two masses on each transcript gives the equal-prior testing error E A_Λ(t), ties half by symmetry. Worst unconditional failure dominates this average. Let t decrease to d **on the lower bound only**, by bounded convergence. This gives the common bound E A_Λ(d), also valid at Λ=0. At t=d, x=1/2 serves both, so the pair at contact itself is not this argument.

For exactly n signs let T_n(t) be the analogous half-error and H_n(t) the tie probability. Adding one sign gives

    T_n−T_{n+1} = (t/2) H_n.

For even n only ties matter; for odd n the two changes from sums ±1 cancel by their odds. For r=√(1−t²), v=r cos u, use brackets for the uniform average on 0≤u≤π. Then H_n=⟨v^n⟩ by the binomial formula for even cosine moments and symmetry for odd moments. Since T_n→0 by the variance bound, summation and count averaging give, with g_λ(v)=((1+v)/2)^m exp(λ(v−1)),

    A_λ(t)=(t/2)⟨g_λ(v)/(1−v)⟩,     h_λ(t)=⟨g_λ(v)⟩.                     (1)

Here |v|≤r<1 gives absolute domination. Thus A_λ(t) is strictly decreasing and strictly convex in λ, with −∂_λ A_λ(t)=t h_λ(t)/2. Consequently every design of mean u has worst failure at least

    E A_Λ(d) ≥ A_u(d) ≥ A_0(d)−u b(d),       b(d)=d h_0(d)/2.              (2)

This differentiates a known constant-exposure testing function, never a mixture or minimax value. Strict convexity even excludes nonconstant laws at a mean attaining the first bound A_u(d). The strict-pair and cosine arguments are inherited from `exposure-threshold.md:30–41` and `blind-price.md:21–31`.

### 2. Where a contact can occur

A_0(0)=1/2; A_0(t) decreases strictly in t for m>0. Indeed conditional on the count the loss for majority with half ties decreases stochastically as t increases, and the one-sign event has positive probability. Its derivative is strictly negative on the interior: each conditional polynomial has nonpositive derivative and the one-sign derivative is −1/2. One more paid slot reduces A_0(t) by t h_0(t)/4. At t=1/2 the values for m=12 and 13, respectively, are

    434736911/4294967296 > δ,       12658738161/137438953472 < δ.

For example sum over q openings and j positives with weights 2^(−m) binom(m,q) binom(q,j) 3^j/4^q, counting 2j<q fully and 2j=q by half. Thus (2) excludes m≤12, including m=0. For m≥13 there is a unique root d*∈(0,1/2) of A_0(d*)=δ. To identify it with the risk crossing we need an upper rule, not just the root.

We use the following coarse scale bound only at that root:

    m(d*)² < 24/7.                                                        (3)

Here is a short rational certificate, independent of the full Poisson cell estimates of `blind-price.md`. Set t=d*, substitute tan(u/2)=t tan(φ/2)/(1+r) in (1), and put H=1+r cos φ. Then 1−v=t²/H and du/dφ=t/H. Thus A_0(t) is half the uniform average over φ∈[0,π] of (1−t²/(2H))^m, at most half the average of exp(−mt²/(2H)). If mt²≥24/7, pair φ with π−φ and use, for 0≤w<1 and a=12/7,

    exp(−a/(1+w)) + exp(−a/(1−w)) < (37+6w²)/100.                       (4)

Indeed put D(w)=Σ_{i=0}^5 (1+w)^(5−i) a^i/i!. The degree-five positive Taylor sum for exp bounds each exponential on the left from above by (1±w)^5/D(±w). For X=w² the polynomial

    (37+6X)D(w)D(−w)/100 − (1+w)^5 D(−w) − (1−w)^5 D(w)

has coefficients in the basis X^j(1−X)^(6−j), j=0,…,6, equal to

    (145528508813, 3515300719067, 6429064732920, 4680364589280,
     1977469528320, 434987739648, 36218990592) / 706188122500.

All are positive. This identity follows by expansion, or by checking the even polynomials at w=k/12, 0≤k≤12. Averaging (4) at w=|r cos φ| gives A_0(t)<(37+6r²/2)/400≤δ, a contradiction. This is not an asymptotic normal comparison.

### 3. How to test feasibility with one rule

In addition to the paid sum, allow either a constant-intensity Poisson supply or just an independent Bernoulli(p) number of extra signs. The second option will give a finite-support check. Temporarily suppress the supply parameter in A,h. Add independent U uniform on [−1/2,1/2] to the sum. Put G(t,z)=Pr_t(W+U<z) and use a **moving** calibration level a=A(d)=G(d,0). Write q(t) for the unique a-quantile of G(t,·) on t∈[d/2,d]. Set

    Z(y)=−q(d/(1+y)),   0≤y≤1,

and extend oddly. The rule returns x=(1+Z^{-1}(W+U))/2 with inverse saturated at ±1 outside the range. This is the inverse rule of `blind-price.md:43–51`, now calibrated at the experiment's own half-error.

For 0<t<1 the integer support is consecutive (m≥13; for the Bernoulli extension take p<1). G is continuous and strictly increasing between its support endpoints. It is strictly decreasing in t for each interior cutoff: varying just one paid slot shifts mass from minus to plus, and a pivotal sum of the other slots has positive mass; all other contributions are nonincreasing by monotone coupling. This also applies to a fractional cutoff in an end cell. Hence q is continuous and strictly increasing, q(d)=0, and Z is continuous and strictly increasing. Joint continuity of q in the supply parameter, d and t, including at zero supply, follows by bracketing its unique interior crossing on both sides and continuity of G. The Poisson tail is uniformly summable for bounded intensities. At t=1 only continuity of G is used, not inversion there.

By reflection it suffices to treat θ=t≥0. All choices succeed for t≤d/2. Otherwise failure is precisely 2x−1<1−d/t, or W+U<Z(1−d/t); the threshold is strictly interior, even at t=1. This has probability a for d/2<t≤d. The remaining condition for the same rule is

    G(t₊,Z(y)) ≤ a,   t₊=d/(1−y),  t₋=d/(1+y),   0≤y≤1−d.                (5)

By construction G(t₋,−Z(y))=a. Different tests selected separately at different t do not establish (5).

### 4. Exact cutoff velocities for zero supply

First set d=d*, with no extras. Write P_j=Pr_t(W=j) and let B_k(t) be the conditional mean number of blanks given W=k or, equivalently, given W=−k, k≥0. On the cell z=j−1/2+f, 0<f<1, the velocity V_j(t,f)=−G_t/G_z of any fixed-probability cutoff satisfies, with B=B_|j|(t),

    2V_j = B + (1−f)(m+j−B)/(1+t) + f(m−j−B)/(1−t).                      (6)

To see this let Q denote the mass function after deleting one paid position. Differentiating each slot in the CDF gives −G_t=(m/4)[Q_j+(1−f)Q_{j−1}+fQ_{j+1}], by the two possible signs and the fractional cutoff. Also G_z=P_j. Conditional expected blank, plus and minus counts are m Q_j/(2P_j), m(1+t)Q_{j−1}/(4P_j), m(1−t)Q_{j+1}/(4P_j); the latter two equal (m−B±j)/2. This proves (6), with one-sided values at cell ends.

For W=k≥0 write J for the number of minus signs, so the number of blanks is m−k−2J. Conditional weights are proportional to

    m! (ρ/4)^j / [(m−k−2j)! (k+j)! j!],     ρ=1−t²,   0≤2j≤m−k.

Increasing t shifts J down by a geometric tilt (equivalently, dEJ/d log ρ=Var J). At t=0, W has law Bin(2m,1/2)−m. Computing the blank count by deletion there gives

    m−k ≥ B_k(t) ≥ B_k(0)=(m²−k²)/(2m−1).                              (7)

This finite-support identity is what allows a short outer-cell proof.

In the central cell G(t,z)=A(t)+h(t)z. Put s(t)=−A′(t)/h(t). Equation (6) at j=0, f=1/2 yields

    s(t)=m/2 + t² E[J | W=0]/ρ ≤ (m/2)(1+t²/(2ρ)).                        (8)

The inequality uses B_0≥m/2. In fact s′(t)>0 on (0,1): by shifting the above weights at k=0,

    E[J | W=0]/ρ = E[(m−2J)(m−2J−1)/(4(J+1)) | W=0].

The function inside is nonincreasing on this support, so its expectation is nondecreasing in t, and positive for m≥2. All functions here are smooth in the interior. The tie probability h is nonincreasing by conditioning on the sign count. While Z(y)≤1/2,

    Z(y) = [A(t₋)−A(d)]/h(t₋) ≤ s(d)(d−t₋)
         < s(d)(t₊−d) ≤ [A(d)−A(t₊)]/h(t₊)                                (9)

for y>0. The outer inequalities integrate s h; the strict middle one is the unequal motion of t₊ and t₋. This proves strict (5) throughout this part, including the first edge. Continuity or the same integral gives the endpoint t₊=1, where h(1)>0.

### 5. The first off-center cell is the only delicate one

If the central cell is exited at y₀, (8)–(9) imply

    d/y₀ ≤ m d²(1+d²/[2(1−d²)])−d ≤ 7/2.

Indeed after replacing m d² by 24/7 the right-hand expression is convex on [0,1/2] and its endpoint values are 24/7 and 7/2. Thus every later cell has y≥2d/7. The decrease in t₋ from d up to the exit is at least 6/(7m), by (8)–(9). Traversing the full cell centered at −1 requires another decrease of at least 1/(m+1): by (6), V_{−1}≤(m+1)/(2(1−t))≤m+1 for t≤d. Consequently, if Z reaches the cell centered at 2 or higher,

    d−t₋ ≥ 6/(7m)+1/(m+1) ≥ 25/(14m) > d²/2.

Here m≥13 and (3) were used. Since d−t₋=dy/(1+y), this forces y>d/2.

Suppose Z=k−1/2+f for k≥1, 0<f<1 and t₊<1. It suffices for the left side of (5) to be nonincreasing that

    ((1+y)/(1−y))² V_k(t₊,f) ≥ V_{−k}(t₋,1−f).                             (10)

Indeed Z′=d V_{−k}(t₋,1−f)/(1+y)² and t₊′=d/(1−y)². Both velocities are affine in f. At f=1 the doubled positive velocity is at least m−k and the doubled negative velocity at most m−k, since B_k≤m−k. At f=0, divide the doubled velocities by m+k. By (7), with α=(m−k)/(2m−1), the positive one is at least (1+αt₊)/(1+t₊), the negative one at most (1−αt₋)/(1−t₋). Clearing positive denominators in this sufficient comparison reduces it to

    (1−y²)(2y−d)+dα(1+3y²−2dy) ≥ 0.                                     (11)

For y≥d/2 this is immediate. Otherwise k=1, y≥2d/7 and α≥12/25. The required α is at most (3/7)/(11/12)=36/77<12/25, since 1+3y²−2dy≥1−d²/3≥11/12. This proves (10). There are only finitely many cell crossings by strict monotonicity and bounded range. G(t₊,Z(y)) is continuous, so the strict margin from (9) persists across them and up to t₊=1. In particular (5) is **strict for every y>0** at the base point, not just weakly feasible.

### 6. Uniformity when the probability level itself moves

Let the supply parameter be λ≥0 for Poisson or p≥0 for Bernoulli. For the same fixed m vary it near 0 and d near d*. The central functions A,h and their first two t derivatives are jointly continuous on compact t intervals inside (0,1). Indeed conditioning on n signs, the absolute masses of the first two differentiated product laws sum to at most n and n(n−1); bounded Poisson means give summable bounds. No arbitrary mixing law is differentiated. The all-blank no-extra event ensures h>0, and h is still nonincreasing by the tie formula. Since s′(d*)>0 at zero supply, s=−A′/h stays positive with positive derivative in one common neighborhood of t=d*. By continuity of Z and Z(0)=0 there exists η>0 such that for all sufficiently small perturbations and 0≤y≤η the cut remains central and both t₋,t₊ stay in that neighborhood. The argument (9) therefore applies verbatim with the **current** a=A(d).

On η≤y≤1−d, failure of (5) along perturbations converging to the base would have a subsequence y→y∞∈[η,1−d*]. Joint continuity would give G(t₊,Z(y∞))≥A_0(d*) at the base, contradicting Step 5 (or Step 4). This includes moving cutoffs on edges and the moving endpoint t₊=1. Thus (5) holds throughout a neighborhood, not just along a selected sequence. This is the needed stability argument; continuity alone at y=0 would not suffice.

### 7. Matching increments

At zero supply the rule and (2) give R_m(d/4)=A_0(d) locally. Strict decrease gives positive excess on the left and slack on the right. Since R_m is globally nonincreasing by nesting, no other equality is possible. Moreover |d−d*|=O_m(|Δ|) locally by Step 2. Thus any sequence with Δ→0+ must approach this root, even without imposing convergence: outside any smaller left neighborhood the excess is bounded below by its positive value at the neighborhood's left endpoint.

For small Δ>0, (2) gives C_m≥Δ/b(d). For the reverse take constant intensity λ=−log(1−Δ/b(d)), and use just the first extra sign if any. This is precisely the Bernoulli supply with p=Δ/b(d); by the one-sign identity its own half-error at d equals A_0(d)−p b(d)=δ. Step 6 makes the rule feasible for every θ. It follows that

    Δ/b(d) ≤ C_m(d/4) ≤ −log(1−Δ/b(d)).                                 (12)

Since b is smooth and b(d*)>0 (even the all-blank word ties), (12) proves (S). This sandwich never asks for an optimizer, tightness of the optimizing laws or a derivative through a supremum. The lower bound covers a vanishing mass at arbitrarily large intensity just as it covers small deterministic intensities.

**Independent sensitivity check.** With the whole Poisson count, Step 6 instead makes A_λ(d) the attained minimax failure for a mean budget λ near zero: the constant rule attains the lower bound (2) against all mixtures with mean at most λ. For d just below d*, the unique λ solving A_λ(d)=δ tends to zero (strict decrease and continuity at any fixed small positive λ); it is the price. Hence Δ=∫₀^{C_m} d h_u(d)/2 du. This gives the same slope from the full testing curve, consistent with `blind-price.md:7–11,166`, without the Bernoulli truncation. Directly, at the crossing the first extra sign corrects half the error imbalance on ties, while opposite one-step changes from ±1 cancel. A new paid slot has only half this gain. Confusing these two observations would double the price.

## Consequence and scope

In `critical-risk.md:7–23,132–137` let w=ln ln D and wΔ→c∈(0,∞) with the same fixed m and compact precision restriction. Then necessarily m≥13 and wC_m→κ_m c; the normalized hard blind cap tends to max{2,κ_m c}. The two terms meet at c=d* h_0(d*). Every such c is attainable in a compact neighborhood of ε* by inverting the strictly decreasing local risk for all large D. The shared-route hypotheses, fixed pre-randomization task and hard cap come from that transfer, not from a new assertion about general MDPs. Neither the neighborhood nor the error constant is asserted uniform in m. The proof uses mixed deployment: with pure choices the two successful sets already separate for t>d/2. No particular confidence other than 1/10 is covered by the crossing classification.

Written argument with an exact arithmetic check, not formal or human verification. The new step relative to the prior calibration is the strict reflected margin and its stability at a moving level; the exposure derivative alone is not a risk theorem.
