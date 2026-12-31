# An adaptive price gap at fixed slack

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-uai). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra derived the triple partition and joint-width argument. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

For every integer a ≥ 8 put g = 2^a, m = g³, r = 2m + a, n = 2^r − 1, d = r² and P = 2^(r+d−1). There exist public incidences with one distinct half-core per private block for which

    1 ≤ B_A(0.99) ≤ O(log g),           B_N(1) > g/64.

Thus the ratio grows at least as Ω(g/log g) along this sequence. The advantage survives a fixed width concession to precommitment. The adaptive rule needs to know which triples of positions to sample together, not which small part of the population to oversample.

All labels are missing binary outcomes, all scores zero. Each of n groups consists of its own disjoint P-block and P people from a disjoint common 2P core. In block units its target is the sum of the two positive fractions. Divide endpoints by two for the signed gap. The price at T is the least hard cap on distinct purchases for which the infimum over honest rules of sup_y E_y W is at most T, W the maximum nonempty interval length, failures included. A rule is fixed before nature chooses a completion y independent of the random tape. Joint coverage must be ≥ 0.9 for every such y. A may use past answers; N may preselect any joint subset law. Both may use all identities, answers and report coins. No assumption that an infimum is attained.

## Derivation

1. Public partitions that a small purchase set cannot serve all at once. Let Z have 3m positions, b = g/64. There are g partitions Π_j of Z into m triples such that every set R of ≤ b positions contains a whole triple in fewer than g/16 partitions. To see this, use independent random permutations grouped in threes. For fixed |R| = b, a given partition has such a triple with probability at most m(b/(3m))³ ≤ g^(−3), by sampling without replacement and summing over the m triples. Union bound over R and g/16 named partitions: the probability of any violation is at most

    (3m)^b g^(g/16) g^(−3g/16) ≤ g^(4b + g/16 − 3g/16) = g^(−g/16) < 1.

Extend smaller R to size b. Fix one such list publicly, once and for all. No independence of the auditor's purchases is involved.

2. Incidence. Set γ = 9/64. In a region S of fraction γ of the whole core, give equal multiplicity to each (x,z) in {−1,1}^g × Z. This takes exactly 3·2^(r+d−6−g−3a) copies per pair; the exponent is nonnegative since r = 2g³+a and a ≥ 8. Fix D to be half the complement of S in the core, also integral. For each j take all sign vectors u on Z with product +1 on every triple of Π_j. For each such row let

    H_ju = D ∪ {in S : x_j u_z = 1}.

There are four choices per triple, so g·4^m = 2^r rows before deleting one arbitrary row. Assign the remaining rows bijectively to the n private blocks. Every H has size P by balance of x_j. Distinct j give different cuts by independence of the public x coordinates; different u for the same j differ on a full position. All indexing, partitions and copy coordinates are public. There is no second report on any private block.

3. Reduction on any fixed completion. On S let f = 2y−1. Write h_j(z) = E[f x_j | z,S], e_j = E_z h_j(z)² and α_ju = E_z h_j(z)u_z, all uniform finite averages over the indicated populations. Set c = P^(−1)∑_{i∈D} y_i + γ E_S y. With p_ju the row's private fraction, its target equals

    p_ju + c + (γ/2) α_ju.                                      (1)

Indeed 2·1{x_j u_z = 1} = 1 + x_j u_z and E_S x_j u_z = 0. At fixed z, expanding the nonnegative mean square of f − ∑_j h_j(z)x_j gives ∑_j h_j(z)² ≤ 1. Thus ∑ e_j ≤ 1 and |α_ju| ≤ √e_j. The paired screen below uses the idea of one-view-audits.md:60–95; the new part is the triple measurement and its converse.

4. One statistic for every u in a selected family. Choose a uniform triple of Π_j, and at each of its three positions independently draw a uniform person of S conditional on that position. Call the three observed f x_j signs v_1,v_2,v_3. Put μ_j = E[v_1 v_2 v_3 / 3]. For any admissible u the three signs v_i u_{z_i} have product v_1 v_2 v_3. Their average is either 1 or −1/3 if that product is positive, and either −1 or 1/3 otherwise. Its distance from the product divided by three is always 2/3. Its expectation is α_ju, since the triples partition Z. Therefore

    |α_ju − μ_j| ≤ 2/3  simultaneously for all u.              (2)

This is a deterministic inequality on means, not a probability bound requiring a union over 4^m rows. It allows arbitrary labels even on different copies of the same (x,z).

5. Hard-capped adaptive policy. For h means of range length ≤ 2 use L(v,h) = ceil(2 v^(−2) ln(6000h)) independent trials per mean, sharing trials across means when indicated. For a centered variable the log mgf has value and slope zero at zero and second derivative the tilted variance, ≤ 1 by comparison to the range midpoint. The exponential bound in both tails and a union bound give failure probability ≤ 2h exp(−L v²/2) ≤ 1/3000 for tolerance v. All draws are with replacement, buying only the distinct union and retaining multiplicities. For fixed y fresh independent indices suffice for independent trials.

   • Estimate c using L(1/1024,1) uniform core draws of (2·1_D + 1_S)y.

   • On each of L(1/8,g) trials draw one uniform z, then two independent uniform S people at z, including their copies. For all j use the product (f x_j)(f′ x′_j) to estimate e_j. Flag estimates > 1/4. On accuracy each flag has e_j > 1/8 and every unflagged |α_ju| ≤ √(3/8) < 2/3. If more than eight flags occur, return points everywhere and stop; this is a screen failure.

   • For each flag use L(1/128,8) fresh trials of the statistic in step 4, producing μ̂_j. Set μ̂_j = 0 for all other families. Conditional on the screen without overflow the same bound applies to at most eight means. Thus simultaneous accuracy of all stages with no overflow has probability ≥ 0.999. On that event |α_ju − μ̂_j| ≤ 2/3 + 1/128 everywhere.

The cap on every path, counting both rounds, is at most

    L(1/1024,1) + 2 L(1/8,g) + 24 L(1/128,8) = O(log g).

6. Reporting. When there is no overflow, center at 1/2 + ĉ + (γ/2) μ̂_j. Twice the absolute error on joint accuracy is bounded by

    1 + 2/1024 + (9/64)(2/3 + 1/128) = 1.0968017578125 < 1.098.

Project centers to [0,2] and intersect the centered intervals of length 1.098 with [0,2]. Use these intervals for all rows on one independent coin of probability 0.901; otherwise return [0,0] everywhere. No true accuracy flag is used. Joint coverage is at least 0.901·0.999 = 0.900099. For every completion E W ≤ 0.901·1.098 = 0.989298 even on estimation errors. With zero purchases the all-zero and all-one completions have identical reports at fixed tape and both are covered on tape mass ≥ 0.8; there W ≥ 2. Hence zero-budget risk is at least 1.6 and the denominator is positive.

7. One lower test for all N laws. Independently of the tape draw J uniform on [g], a fair sign σ and, given these, a vector T uniform on sign strings with product σ on every triple of Π_J (independent uniform allowed patterns across triples). On S set y = (1 + x_J T_z)/2, on the rest of the core set y = 0, and in each private block repeat an independent fair bit throughout. This is a mixture of fixed completions chosen without seeing the design realization. In family J the core term for u is exactly

    C(u,T) = γ · |{z : u_z = T_z}|/(3m),                       (3)

because the selected and positive halves at a position either coincide or are disjoint.

Fix any N rule with cap ≤ b, including all report randomness on its tape. Conditional on the tape the purchased subset is fixed. Let R be the z positions bought in S; |R| ≤ b even if some positions are sampled through many different people. Let H be the event R contains a triple of Π_J. By step 1 and independence of J, Pr(H) ≤ 1/16, uniformly in the tape. This also covers deliberate, correlated purchases of many complete triples for chosen families.

8. Compare opposite signs on exactly the same report. On Hᶜ fix J and the tape. Pair each product-+ string T⁺ with a product-− string T⁻ by flipping all three signs on untouched triples and just one deterministically chosen unobserved sign on each touched triple. There is always a free sign. This is a bijection and preserves every purchased S reply. Equivalently, conditionally generate the pair by drawing T⁺ uniformly, then choose its side by a fair coin. The marginal prior for either side is the original one for every fixed tape; the pairing is for analysis only. Fix also the bits of visited private blocks. Both sides have the same transcript and report; all unvisited private bits remain independent fair, before conditioning on any coverage event.

Consider the 3m rows obtained from T⁺ in family J by changing the allowed pattern on just one triple to any of the other three. After the deletion and visits at least 3m−1−b ≥ 32 remain unvisited. On every such row u, outside at most b+1 triples we have u = T⁺ = −T⁻ positionwise. Thus

    C(u,T⁺) − C(u,T⁻) ≥ γ(1 − 2(b+1)/m) ≥ γ(1 − 4/g²) > 0.14.

If W < 1.14, that row's one interval cannot contain both 1+C(u,T⁺) and C(u,T⁻). On at least 16 of 32 such rows the excluded endpoint belongs to the same side. For that side, covering every row requires at least 16 prescribed independent private bits, probability ≤ δ₀ = 2^(−16). Consequently the pair's conditional joint coverage is at most (1+δ₀)/2. It would not suffice merely to hide σ: the many common unvisited rows force the interval conflict even for a reporter orienting each row differently.

9. Charge width without discarding failures. On Hᶜ use the conditioning in step 8, leaving the fair side and unvisited bits random. On H fix the true core, tape, J and visited private bits. In either case W is fixed; write Q for conditional joint coverage. If W < 1, even at fixed core each unvisited row permits at most one of its two private bits, so Q ≤ 2^(−(n−b)) ≤ δ₀. Always Q ≤ 1, and by step 8 on Hᶜ with W < 1.14, Q ≤ (1+δ₀)/2. Since E Q ≥ 0.9, these give

    Pr(W ≥ 1) ≥ 0.9 − δ₀,
    Pr(W ≥ 1.14) ≥ 2·0.9 − 1 − δ₀ − Pr(H).

For the latter, bound Q by (1+δ₀)/2 plus half each of the indicators of H and W ≥ 1.14. At equality the width is charged. For each honest rule,

    sup_y E_y W ≥ E W ≥ Pr(W ≥ 1) + 0.14 Pr(W ≥ 1.14)
        ≥ 0.9 − δ₀ + 0.14(0.8 − δ₀ − 1/16)
        = 1.00323260498046875 > 1.

This is a uniform margin at cap b, hence survives the infimum. Large widths, including those on rare failures, contribute to the left throughout. The proof compares optimal prices, not this adaptive reporter with a particular fixed design.

## Independent check

For the arithmetic below, the lower numerator includes the private-bit cost even when the common parity is learned; it is not a conditional width divided by coverage. In the packing construction g ≥ 256 ensures γ(1−4/g²) ≥ 147447/1048576 > 0.14. For each fixed triple, if k of its three corrected signs are negative, their mean is 1−2k/3 and the subtracted statistic is (−1)^k/3. The signs of the four residuals in order are +,+,−,−, with absolute value exactly 2/3. No learning of the unknown family of all row means to vanishing precision is required.

I conditioned on the full tape before choosing a uniform hidden family. Without a complete triple, flipping three untouched or one free position per triple is an involution preserving purchases and the prior side weights. After visits and deletion 32 common neighbors still conflict, giving one side at least 16 forced bits. Charging both width thresholds gives at least 16436963/16384000 even after averaging. The adaptive screen estimates squared correlations using fresh paired indices, not labels from a second view. The independent reporting coin gives coverage at least 0.900099 and maximum-width expectation at most 0.989298, including overflow.

## Attribution and limits

Kunsch and Wnuk 2408.01098v1 §§3.1–3.2 Thm 3.1 use general linear information for uniform approximation. Maiti, Xu and Jamieson PMLR 336 Thms 7–8 use linear bandit responses and identification. Neither prices honest finite-cohort widths. one-view-audits.md allowed a vanishing margin.

Existential, very large and structured incidences. No matching extremal ratio or practical allocation rule for general cohorts. The width lottery is allowed here, not a conditional-on-success guarantee. Reopen for a violating purchase set, a broken paired-transcript count, or a uniform nonadaptive simulation contradicting the fixed slack.
