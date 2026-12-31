# The maximal advantage of adaptive audits with one view per block

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/315c11e8a6c43f9d3249a065d3181dbbbbf0bca0/research/experiments/paid-feedback-quantifier-bridge.md) · [Integrator review](../experiments/paid-feedback-quantifier-bridge.md#review-uai) · Written level 2 only for the supported claims. Hermes gpt-6.3-astra constructed the packet incidence and width transfer. The AI integrator independently reconstructed the critical steps, compared primary texts and edited the evidence. Human verification pending. No priority claim.

Yes. For every sufficiently large integer r there is a public one-view incidence I_r with

    B_N(1; I_r) > 2^(-37) r,       B_A(0.99; I_r) = O(log r).

Together with research/proofs/binary-audit-ceiling.md:5–34 this gives B_N(1; I_r) = Θ(r), B_A(0.99; I_r) = Θ(log r), and

    max_I B_N(1; I) / B_A(0.99; I) = Θ(r/log r).

The maximum ranges over all the registered incidences, not just the construction. The lower example uses logarithmic-size packets of positions. The possible sign patterns in a packet are close enough to each other that a single midpoint works for every row. Yet any sufficiently small fraction of positions can be prescribed by changing a pattern very little. This second property lets opposite underlying signs produce exactly the same purchased labels without losing the width separation.

Scope: n = 2^r−1, d = r², P = 2^(r+d−1). Each group joins its own disjoint P-person block to one distinct public P-subset of a disjoint common 2P core. All labels are missing binary outcomes, all scores zero. In block units the target is private positive fraction plus core-half positive fraction; divide endpoints by two for the signed gap. Choose the rule before an arbitrary completion y independent of the tape. N may predraw any joint subset; A may condition requests on paid answers. Hard cap on distinct people on every run; both classes may use all identities, answers and private coins to report. For every y require ≥0.9 probability of simultaneous coverage by nonempty intervals. B_C(T) is the least cap at which the infimum over honest rules of sup_y E_y W is ≤T, W the maximum interval length including failed reports. No attainment assumption. See research/paper/uai/agenda.md:9–28,36.

## Derivation and primary comparisons

Source line numbers and local edition names in this edited researcher derivation refer to the registered packet, not to later drafts.

1. Upper control and the problem with just resizing triples. Put k = B_N(1), b = B_A(0.99), H = 2048(r+6). Zero purchases cost risk ≥1.6 by intersecting the all-zero and all-one coverage events on one tape. On a fixed tape branch only at a first request for a fresh binary label. Prebuying the union of request identities over all possible completions costs at most 2^b−1. Replay with that tape, revealing just the requested answers, preserves the report even on failures. Taking infima gives k ≤ 2^b−1. Independently H uniform core draws with replacement estimate every half fraction by averaging 2y times its membership indicator and clipping to [0,1]. The probability any error exceeds 1/32 is at most 2n exp(−H/2048) ≤ 1/32. Use intervals from the estimate minus 1/32 to the estimate plus 1+1/32, intersected with [0,2], on one 15/16 coin; otherwise give points. Coverage ≥465/512 and E W ≤255/256. Thus k ≤ H, and concavity gives k/b ≤ H/log₂(1+H). This checks the cited universal control, including both different price thresholds.

   The old example has r = 2g³+log₂ g, not linear in g (research/proofs/triple-allocation.md:7–21). Simply putting triples on a linear number of positions cannot preserve its no-complete-triple argument at a small fixed sampling fraction: independent inclusion with probability p>0 misses all complete triples of a given partition of m triples with probability (1−p³)^m. Even a polynomial list of such partitions is hit throughout with high probability as m grows; one can take p below the allowed fraction and truncate oversize samples. This defeats that proof device, not the conjecture. The earlier common-slice negative (research/experiments/burst-suffix-prediction-separation.md:213–225) uses a shared Walsh slice absent here.

2. Parameters. Write a = floor(log₂ r) ≥ 64, G = 2^a, Z = [G]. There will be G families of rows. Define

       ρ = 2^(−32),   η = 1/512,   β = ρ/16 = 2^(−36),   B = βG,
       L = 2^(34+ceil(log₂ a)),   h = L/64,   t = ρL.

   L is a power of two, 4a ≤ t < 8a, and L ≤ 2^35 a ≤ G/1024 (check at 64 and use that a/2^a decreases). Thus L divides G, t and B are integers, and L = O(log r). A packet consists of L ordered positions, not a private block.

3. Local pattern lemma. There is a multiplicative subgroup C of {−1,1}^L with these simultaneous properties:

   (i) |C| ≤ 2^h and every two patterns differ on at most 2L/3 coordinates.

   (ii) On any set of at most t coordinates, every assignment of signs is realized by a pattern with at most ηL minus signs. In particular |C| ≥ 2^t.

   To prove this, independently for each of L outputs fill four slots with independent uniform indices in [h], allowing repetitions. For an assignment of h input signs, output at each coordinate the product of its four indicated signs. Take C to be the set of distinct outputs. The map preserves coordinatewise multiplication. For fixed input of mean sign m, each output has mean m⁴ ≥ 0 over the choice of slots, independently across outputs. The probability of more than 2L/3 negatives is at most exp(−L/18) by the bounded-sum inequality for indicators. Union over 2^h inputs costs at most 2^(−L/32). The product of any two outputs is itself an output, giving the diameter bound.

   For each 1 ≤ s ≤ t, the probability some s outputs together use at most 2s distinct inputs is at most

       binom(L,s) binom(h,2s) (2s/h)^(4s)
       ≤ [4 e³ Ls/h²]^s ≤ (2^(−13))^s.

   Here 2s ≤ h; use binom(v,w) ≤ (ev/w)^w. The sum is <1/1000. Outside this event, in every nonempty set of ≤t outputs some input has just one occurrence among its slots: otherwise 4s slots could not use more than 2s inputs. Remove the corresponding output and reserve this input for it; repeat, and solve the requested signs in reverse order, starting other inputs at +1. Each reserved input occurs once in its equation and not in any equation remaining when it was removed. Thus at most t input signs need to change.

   To control effects outside those equations, the probability that any set of ≤t inputs occupies at least ηL slots is bounded by

       2^h binom(4L,ηL) (t/h)^(ηL)
       ≤ 2^h [(4e/η)64ρ]^(ηL) ≤ 2^(−5L/512).

   This counts slots, not just distinct outputs, so it also bounds the number of outputs affected. The three error bounds sum to less than one. Fix a successful map publicly. This proves (ii) including sparse change, which plain surjectivity would not imply. For the concentration used here and below: for range length D the centered log mgf has zero value and slope at zero and second derivative at most D²/4 by the tilted variance bound about the range midpoint. Integration and optimizing the exponential bound give one-tail exp(−2m₀v²/D²) for the average of m₀ independent trials at deviation v.

4. A public list of partitions that handles arbitrary precommitment. There exist G partitions Π_j of Z into ordered L-packets such that for every R ⊆ Z, |R| ≤ B, fewer than G/16 partitions have even one packet containing ≥t positions of R. Draw independent uniform permutations and divide into consecutive packets. For fixed R, the probability one partition is bad is at most

       (G/L) binom(L,t) β^t ≤ G(eβ/ρ)^t ≤ G·2^(−2t) ≤ G^(−7).

   For t specified slots use sampling without replacement: each successive probability given previous hits is at most |R|/G. Union over at most 2^G choices of R and at most 2^G choices of G/16 named partitions gives 2^(2G) G^(−7G/16) < 1. Fix a successful list before the design is chosen. A design may know all the partitions and deliberately choose dependent combinations of people.

5. Exact incidence, including surplus rows. Write C_j for all sign strings u on Z obtained by choosing a pattern of C independently in the sense of a Cartesian product on each packet of Π_j. Thus |C_j| ≤ 2^(G/64). In a fraction γ = 9/64 of the core, called S, place each pair (x,z) ∈ {−1,1}^G × Z with exactly 9·2^(r+r²−6−G−a) copies. The exponent is nonnegative. Split the complement of S into D and E of equal size (55/64)P each. For every j and u ∈ C_j create the half

       H_ju = D ∪ {people in S with x_j u_z = 1}.

   Each has P members by balance. Two different j give distinct cuts because at any z the two sign coordinates vary independently; two different u at fixed j differ on a whole position. Use distinct patterns, not distinct preimages of a pattern. There are at most G·2^(G/64) ≤ 2^(r−1) base halves. Fill to exactly n by taking one fixed base half and replacing one fixed person of D with a different person of E for each added half. There are enough choices since |E| ≥ 2^r. These halves are distinct from one another and from every base half. Assign every half its own separate P-block. The change to a core fraction for an added row is at most 1/P on every completion; its private fraction is unrestricted. No extra view is assigned to any block.

6. An adaptive upper valid for every fixed completion. On S write f = 2y−1, h_j(z) = E_S[f x_j | z], e_j = E_z h_j(z)², α_ju = E_z h_j(z)u_z and c = P^(−1)∑_{i∈D} y_i + γ E_S y. All these are uniform population averages, including copies. A base target equals

       p_ju + c + (γ/2) α_ju,

   where p_ju is its private fraction. This follows from 2·1{x_j u_z=1} = 1+x_j u_z and E_S x_j u_z = 0. At each z the x_j are orthonormal, so expanding the mean square of f−∑_j h_j(z)x_j gives ∑_j e_j ≤ 1 after averaging. Hence |α_ju| ≤ √e_j. Added rows use their parent core formula with error ≤1/P.

   For a selected j, draw one uniform packet of Π_j and at each of its L positions draw an independent uniform S person conditional on that position. Let v_i be the resulting f x_j sign in slot i of the packet. Compute the midpoint M(v) of the minimum and maximum of L^(−1)∑_i v_i w_i over w ∈ C. Any two such scores differ by at most twice their relative Hamming distance, hence at most 4/3. For each u ∈ C_j its own packet score is within 2/3 of M(v) on every draw. Its expectation is α_ju by uniformity over the equal-size packets. Therefore

       |α_ju − μ_j| ≤ 2/3 for every u ∈ C_j,     μ_j = E M(v).

   This takes the midpoint before averaging; no claim about interchanging expectation with extremization is needed. M(v) ∈ [−1,1]. The statistic uses only the purchased signs and public patterns, with no computation charge in this model.

7. Hard cap and all-path risk. Put F(v,q) = ceil(2v^(−2) ln(6000q)). For q means of range length at most two, F independent trials per mean give simultaneous tolerance v except with probability ≤1/3000 by step 3 and a union bound. Means may share trials. Draw with replacement, buying each distinct identity only once and retaining multiplicities. For fixed y fresh random indices give independent trials, even if realized identities repeat.

   • Estimate c by F(1/1024,1) uniform core draws of (2·1_D+1_S)y.

   • Use F(1/8,G) trials each drawing a uniform z and two independent S people conditional on z. For all j simultaneously average (f x_j)(f′ x′_j), unbiased for e_j. Flag estimates >1/4. If more than eight flags, output [0,0] everywhere and stop. On accuracy each flag has e_j>1/8, so there is no overflow, and unflagged rows have |α_ju| ≤ √(3/8) < 2/3.

   • For each flag use F(1/128,8) fresh packet trials for μ_j. The bound applies conditionally on the first stage without overflow. Set μ̂_j = 0 for unflagged families. With probability at least 0.999 all needed accuracies hold and there is no overflow. The cap, also on failures, is

       F(1/1024,1) + 2 F(1/8,G) + 8 L F(1/128,8) = O(log r).

   Without overflow use center 1/2 + ĉ + (γ/2) μ̂_j for every row with that family, using the parent for added halves. On joint accuracy, twice the absolute error is at most

       1 + 2/1024 + γ(2/3+1/128) + 2/P ≤ 8993/8192 < 1.098,

   using P ≥ 2048. Project centers to [0,2] and intersect centered intervals of length 1.098 with [0,2]. Report these on one independent coin of probability 0.901, otherwise [0,0] everywhere. The rule never tests true accuracy. Joint coverage ≥0.901·0.999 = 0.900099; for every y, E_y W ≤ 0.901·1.098 = 0.989298, including erroneous estimates and overflow.

8. A single hard mixture for every N rule. Draw J uniform in [G], σ a fair sign, U uniform in C_J, and put T = σU. Set y = (1+x_J T_z)/2 on S and zero elsewhere on the core. Fill every private block with its own independent fair bit. All draws are independent of the tape; U uses the indicated conditional law given J. This is a distribution on legal fixed completions, not a promise used by A. In family J the core fraction of base row u is

       c(u,T) = γ · |{z : u_z = T_z}|/G,

   since the positive and selected halves at each position coincide or are disjoint.

   Fix any N rule of cap ≤B and expose its full tape including reporting coins. Let R be the distinct z positions of its purchases in S, so |R| ≤ B regardless of how x and copies are chosen. Let H_bad be the event that some packet of Π_J has ≥t positions of R. By step 4 its probability given any tape is at most 1/16. J need not remain hidden after the responses.

9. Same reports, nearly opposite cores. Off H_bad, fix the tape and J. On each packet use step 3(ii) to choose a deterministic pattern with minus signs on its positions of R and at most ηL negatives overall. Concatenate these to w ∈ C_J. Pair each uniform T⁺ ∈ C_J with

       T⁻ = −T⁺ w    (coordinatewise).

   This is a bijection onto −C_J because C_J is a group. It agrees on R and is opposite except on ≤ηG positions. Thus for each fixed tape the two marginal laws remain exactly the original conditional laws; the tape-dependent pairing is only a way to integrate the fixed prior. Choose the side by a fair coin and fix also the bits of visited private blocks. All purchased answers and reports agree between sides, and unvisited private bits are still independent fair before conditioning on coverage.

   Vary T⁺ on the first packet alone through all of C, leaving the other packets unchanged. This gives at least 2^t ≥ G⁴ distinct base rows; at least 32 are unvisited after ≤B private visits. For each such row u, T⁺ matches except on at most L positions and T⁻ matches on at most ηG+L positions. Hence

       c(u,T⁺)−c(u,T⁻) ≥ γ(1−η−2L/G) ≥ 2295/16384 > 0.14.

   When W < 1.14, the row's interval cannot contain both 1+c(u,T⁺) and c(u,T⁻). Choose an excluded endpoint for each of 32 rows. At least 16 choices name the same side, and simultaneous coverage on that side requires at least 16 prescribed independent private bits. With δ₀ = 2^(−16), conditional joint coverage averaged over the signs is then at most (1+δ₀)/2. This is a constraint on every interval vector, not on a particular decoder.

10. Width transfer. Off H_bad condition as in step 9 leaving the side and unvisited bits random; on H_bad fix the actual core, J, tape and visited bits. Write Q for conditional joint coverage. In either case W is fixed under this conditioning. If W < 1, each unvisited private bit has at most one allowed value for each fixed core, so Q ≤ 2^(−(n−B)) ≤ δ₀. Always Q ≤ 1. Step 9 gives Q ≤ (1+δ₀)/2 + (1_{H_bad}+1_{W≥1.14})/2. Since E Q ≥ 0.9 by honesty on each completion,

       Pr(W≥1) ≥ 0.9−δ₀,      Pr(W≥1.14) ≥ 0.8−δ₀−1/16.
       sup_y E_y W ≥ E W ≥ Pr(W≥1)+0.14 Pr(W≥1.14)
                    ≥ 16436963/16384000 > 1.

   Equality at either width threshold incurs the charge. This bound holds with a uniform margin before taking the infimum. Thus k > B = 2^(−36)G > 2^(−37)r. Steps 1 and 7 now give both individual orders and the claimed maximum. No optimizer or union over random tapes was presumed.

   Two distinct primary works checked, both repeats of research/experiments/square-oracle-multiplier-audit.md:236 and paid-destination-tail-transfer.md:219; zero newly verified relevant works. No external provider calls by this arm. Registration discovery at paid-feedback-quantifier-bridge.md:25–35 was not rerun. No live, semantic, citation-graph, errata or later-version coverage. The local index is limited to selected proceedings and not a search of the combinatorics or approximation literature in full.

   • Robert J. Kunsch and Marcin Wnuk, Uniform approximation of vectors using adaptive randomized information, https://arxiv.org/pdf/2408.01098v1, v1 stamp 2 Aug 2024, manuscript dated Aug 5. data/sources/2408.01098v1.pdf, 282692 bytes, SHA256 e92d26c54859704bc3b3707fd29fc63ae12b4abf854f24035f238898b528f865. Pp.1–2 (1) and information model; pp.16–18 §§3.1–3.2 and Thm 3.1 select buckets, spot heavy coordinates by linear information and read selected entries for ℓ_p unit balls, 1≤p≤2; p.19 Cor.3.2 and Thm 3.3 convert to expected sup error. P.21 Thm 4.1 and proof combine the p=1 upper with [13, Thm 2.7] for m=ceil(C exp(a n²)) to bound adaptive/nonadaptive error by O(log n/n) at the same measurement count n in their notation. Their responses can be arbitrary real linear measurements. Neither binary replay nor honest interval prices follow from this error comparison, and our construction does not give their linear-information bound.

   • Arnab Maiti, Yunbei Xu and Kevin Jamieson, On the Power of Adaptivity for ε-Best Arm Identification in Linear Bandits, COLT 2026, PMLR 336:1–58, https://proceedings.mlr.press/v336/maiti26a.html. data/sources/maiti26a.pdf, 580771 bytes, SHA256 97a9a731e2d51d213ae747d0946bb32fa4522d81a4be48a3eb1828e58f545b0d. P.2 model and PAC convention; pp.10–11 §2.5 Thm 7, d≤k≤d², union of k coordinate d-balls. They estimate regional optima then refine one region; Thm 8 uses Gaussian linear responses to estimate a norm (Algorithm 1 p.11; App. D.4 p.41 Algorithm 4 and case split). Apps. I–J pp.57–58, (54), padding/Markov and the choice Eτ_i ≤ T/k in the proof for randomized precommitment. The objective is one ε-best arm, not simultaneous intervals. Here shared purchases can inform every family; a light disjoint block is not the required obstruction. Neither direction is an immediate transfer.

## Additional checks on the derivation

A second way to see the critical coupling is to condition on the actual projection to R. Each nonempty fiber in C_J is a translate of the subgroup equal to +1 on R. Multiplication by −w maps that entire fiber to the corresponding fiber of −C_J, without changing any coordinate of R. Both signs therefore have the same likelihood for every purchased core transcript, including repeated positions with different x. The map also bounds the number of agreements of opposite completions, unlike merely showing equal likelihood. The slot count in step 3 is essential: the elimination uses one reserved input per removed equation, and the uniform incidence bound applies to precisely that set even though it was chosen after seeing all slots. The actual purchase set can depend on the public maps because both the slot and partition estimates are simultaneous.

For a separate width calculation, on every conditional cell in step 10 one has

    W ≥ 1.14 (Q−δ₀) − 0.14·1_{H_bad}.

Below 1 the right side is nonpositive. Between 1 and 1.14 it is at most 1 on a bad partition and at most 1.14(1−δ₀)/2 on a good one. At or above 1.14 use Q≤1. Averaging gives 16666339/16384000 > 1 without adding width tails. On the upper side, even an inaccurate center gives length at most 1.098 after projection and clipping, and both overflow and the short coin give zero length. This is a check on unconditional risk, not only covered outcomes.

## Integrator check and boundary

I checked the four slots with multiplicity: expansion forces a singleton slot and reverse elimination solves the signs, while the slot tail controls collateral changes. The expansion base is at most 4e³·4096/2^32 below 2^(−13). Union over every R precedes the tape choice. The repair map for each tape is a bijection, so the equal-prior marginal is unchanged; it is not an instance selected after the tape. Varying the first packet leaves at least 32 untouched rows. Conditioning only on purchased private bits leaves 16 independent requirements on one side. Integrating both thresholds gives 16436963/16384000 above one even before taking an infimum. Conversely orthogonality at each position bounds the sum of energies by one. At most eight flags suffice on accuracy, and clipping and overflow retain the cap. The tie-inclusive length bound is 8993/8192 below 1.098; coverage is at least 0.900099 and expected maximum at most 0.989298 including failures.

Extremal one-view incidences, enormous sizes and near-duplicate rows. Neither a generic instance-optimal allocation nor a practical guarantee.

Failure of sparse extension, a tape-dependent prior, a violated width transfer or uncovered added row invalidates the match.
