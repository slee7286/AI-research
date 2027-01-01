# Packing at the closed audit threshold

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-uai).

The control is [the strict-threshold argument](fractional-cover.md). The price here counts distinct labels on the worst path, not expected purchases.

At the closed endpoint the price is sublinear even without feedback. For every integer r≥1 and every admissible deterministic incidence I at that r, with K the largest packing at distance **at least** d=21/400=.0525 and K≤r², there is an absolute constant C, independent of r and I, such that in block units

    B_A(.99;I) ≤ B_N(.99;I) ≤ C √r log²(er),
    B_U(.99;I) ≤ C n √r log²(er).

Here log is natural except where marked. In particular the first bound divided by r tends to zero uniformly over the nonempty classes. All three prices optimize the report at the same .9 simultaneous coverage and .99 worst expected maximum length, including failures. The proof constructs N and U policies; no optimizer is presumed. The earlier cluster sequence still has orders log r, log r, n log r respectively, not a lower bound matching the new universal upper. Equality is on the sublinear side, not a proved sharp transition.

The key is to lower the threshold for reliable signs *below* the old short-list cutoff. Such a list need not have constant size. But its rows after a common translation lie in a ball of squared radius just above half their minimum squared separation. In a core of dimension 2048r this limits the log list size. Only the shared baselines, not those many signs, need vanishing estimation error. A second proof by coordinate shortening alone gives the same yes/no answer without a spherical code bound or multiscale estimation.

## 1. Experiment and failed certificates.

Put n=2^r−1, P=1024r, m=2P, X the m core people, h_i the indicator of a public P-subset and V_i its own P private people, disjoint from X and the other private blocks. Core degrees are in [n/4,3n/4]. All scores are zero and all labels missing. For a fixed binary completion y, write z=2y−1 on X, ⟨·⟩ for averaging on X, and use the corresponding real inner product and norm. Then

    D(i,j)=||h_i−h_j||²=|H_i △ H_j|/m ≥ s=.01   (i≠j),
    c_i=1/2+⟨h_i z⟩,   p_i=P⁻¹∑_{x∈V_i} y_x,   target_i=c_i+p_i.

Divide the two endpoints by two for signed gaps. A rule precedes the fixed completion, which is independent of all policy and report coins. A cap is on distinct people on every path. U is a uniform subset of the whole population, N any precommitted subset law and A any paid-history rule. For nonempty randomized intervals let W be the maximum endpoint distance. Require joint coverage ≥.9 for every completion. B is the least cap with infimum over valid rules of sup_y E_y W at most .99.

A maximal d-packing covers strictly inside d. For a neighbor of a known half, the core contribution can move in either direction by D (put positives on either one-sided difference). Paying both radii and the private unit at probability .9 gives .9(1+2d)=1989/2000>.99, even before estimation. The leading one-sided packing lower term is only .9(1+d)=3789/4000 (typical-halves.md:32–36). In the old fractional proof the limiting extreme and ordinary radii before a shift are d and d−s/2; optimizing the two shifted radii gives d−s/4=.05 with no room for positive error. Neither failure proves a lower bound. We will pay for a growing list instead. Precisely, dP=1344r/25 and sP=256r/25, so both equalities can occur on the integer lattice when 25 divides r. No rounding gain is used.

## 2. Nested public centers.

Set J=max{15,⌈log₂(r^(1/4)/√log(er))⌉}, v_j=2^(−j), t=v_J. At level j construct a partition refining level j−1 with centers f in [0,1]^X. The requirements are squared row radius ≤d/2+v_j, squared displacement from the parent ≤v_j and at most C_j=(K+1)^(3/v_j) cells. Start at level zero with center 0. The radius there suffices since ||h_i||²=1/2.

In a parent with center f₀, fix v=v_j. Its rows have squared distance ≤d/2+2v. Start a temporary descent at f₀. At each node finish all rows with squared distance ≤d/2+v to its current center f. Among the remaining rows only choose a maximal d-packing and assign each remaining i to a packing member l with D(i,l)<d, possibly itself. For that child update f to f+v(h_l−f). Fixed row orders settle all choices. Since both i and l were outside,

    2⟨(h_i−f)(h_l−f)⟩ = ||h_i−f||²+||h_l−f||²−D(i,l) > 2v.

As ||h_l−f||²≤1, the update decreases the squared error of i by more than v². Thus after at most 1/v updates it is finished. There are at most ∑_{a=0}^{1/v} K^a ≤ (K+1)^(1/v) finished cells per parent, including internal nodes. Multiplying over levels gives the stated C_j since ∑_{l=1}^j 2^l < 2/v_j. This includes K=1. At D=d the pair is eligible for the packing, not an allowable strict neighbor by that distance.

For each finished cell let f₁ be its temporary center, R=||f₁−f₀||². Keep f₁ if R≤v. Otherwise use f′=(1−γ)f₀+γf₁ with γ=v/R. Its squared displacement is γ²R≤v. For each row therein, the exact squared-norm identity bounds its new error by

    d/2+v+(1−γ)(v−γR) = d/2+v.

Use the retained or interpolated center as the next parent. This step makes the cost of estimating the chain much smaller than a union bound at fine precision over the final centers. No labels or assumptions on a cell diameter enter.

## 3. A common translate for each sign.

At every center set g=ψ(f) pointwise, with ψ(x)=2x² for x≤1/2, and 1−2(1−x)² otherwise. It maps into [0,1], vanishes at 0, and is 2-Lipschitz by its derivatives. At a final center write m_f=1/2+⟨gz⟩, e_i=⟨(h_i−g)z⟩, so c_i=m_f+e_i; g need not have mass 1/2. For σ=±1 use the proof-only vector w=clip to [0,1] of (2f+(σz−1)/2). For binary h the following is pointwise:

    σ(h−g)z + (h−w)² ≤ 2(h−f)².                         (1)

When f≤1/2 and σz=1 expansion gives equality. For σz=−1, w=0 and the slack is 0 at h=0 and 2−4f at h=1. Complement h and f and negate σz for the other half, complementing g,w. Hence |e_i|≤A=d+2t. Put

    u=d−s/2−6t,     a=s/4+4t,     ρ=.05−t.

For either fixed sign the list σe_i>u has ||h_i−w||²≤A−u=s/2+8t. The translation depends on the completion, but is the same for all members of that signed list in the cell. Pairwise squared distances remain ≥s, including when the coordinates enforcing separation themselves carry all the signal. This is the point at which an average-only constant-list bound loses slack.

## 4. Quantitative list bound, proved here.

Use Euclidean coordinates divided by √m so Euclidean distances equal the normalized ones. Discard at most one list vector h_i−w of squared norm <s/4: two would violate separation by the triangle inequality. For the remaining M vectors, distinct inner products before normalization are at most 8t by polarization. Normalize them to unit vectors x_i. Their off-diagonal inner products b_il are ≤β=32t/s≤1/8, not necessarily small in absolute value. Set

    k=⌈16mβ²⌉,    D_k=binom(m+k−1,k),    B=1+2(1+1/β)D_k.

We claim the original list size is ≤B. For M=0 this is immediate. The matrix (b_il^k) is the Gram matrix of k-fold tensor powers; grouping coordinates by their exponent counts gives rank at most D_k. Its trace is M. Cauchy–Schwarz on its nonzero eigenvalues gives ∑_{i,l} b_il^(2k)≥M²/D_k. Also ∑ b_il^(2k+1)≥0, the squared norm of the sum of the odd tensor powers. For −1≤x≤β,

    x^(2k)(1+x/β) ≤ 2β^(2k):

below −β the expression is nonpositive and otherwise |x|≤β. Thus, including the diagonal separately,

    M²/D_k ≤ ∑ b_il^(2k)(1+b_il/β) ≤ (1+1/β)M + 2β^(2k)M².

This odd term matters: replacing a one-sided bound by an absolute coherence bound would be invalid. From k!≥(k/e)^k (integrate log on [1,k]), D_k β^(2k)≤[e(1/16+β²)]^k≤1/4, using e<3. Rearrangement proves the claim. In particular

    log B = O((1+m t²) log(e/t)),                         (2)

since k≤1+16mβ² and m/k≤1/(16β²). All constants are absolute here with fixed s. An exponentially large positive-rate code cannot fit this translated ball as t tends to zero. No asymptotic fixed-angle theorem is needed.

## 5. Sample, precision and failure allocation.

All choices so far are public except z, w, e_i and the true lists. Take L the ceiling of the maximum of

    6/t,
    16(J/t)² [3 log(K+1)+log(6J/t)],
    16·50² log(12 C_J B/t).                               (3)

One can replace K by r² throughout. Under N generate L independent uniform core draws with replacement before labels; purchase the distinct names once and keep multiplicities for reporting. Estimate each m_f and e_i by replacing the averages by the same sample averages, retaining the 1/2 in m_f. These are well-defined for every row, not a procedure needing knowledge of a list.

For clarity, for iid draws of a scalar Y∈[−1,1] with variance ≤4v and 0<x≤v, the two-sided error probability for its average is ≤2 exp(−Lx²/(16v)). Indeed take λ=x/(8v); |λ(Y−EY)|≤1, so exp(b)≤1+b+b² there (bound the Taylor remainder by (e−2)b²). The centered log mgf is ≤4vλ². Use independence, exponential Markov and both signs.

On a level-j edge, Y=(g_child−g_parent)z has second moment ≤4v_j by Step 2 and Lipschitz continuity. With x=t/J, (3) makes the failure sum on at most C_j edges ≤t/(3J): the exponent is at least [3 log(K+1)+log(6J/t)]/v_j. Union over j and telescope the empirical and true edge sums from g=0. Except with probability t/3, every final baseline has error ≤t. For the at most 2 C_J B true list entries, use v=1 and x=1/50 for Y=(h_i−g)z. Their total failure probability is ≤t/3 by (3). These are fixed variables for each fixed completion before sampling, not estimates selected by their observed errors. No independence among the events is used.

## 6. Shifts and private alternatives on the same paths.

Use b_i=estimated m_f + a S(estimated e_i). A multilevel choice is S(x)=clip to [−1,1] of (50x); the two-level sign with any tie choice in [−1,1] works too. Indeed u>1/25>a>0 since t≤2^(−15). On the two good events, |e_i|>u implies saturation with the correct sign, so the full error is at most

    t + A − a = .05−t = ρ.

For |e_i|≤u, even the most unfavorable shift costs at most

    t + u + a = .05−t = ρ.

Equality at u is included in this second case. Multilevel interpolation alone does not buy the margin: the useful change is paying constant accuracy on a larger true list, while estimating all shared offsets much more precisely. A sampled list of apparent extremes need not be reliable. No observed sign is trusted outside the above guarantee.

Independently take a common interval branch with probability q=.9+t, giving [b_i−ρ,b_i+ρ+1] for every row; otherwise give [0,0] to all. The full private unit protects every private filling simultaneously on the same estimation event. Allowing total failure ≤t, including the U shortage below, gives

    coverage ≥ q(1−t) = .9+.1t−t² ≥ .9,
    sup_y E_y W ≤ q(1+2ρ) = .99−.7t−2t² < .99.

This charges the whole width even for wrong interval-branch reports. Singletons are nonempty, and no success conditioning or independence of different groups' coverage events is needed.

## 7. Whole-cohort sampling and rate.

For L≤P let U buy a uniform b=(n+2)L subset of all (n+2)P people. The count H of core labels has mean 2L and variance ≤2L since distinct inclusion indicators are negatively correlated (the second conditional inclusion probability is (b−1)/((n+2)P−1)). Thus Pr(H<L)≤2/L≤t/3. Report points on shortage. Otherwise randomly order the core people bought. Independently simulate the equality pattern only of L iid uniform names on m symbols, replacing successive distinct symbols by successive names on that ordered list. Conditional on H≥L the ordered distinct names are uniform without replacement by symmetry, exactly the conditional law given the iid equality pattern. Hence Steps 5–6 apply with no extra purchases. For L>P one can instead census the population for U and the core for N and A; exact c_i plus [0,1] on a .9 branch and points otherwise gives ≥.9 coverage and expected maximum .9. This handles all finite exceptional r, with N cost ≤2L and U cost ≤(n+2)L in the fallback.

To see uniformity let ℓ=log(er). Eventually t is between (1/2)r^(−1/4)√ℓ and r^(−1/4)√ℓ, J=O(ℓ), log(K+1)=O(ℓ). The baseline term in (3) is O(t^(−2)ℓ³)=O(√r ℓ²). The sign term is O(ℓ/t+(1+r t²)log(e/t))=O(√r ℓ²) by (2). The shortage term is smaller. This proves the displayed bounds at the exact fixed d, not by passing to a limit in an unspecified constant for smaller d. Balance is unnecessary for this upper bound; linear core dimension is used in (2). The precommitted law is legal for A, so an adaptive linear countersequence is impossible.

## 8. Same-risk comparison and adversarial check.

This is the control of fractional-cover.md:52–64, rechecked at equality, not a new matching lower for (3). For large r a power of two, form P pairs on the core, choosing one endpoint per pair. There are r positive clusters, each with R=2^(r−1)/r rows. Repeat the r-bit word (j·x mod 2)_x of each binary cluster index j on 512 successive copies, using 512r pairs. Distinct indices differ on half the word by toggling a coordinate of their nonzero difference. Use another 32r pairs for individual tags at distances >11r; all other endpoints are zero. For independent fair tags the bad-pair union bound is at most [2^13(3/4)^32]^r<1 by taking E 2^(−Z)=(3/4)^(32r) for a pair distance Z. Fix a successful table publicly. Add all complements except one mate, with fresh private blocks throughout. Each core degree is (n±1)/2. Raw difference twice the number of differing pairs gives D equal to word distance divided by P. Within oriented clusters D is >11/1024 and ≤1/32, across same-orientation clusters in [1/4,1/4+1/32], across orientations ≥1−1/4−1/32. Thus separation, balance, row count and K≤2r≤r² hold. On this particular design estimate one representative per oriented cluster to .01 by common core sampling. The tail in Step 5 and a union over ≤2r representatives need O(log r) draws for ≤.005 error probability; raise L to ≥400 for ≤.005 U shortage as in Step 7. Since |c_i−c_l|≤D(i,l), use radius 33/800 and branch .91. Coverage is ≥9009/10000, expected maximum ≤39403/40000<.99. Thus the example admits N and A cost O(log r), U cost O(n log r).

For the converse draw a uniform cluster J₀ and uniform offset therein independently, set core labels equal to that half's indicator *including the tag*, and set each private block to its own independent fair bit. This is one law of fixed populations, independent of the rule's tape. For positives within J₀, c_i≥31/32, and for other positive clusters c_i≤3/4. Freeze all audit and report coins, the hidden name and a reached transcript. Let Q denote coverage probability over the private bits still untouched. Changing them preserves the transcript inductively, including interleaving, repeat purchases and stopping, so they remain independent fair. This conditional probability is defined before fixing those free bits or conditioning on success.

Let F denote irregularity: some positive cluster has no untouched private block or more than (log₂ r)/2 distinct core labels were purchased. Let G be regularity with W<6/5 and Q>1/2. On regular paths W<1 gives Q≤2^(−r) since at least r free blocks each require a guess. For Q>1/2 both private endpoints of every untouched row must be included. These facts imply pathwise

    W ≥ (6/5)(Q−2^(−r)) − (1/5)1_G − (6/5)1_F.

Below 1 or on F the right side is nonpositive; in [1,6/5) off F it is ≤1 on G and ≤3/5 otherwise; at or above 6/5 use Q≤1. This permits arbitrary zero-length failures. For counting only, now fix the tape, offset and entire private vector, varying J₀. The fresh core binary answer strings at termination are prefix-free because every other action and response is determined given that string so far. There are at most √r regular leaves. Two good cluster indices at one leaf would require an untouched positive row of the first cluster to include the high private endpoint under the first and the low one under the second, separated by ≥1+7/32>6/5. Thus Pr(G)≤1/√r. The argument did not redefine Q after the extra freezing.

For A at b≤⌊(log₂ r)/2⌋, F is impossible eventually since R>b. For U at b≤.01 n log₂ r the expected core count is ≤.02 log₂ r, costing ≤.04 by Markov. A particular private block is untouched with probability

    p₀=∏_{j=0}^{P−1}(1−b/((n+2)P−j)) ≥ (1−2b/(nP))^P ≥ exp(−4b/n) ≥ r^(−.04/log 2)

eventually, by log(1−x)≥−2x for x∈[0,1/2]. Conditional on missing one disjoint block, the uniform sample comes from a smaller population, decreasing the probability of missing the other. The missed count per cluster has variance ≤Rp₀ and mean Rp₀. Chebyshev and a union bound cost ≤r/(Rp₀)=o(1) for exhaustion of any cluster. As EQ≥.9 by honesty per completion, worst risk is at least prior risk, ≥27/25−o(1) for A and ≥129/125−o(1) for U. These strict bounds are uniform in the rule and survive the infimum. N is no cheaper than A. Thus the comparison is between optimal prices, not between fixed estimators. The code can distinguish all hidden offsets but cannot invalidate the upper proof merely by putting signal on separating sites.

## Alternative proof by shortening

A second endpoint derivation replaces both the rank bound and the nested estimation argument. This is a self-check, not independent external review.

1. Use a single public cover at radius squared d/2+t from center 0 with the same descent in Step 2, now for ≤⌈t^(−2)⌉ updates since initial squared error ≤1. There are ≤(K+1)^⌈t^(−2)⌉ cells. No interpolation or edge concentration is needed. For any M rows on one signed true list let p be their pointwise fraction of ones. Pointwise

       |p−ψ(f)|+p(1−p) ≤ 2[(1−p)f²+p(1−f)²].

   For f≤1/2 the slack is (p−2f)² if p≥ψ(f), and p²+(2−4f)p otherwise. Complement for f≥1/2. The average signed residual is at most ⟨|p−ψ(f)|⟩, so for a nonempty list V=⟨p(1−p)⟩≤s/2+8t. This avoids the translated vectors entirely. With one row the same inequality proves |e_i|≤d+2t.

2. Shorten on the k₀=⌈32mt/s⌉ sites with largest p(1−p), using t≤2^(−15), so k₀≤m. Break the list into H≤2^k₀ nonempty fibers according to those bits. For a fiber of size l the normalized average coordinate variance is l^(−2) times the sum of normalized distances over unordered pairs, hence ≥(s/2)(1−1/l). Keep the original denominator m. Weight by l/M. On the fixed sites within-fiber variance is zero; on every other site its weighted mean is at most the original variance by total variance. Consequently

       (s/2)(1−H/M) ≤ (1−k₀/m)V ≤ (1−k₀/m)(s/2+8t),
       H/M ≥ k₀/m−16t/s ≥ 16t/s.

   Thus log M≤k₀ log 2+log(s/(16t))=O(mt+log(1/t)). The sites and fibers are for counting only, never supplied to the rule. This also shows why a putative positive-rate list cannot be hidden in bit correlations or balanced complements.

3. With t=min{2^(−15),(log(er)/r)^(1/5)}, union bound the final baselines directly at tolerance t and the fixed lists at 1/50 using Step 5 with v=1. Writing C′=(K+1)^⌈t^(−2)⌉ and B′=2^k₀ s/(16t), it suffices to take the ceiling of max{6/t,16 t^(−2)log(6 C′/t),16·50² log(12 C′ B′/t)}. It is O(t^(−4)log(er)+rt+t^(−2)log(1/t))=O(r^(4/5)log(er)^(1/5)) eventually. The same two radii and full private unit work. Alternatively, allowable branch probability ranges from .9/(1−t) to .99/(1.1−2t): multiplying through shows slack because 1.8t>.99t. This independently pays for estimation errors and point failures, without invoking a uniform d-dependent limit. This weaker upper alone resolves the decision if the tensor or chaining improvement is set aside.
