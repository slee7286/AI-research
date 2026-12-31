# Growing read via recoverable restrictions

[Decision and independent check](../experiments/square-heading-necessity-certificate.md#review-uai) · 31 December 2026 · Written proof or proof audit, level 2. Hermes gpt-6.3-astra assisted with the argument, challenges and writing. The AI integrator reconstructed and edited the result. No formal verification, human sign-off or priority claim.

## 1. Incidence certificate and conclusion

For every sequence of public finite cohorts let V be the M missing binary labels. Write the g-th requested signed gap as c_g + ε F_g y, where c_g=(k_g−S_g)/h_g, a_g=εh_g, F_g=1_{g∩V}/a_g, and ε>0. Scores in [0,1], known outcomes, missing pattern and memberships are fixed. A rule is chosen before any fixed completion y, which cannot see the coins. U samples a uniform b-subset, N precommits any random subset, A chooses sequentially from public data, coins and previously purchased labels. Count each distinct label once, at most integer b on every run. Nonempty intervals may use the entire labeled transcript, identities and private coins. Require joint coverage ≥.9 for every y. B_X is the least b where the infimum of sup_y E_y W over honest rules in X is ≤ε, W the largest endpoint distance including failures. D_X=M−B_X. All logs are natural.

A certificate consists of public sets E_j covering V, each label in **at most two** of these sets, and positive count scales t_j. Put m_j=|E_j|, L_j=1_{E_j}/t_j (j=1,…,J). Suppose J→∞, log J=o(min_j t_j), max_j t_j/m_j→0. The growth conditions are on the priced rows. The examples also have log K=o(min_g a_g) and max_g a_g/|g∩V|→0 for K requested rows. Assume fixed C≥1, 0<ρ≤1, independent of cohort size:

* Synthesis: F=P L with every row of P having absolute sum ≤C.
* Recovery on restrictions: there is a public distribution on subsets S of V with active lists H(S), and for each j∈H(S) a row v_{j,S} of absolute sum ≤C with

      L_j = v_{j,S} F diag(1_S),          Pr_S(j∈H(S)) ≥ ρ  for each j.

The probability bound is marginal, not a demand that all rows can be recovered together. Equality is on **all columns**, so E_j⊆S whenever active. The mask restricts possible truths in a converse, not the auditor's observations. Signed coefficients are allowed. No inverse of the unmasked matrix is required.

Put R_j=Σ_{e∈E_j} z_e and ψ_j(r)=exp(−t_j²/r), with ψ_j(0)=0. Optimize over z_e≥0 subject to Σ_j ψ_j(R_j)≤.1:

    Q=min Σ_e 1/(1+z_e),      O=max Σ_e z_e/(1+z_e).

Use Q_u,O_u when all z_e must be equal. Then, eventually, with factors depending only on C and ρ,

    B_A ≍ B_N ≍ Q,      D_A ≍ D_N ≍ O,
    B_U ≍ Q_u,          D_U ≍ O_u.

One incidence-aware precommitment attains both bounds for N, and one fixed-size uniform design does so for U. These are separate comparisons, not subtraction of approximate prices. The identity certificate recovers the read-two law, with singletons allowed. No output read bound occurs.

**Checkable special case.** If missing labels partition into cells and every requested missing set is a union of at most d cells for fixed d, take a row per used cell and t_j=min_{g containing cell j} a_g. Synthesis uses coefficients t_j/a_g≤1. For each cell fix a minimizing witness group. Include each whole cell independently with probability 1/2. Activate a cell if it is included and every other cell of its witness is excluded. The witness row itself now recovers it; ρ=2^(−d) suffices. This gives the theorem whenever the cell growth conditions hold, regardless of how often a cell recurs. Disjoint cells are not required by the general statement; see §5.

## 2. Constructing a hard-budget audit

This part reconstructs audit-odds.md:26–50 on the priced rows. The constraint forces R_j≤t_j²/log 10. There ψ_j is increasing convex (the second derivative for r>0 has sign t_j²−2r). Compactness follows from the cover. The complementary objectives have a common optimizer. For either program the purchase sum dominates m_j²/(m_j+R_j) by Cauchy–Schwarz and hence diverges; constant odds min_j(t_j²/m_j)/log(10J) are feasible, giving omissions at least half of min{M,min_j t_j²/log(10J)}, also divergent.

For synthesis use the program with scales u_j=t_j/C. Dividing feasible odds by C² makes them feasible there; purchases increase by at most C² and omissions retain at least 1/C². This applies also to constant odds. In this paragraph through the end of §2 take an optimizer z at scales u, objectives Q',O'. Write β_j=max{exp(−u_j²/R_j),1/(20J)} (zero exponential at zero load), ℓ_j=log(1/β_j), w_j=u_j²/(m_jℓ_j). Thus Σβ_j≤.15 and R_j≤m_jw_j. Set

    l_e=min({z_e} ∪ {max(1,w_j): e∈E_j}),
    p_e=1/(1+l_e/256),       q_e=1−p_e.

Since l_e≥min(z_e,1), q_e≥z_e/[257(1+z_e)]. Bounding a maximum by a sum and using incident Cauchy–Schwarz gives

    μ=Σp_e ≤256[Q'+Σ_j m_j/(1+w_j)] ≤768 Q',   ν=Σq_e ≥O'/257.

Indeed each label is charged at most twice in the row sum. For constant z, z≤w_j throughout, so no clipping changes the odds.

First buy independently with probabilities p_e; estimate each count by Σ_{e∈E_j} I_e y_e/p_e with purchase indicators I_e. On any fixed completion each centered term has variance ≤l_e/256 and magnitude ≤max(1,l_e/256). At |s|=8ℓ_j/u_j the scaled magnitude is at most max(8ℓ_j/u_j,8u_j/(256m_j))≤1 eventually, uniformly. The exponential series gives log E exp(sX)≤s²E X² for centered |sX|≤1. Hence the two log moments of each error are ≤s²R_j/256≤ℓ_j/4. The threshold u_j/2 costs 4ℓ_j. Joint failure is ≤2Σβ_j³. Divide estimates by t_j, synthesize using P, multiply by ε and add c. On success all centers are within ε/2; output radius ε/2 unconditionally.

For N condition the public subset law on purchases ≤4μ and omissions ≥ν/2. Acceptance probability ≥1−1/4−4/ν≥1/2 eventually by Markov and the variance of independent omissions. Retain the **original** weights: conditional failure ≤4Σβ_j³≤4(.15)³<.1 without conditional unbiasedness. Take the largest integer cost in the support. Both hard bounds hold on every run.

For U use a uniform subset of size ⌈Mp⌉ with common p from the constant program and weight by the reciprocal of p'=⌈Mp⌉/M. For X counting sampled members of any fixed T-set, E exp(vX)≤(1−p'+p'exp(v))^T: expand the product for v≥0, using inclusion probability (Mp')_k/(M)_k≤(p')^k for k distinct labels (falling factorials, probability zero past size); use the complement T−X for v<0. Apply to the fixed positive set at v=s/p'. The preceding centered bound still holds since inverse odds (1−p')/p' only decrease. The additive one in either cost is harmless by divergence. No conditioning on a vector of local counts is used.

## 3. Purchases: pooling different experiments

Fix b with infimal risk ≤ε and choose **one** honest rule with risk ≤21ε/20. Subtract c and divide its intervals by ε. For truths zero off S, interval arithmetic with v_{j,S} and multiplication by t_j give intervals covering all active counts together whenever the original vector covers, with lengths ≤Ct_j W/ε. Taking closed hulls and reversing endpoints for negative coefficients is harmless. The transformation is a decoding device, not extra information for the auditor.

On the priced incidence graph take a cut locally maximal under single-vertex moves, using the labels in two rows as edges. For each j keep its singletons and crossing edges, a block of n_j≥m_j/2 labels. Within each side the blocks are disjoint and meet no other row on that side. For each S test its active rows on each side separately. All blocks used are inside S. Outside the selected blocks set labels to zero. In each block independently hide a fair bit by placing uniformly one of two totals

    d_j=⌈3Ct_j⌉,    T_0=⌊(n_j−d_j)/2⌋,    T_1=T_0+d_j.

Eventually d_j≤⌈3n_j/4⌉. Decode by unique containment with fixed fallback. Joint correctness holds on coverage and W<3ε, so vector success ≥.9−(21/20)/3=11/20. For active j write x_j(S) for expected distinct purchases in its block, e_j(S) for probability of error **only** at j in its side's full run. Across the two experiments at a fixed S, Σx_j(S)≤2b, Σe_j(S)≤.9 by disjointness. These are tests of the same rule, not two rounds.

For precision, here is the stopped comparison from two-incidences.md:13–27 and uniform-fractions.md:24–43. Drop subscripts. If x≥n/320, m≤640x. Otherwise include in the analysis a fair nominal vector Z and the tape. Compare truth bits Z under P₁ to Z flipped only at j under P₂. Stop before distinct block purchase ⌊n/16⌋+1, recording censoring or the uncensored report. The event of no censoring and decoding Z has masses ≥11/20−x/(⌊n/16⌋+1)≥1/2 and ≤e≤9/20 respectively: forgetting Z gives the same original side law, with that decode a singleton error in the second experiment. Conditional on tape, Z and history, consistent placements reproduce the choices and remain uniform. After s fresh replies with h ones the next probability is (T−h)/(n−s). Before censoring each color has at least ⌊n/8⌋−⌊n/16⌋+1≥n/16 left. Both probabilities lie in [1/16,15/16] and differ by ≤16d/(15n). Using log v≤v−1, each Bernoulli divergence is ≤20(d/n)². Only fresh replies in this block contribute. Factoring path probabilities and grouping by the event gives

    20(d/n)²x ≥ KL(P₁||P₂) ≥ −½ log(4e(1−e)) ≥ .001 log(10/e).

The last inequality holds at .45 and follows below by the left slope ≥1/11 in log(1/e); e=0 is impossible in the light case. Since d≤4Ct_j eventually, this bounds m_j² log(10/e_j(S))/t_j² by 1,280,000 C² x_j(S) in the light case. No depleted likelihoods are compared.

**Combining masks.** For each j take conditional means of x_j(S), e_j(S) over its activation. Their sums are ≤2b/ρ and ≤.9/ρ respectively. Select for that j a single active S where both entries are at most three times their respective conditional means (union of Markov bounds; zero means are automatic). Denote them x*_j,e*_j. Then Σx*_j≤6b/ρ and

    α_j=ρ e*_j/30 + 1/(100J),      Σα_j≤.1.

For e*_j>0, log(1/α_j)≤log(10/e*_j)+log(3/ρ), at most a constant multiple depending on ρ of log(10/e*_j). With ℓ_j=log(1/α_j), in both heavy and light cases

    m_j f_j ≲_{C,ρ} x*_j,       f_j=1/(1+t_j²/(m_j ℓ_j)).

Setting each label's odds to the minimum incident t_j²/(m_jℓ_j) is feasible and costs at most Σ m_j f_j, proving Q≲b. For U, x*_j=(b/M)n_j for **every** selected test. The constant minimum over all rows costs M max_j f_j≲b. This proves the uniform converse without replacing a random count by its mean in a likelihood ratio. Selecting different masks works because we first pool the errors and costs; choosing an arbitrary favorable prior for each row would lose the joint charge.

## 4. Omissions: one transcript, many restrictions

Mix independent fair labels independently of the full tape. After fixing the tape, every assignment agreeing on the purchased bits reproduces the same path, stop and report, by induction. Thus at a reached leaf the unseen bits are still independent fair. Apply this finite-input argument for almost every tape and integrate. Let H be joint conditional coverage there. Since E H≥.9 and Pr(W≥2ε)≤21/40, the event G={W<2ε,H≥1/4} has probability ≥.9−21/40−1/4=1/8. This does not condition on successful coverage.

Fix **one** such leaf, with n_j now its number of unseen labels in E_j. For any mask S, average H over the unseen bits outside S and choose a fixing with residual joint coverage ≥1/4. This may differ by mask. Subtract from the normalized intervals the contributions of all fixed bits (including purchases). Apply v_{j,S} and multiply by t_j. The active unseen counts now have simultaneous coverage ≥1/4 by fixed intervals of lengths <2Ct_j. Since E_j⊆S whenever active, **none of the n_j unseen labels in that row has been fixed away**. Hence each such count is Bin(n_j,1/2), and its n_j is the same for all masks activating it. Redrawing the leaf for each mask would not establish this.

For active j let η_j denote the miss probability in this slice. Its indicator of coverage depends only on the row's remaining bits. Integrate one bit at a time in the product of the indicators. Cauchy–Schwarz replaces the at most two affected factors by their root mean squares (use a dummy one for a singleton). Subsequent squaring simply continues averaging their original squares. Thus 1/4≤∏(1−η_j)^(1/2), implying Ση_j≤2 log 4; each coverage is also ≥1/4. The argument is on **priced** rows only.

Here is the tail conversion of omission-packing.md:43–57 with the extra activation charge. Put A=Ct_j and n=n_j>0. The largest fair binomial atom is ≤√(2/n): at 2k it equals ∏_{i=1}^k(1−1/(2i))≤(k+1)^(−1/2), and an extra bit cannot increase it. At most 3A integers fit, so n≤288A². For n≥16A the interval excludes the whole upper tail from n/2+A or the reflected lower tail. Tilt to independent bits of mean 1/2+u, u=(A+√n)/n<1/2 eventually. The upper tail then has mass ≥3/4 by Chebyshev. The likelihood ratio has second moment (1+4u²)^n under the fair law, so η_j≥(9/16) exp(−8−8A²/n) by Cauchy–Schwarz and symmetry. Take

    H_ρ=4096+288 log(1/ρ),      T=C² H_ρ.

As 8+288[8+log(50·16/9)]<4096, exp(−T t_j²/n)≤ρ η_j/50 in this range. For 0<n<16A the charge is ≤exp(−256A); for n=0 use zero. Sum over active rows, average over masks and divide by the minimum activation probability. On the fixed leaf,

    Σ_j ψ_j(n_j/T) ≤ (2 log 4)/50 + J exp(−256 C min_j t_j)/ρ < .1

with constant slack eventually. Giving unseen labels odds 1/T and others zero shows O≥(M−b)/(T+1) by the hard cap. It is a feasible-vector witness, not a proposed posterior-dependent design.

For U write q=(M−b)/M; q=0 is trivial. For μ_j=q m_j≥32 log J the complement expansion of §2 yields log E exp(v(n_j−μ_j))≤μ_j v² at |v|≤1. With v=−1/4, Pr(n_j<μ_j/2)≤exp(−μ_j/16). These bounds all hold simultaneously except on mass ≤1/J, so choose a leaf also in G. Constant odds q/(2T) charge no more on these large rows; all small means together add ≤J exp(−T (min_j t_j)²/(16 log J))=o(1). Hence O_u≥(M−b)/(2T+1). Together with §2 and class inclusion these are the claimed separate endpoint bounds.

## 5. Correlation and the transition

For a disjoint component with k equal rows of size m, common scale a and constant internal read r=1 or 2, let N=km/r. Its average odds cannot exceed z=a²/[m log(10k)]: Jensen on the row charges uses the double count of loads with factor r. Convexity of 1/(1+z) and concavity of z/(1+z) bound its purchases below and omissions above by N/(1+z) and Nz/(1+z). For a fixed number p of disjoint components, using log(10pk) instead gives simultaneous feasibility with constant odds within each component. Thus sum these prices separately up to constants. For U use the minimum z across components and the whole M. This uses independent *sets of labels* in the decomposition, not independence of requested errors.

**Core plus overlapping residuals.** Add the same c labels to every vertex of any regular loopless multigraph of K growing vertices and missing degree r, disjoint from its edge labels. Take equal a=εh, log K=o(a), a=o(min(c,r)). A core row plus the incident rows work: synthesize by addition, restrict to core or all edges with equal probability. Each edge is still read twice off the core. With M=c+Kr/2, x=a²/c, y=a²/[r log(10K)], w=min(x,y), the optimized prices are

    B_A ≍ B_N ≍ c/(1+x)+(Kr/2)/(1+y),
    D_A ≍ D_N ≍ cx/(1+x)+(Kr/2)y/(1+y).

The uniform prices are M/(1+w), Mw/(1+w) up to constants. Core uncertainty is charged once even when it dominates every report. A cycle with equal parallel bundles has distinct groups and no private labels.

**Same row sizes and same read of every label, different purchase and omission orders.** Let n→∞, s=n⁴. Index K=n⁵ groups by (i,j,k,l,h)∈[n]⁵. All labels are missing, scores zero. Distinct cell keys below denote disjoint labels. Every group contains the common n²s-cell and four s-cells indexed separately by j,k,l,h, one per coordinate (different coordinates use different keys). Add these cells:

* Thin layout (d=1): one s-cell keyed by (i,j,k,l) and one (n−1)s-cell keyed by i.
* Thick layout (d=n): if i=1 add just one ns-cell keyed by (1,j,k,l); otherwise add just one ns-cell keyed by i.

All rows are distinct: the markers recover the last four coordinates, and the remaining keys distinguish i. Both have size m=(n²+n+4)s, total M=(n⁴+2n²+3n)s. In each, n⁴s labels have read n, [n(n−1)+4n]s have read n⁴, n²s have read n⁵. Match identities within read classes. Under fair bits the correlation of any two counts is ≥n²/(n²+n+4)→1. The risk itself is distribution-free.

Set a=√(ts), ε=a/m, 1≤t≤n³. Then log K=o(a) and a/s≤n^(−1/2); all cell hypotheses hold. There are at most seven cells per requested row. Put L=log n. Uniformly over this range,

    B_A ≍ B_N ≍ M dL/(dL+t),       D_A ≍ D_N ≍ M t/(dL+t),
    B_U ≍ M n²/(n²+t),             D_U ≍ M t/(n²+t).

Indeed the read-n class consists of n⁴/d cells of size ds, hence mass n⁴s and odds of order t/(dL). The i-only cells number n or n−1, size of order ns, mass of order n²s and odds of order t/(nL). Markers have mass 4ns and odds of order t/L. The core has mass n²s and odds of order t/n². The core has the smallest odds up to constants. To check domination for both optimized prices, a component of mass W and odds of order t/H contributes relative to the first class at most a constant times (W/(n⁴s)) max(1,H/(dL)) for purchases, and (W/(n⁴s)) max(1,dL/H) for omissions. Both are bounded for each of the other three components. No subtraction of asymptotics is involved.

At t=1, thin saves order n times as many labels as thick; at t=n³, thick costs order n times as many purchases as thin. Both have the same uniform orders. The actual transitions are at t of order L, nL and n² respectively; the range also crosses the original equal-row scale m log K/s of order n²L. Applying the constant-odds constraint directly to the K requested rows would use t/(Θ(n²L)) instead of Θ(t/n²), understating uniform savings at t=1 and overstating uniform purchases at t=n³ by order log n. Thus even the raw uniform extrapolation fails. This does not contradict audit-odds.md:73–79, which requires read two.

## 6. Independent checks of the comparison

A design not using the conditioned joint mask checks the paired layouts. For a class of k disjoint cells of size m' take ℓ=log(80k), z=a²/(m'ℓ), p=1/(1+z/4096). Buy exactly ⌈m'p⌉ uniformly within each cell, using its actual fraction in the inflated positive count. For U use the largest p across classes, round up once globally and use that fraction. At |v|=56ℓ/a, the fixed-size positive-set expansion in §2 bounds each centered log moment by 3136ℓ/4096<ℓ (scaled magnitude ≤max(56ℓ/a,56a/(4096m'))≤1 eventually). Error exceeding a/14 costs at most 2 exp(−3ℓ) per cell; summing across four classes gives <.1. Each sum uses ≤7 cells, so radius ε/2 works. Pre-rounding purchases and omissions per cell both diverge uniformly since a=o(m') and a²/log K→∞; rounding loses no order. This gives the paired upper bounds without a random total cost or conditioning.

Conversely, hold everything except the read-n cells at zero. Choose one reporting row per such cell. The rows then isolate equal disjoint blocks using the original denominators. The private-block purchase test (research/proofs/private-audit-blocks.md:7–27) directly forces order (n⁴/d) min{ds,(ds/a)² log(1+n⁴/d)}, the displayed optimized purchase order. For the savings check, a common narrow fair leaf can be sliced separately for each class by fixing all other unseen cells. Its residual sums within that class are independent. The product bound in §4 then uses exponent one, and Jensen limits the class omissions by a constant times k min{m',a²/log(10k)}. Summing yields the displayed optimized omission order. For U, the core alone forces the uniform purchase fraction by the one-block stopped test with expected purchases (b/M)n²s, and its unseen count is ≤288a² on a good leaf after slicing; the uniform lower-tail bound of §4 gives the uniform omission order. This check uses neither a simultaneous inverse nor a shared independence hypothesis for the output rows.

The restrictions are for lower bounds, not observed covariates. This is sufficient, not necessary or known efficiently recognizable. It does not settle arbitrary high-read incidence. See [read two](audit-odds.md) for antecedents and [the agenda](../paper/uai/agenda.md) for scope. The two new pooling arguments require bounded synthesis and recovery norms and marginal activation bounded away from zero; a subfamily recovered with vanishing probability cannot be priced this way.
