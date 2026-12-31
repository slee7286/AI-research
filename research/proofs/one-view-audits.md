# Adaptive allocation with one view per private block

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-uai) · pass on the registered question.

The margin vanishes, the population is enormous and the adaptive lower order is open. Neither a practical allocation nor a universal rate.

## Statement and model

```text
Repeated reports on a private prevalence are not necessary. There is a sequence with just one
    report per block, even with all core halves distinct, on which the optimal precommitted
    price divided by the optimal adaptive price tends to infinity. The adaptive witness buys
    only core labels. Its second round depends on which part of the core needs accurate
    measurement, not which private block to visit.

Specifically, for integers a ≥ 1 let m = 2^(6a), g = m/2, L = m^8, r = L + m² + 6a − 1. At n =
    2^r − 1, d = r², P = 2^(r+d−1), the incidences below satisfy

    1 ≤ B_A ≤ O(m² log m),       m³/32 < B_N ≤ O(m³).

Thus B_N/B_A = Ω(m/log m) along this sequence. No matching adaptive lower order is needed or claimed.

The cohort is n disjoint private P-blocks and a disjoint 2P core; all labels missing and binary,
    all scores zero. Each group joins its private block to a public P-subset of the core. The
    target in block units is the sum of the two positive fractions; divide reported endpoints by
    two for the signed gap. The rule is chosen before the completion, its random tape
    independent of that completion. N precommits a randomized subset; A can use preceding
    replies. Both may report from all identities, bought bits and coins. Require nonempty
    intervals and joint coverage ≥ ρ = 9/10 for every fixed completion. For C = A,N, B_C is the
    least integer cap on distinct purchases on every path at which the infimum over valid rules
    of sup_y E_y W is ≤ 1, W the maximum interval length in block units, failures included. This
    is B_C(1/2,1/10) in research/paper/uai/agenda.md:9–28. The converse is uniform in the rule
    and does not require attainment of the infimum.
```

## Derivation

```text
1. Public incidence. Put w = 1/m, γ = (1−w)/9, K = 2^(m²), η = w/100. Fractions of the full
    core, not of a group, specify the following partition. Use a region S of mass γ, g disjoint
    regions U_j of mass w each, and the remainder of mass 1−γ−gw > 0. All masses are integral
    multiples of w since 2^6 ≡ 1 mod 9. On S put uniform coordinates (x,z) ∈ {−1,1}^g × [L]; on
    each U_j put uniform coordinates u ∈ F₂^(m²+1). Use equal copies of each point within a
    region. This is exact: a unit of mass w is 2^(r+d−6a) people and r+d−6a ≥ max{g+48a, m²+1}.
    For k ∈ F₂^(m²) let χ_k(u) = (−1)^((1,k)·u). These K characters are balanced and pairwise
    orthogonal. For each j fix any half D_j of the complement of S ∪ U_j, possible by the same
    divisibility.

    Index rows by (j,k,s), j ∈ [g], k as above, s ∈ {−1,1}^L, deleting just one arbitrary
    triple. There are g K 2^L − 1 = n rows; assign bijectively to the n private blocks. The
    public half H_jks is the union of

        D_j,   {in S : x_j s_z = 1},   {in U_j : χ_k(u) = 1}.

    This selects half of each of three disjoint regions, exactly P people. Changing j or s
    changes the S half, and at fixed j,s changing k changes the U_j half. There is no padding or
    replication of a private block. In particular the many s's below correspond to different
    private unknowns.

2. What needs estimating. For any fixed binary completion y, let f = 2y−1 on S, q = E_S y, c_jk
    = E_{U_j}[2y 1{χ_k=1}], and

        a_j = P^(−1) ∑_{i∈D_j} y_i + γ q,
        h_j(z) = E[f x_j | z, S],    e_j = E_z h_j(z)²,
        α_js = E_z h_j(z) s_z.

    All are finite averages, including uniform copy coordinates. With private fraction p_jks the
    target is exactly

        p_jks + a_j + γ α_js/2 + w c_jk.                         (1)

    Indeed 2·1{x_j s_z=1}=1+x_j s_z, and E_S x_j s_z = 0. At each z the x_j are orthonormal, so
    expanding the nonnegative mean square of f−∑_j h_j(z)x_j gives ∑_j h_j(z)² ≤ 1. Hence ∑ e_j
    ≤ 1 and α_js² ≤ e_j for every s by Cauchy–Schwarz. This requires neither random labels nor
    estimation of every s.

3. Hard-capped adaptive witness. For estimates of h means of variables of range length ≤ 2 use

        M(v,h) = ceil(2 v^(−2) ln(600h/w))

    independent trials per mean, possibly shared across means. The centered log mgf has value
    and derivative zero at zero and second derivative a tilted variance ≤ 1 (compare with the
    midpoint). Thus the chance of any error > v is ≤ 2h exp(−M v²/2) ≤ w/300. Draw with
    replacement and reuse purchased bits, retaining multiplicities. For fixed y independence is
    that of trial indices.

    On M(1/8,g) trials take a uniform z and two independent uniform S points conditional on this
    z, including independent copy indices. Their products f x_j · f′ x′_j have mean e_j for all
    j. Flag estimates > 1/4. On accuracy every flag has e_j > 1/8 and every unflagged |α_js| ≤
    √(3/8) ≤ 3/4. If there are more than eight flags return points everywhere with no follow-up;
    this is already a screen failure. In round one also estimate all a_j on one uniform core
    sample of size M(w/64,g), using (2·1_{D_j}+1_S)y, whose expectation is a_j. In round two for
    each flag estimate all c_jk on M(1/64,8K) fresh uniform draws from U_j, sharing draws over
    k. Conditional on the screen with no overflow, the same tail argument applies to at most 8K
    estimates. The union of the three error charges has probability ≤ η.

    Use center 1/2 + â_j + w ĉ_jk for flags and 1/2 + â_j + w/2 otherwise. On joint accuracy the
    errors are bounded, respectively, by

        1/2 + γ/2 + w/64 + w/64,
        1/2 + 3γ/8 + w/2 + w/64.

    Both are ≤ ℓ/2 for ℓ = 1 + γ + w/16 = 10/9 − 7w/144: γ/8 ≥ w/2 for m ≥ 64. Use a single
    independent coin of probability 1/ℓ for these length-ℓ intervals; otherwise return [0,0]
    everywhere. Clipping to [0,2] is optional (project centers there first). Even on estimation
    failures E_y W ≤ ℓ/ℓ = 1; joint coverage ≥ (1−η)/ℓ ≥ ρ since 1−η−ρℓ = 27w/800. The cap on
    every run is at most

        2M(1/8,g) + M(w/64,g) + 8M(1/64,8K) = O(m² log m).

    No hidden success flag is used. At zero purchases the all-zero and all-one completions have
    identical reports on the same tape and both cover with probability ≥ 4/5, forcing expected
    maximum ≥ 8/5. Thus the denominator is positive.

4. Precommitted simulation. Draw the first-round samples and the independent second-round
    samples for every U_j in advance. Use only the samples for those j actually flagged, with
    the same overflow convention. This is a core-only precommitted subset after collapsing
    repeats; its reporter can retain all draw identities. The joint law needed in step 3 is
    unchanged. Replacing 8 by g outside the last M costs O(m³). A single uniform core sample
    estimating all n halves also works by research/proofs/clustered-audits.md:29, but its O(log
    n) cap alone proves no comparison here. Even optimizing over arbitrary hybrid purchases
    cannot remove the order m³ cost, as follows.

5. A distribution over fixed completions. Independently choose uniform J ∈ [g], V ∈ F₂^(m²), T ∈
    {−1,1}^L and one independent fair bit per private block repeated throughout that block. On S
    set y=(1+x_J T_z)/2, on U_J set y=(1+χ_V(u))/2 and everywhere else on the core set y=0. The
    tape is independent. For rows in family J the core contribution is exactly

        C(k,s;V,T) = γ (1−dist(s,T)/L) + (w/2)(1+1{k=V}),        (2)

    with Hamming distance dist. This follows by counting agreements on S and using orthogonality
    on U_J. D_J contributes zero. The distribution is only a lower test; validity and risk are
    still required separately for each completion.

    Fix any N rule of cap b ≤ g m²/16 = m³/32. Condition on J for analysis, the entire tape and
    the purchased-label transcript (include the full selected subset). The tape already fixes
    this subset. Its S labels specify at most b positions of T, the rest still independent fair
    signs. Its U_J replies restrict V to a uniform compatible set of size N_* ≥ 1. These two
    residual variables are independent of each other and of the unvisited private bits, which
    remain independent fair. This product description holds before conditioning on coverage.
    Other core labels are constant. Let Q be conditional joint coverage and W the now fixed
    maximum width.

6. Pressure from independent private changes. At fixed compatible v,t call t good for v if at
    most m unvisited rows in family J fail to include both C(k,s;v,t) and 1+C(k,s;v,t) in their
    own intervals. For any other t conditional coverage is at most 2^(−m): each deficient row
    needs a particular independent private bit or is impossible. Call v significant if its good
    t's occupy at least η of the remaining sign cube. Consequently

        Q ≤ (number of significant v)/N_* + η + 2^(−m).           (3)

    This is why one may force private uncertainty almost simultaneously without subtracting a
    fixed amount from the nine-tenths guarantee. Requiring a miss at one named private block and
    losing a fixed coverage allowance would not suffice.

    Elementary cube fact: for two sets of mass ≥ η on h free signs there is a pair, one from
    each, differing in all but at most √(h/η) coordinates. Indeed take F to be distance to the
    first set and reflect the second set through sign reversal. Revealing one sign at a time
    gives a martingale of conditional means of F with differences bounded by 1/2, since paired
    continuations change distance by at most one. Orthogonality of the differences gives Var F ≤
    h/4. Since F=0 on mass ≥ η, EF ≤ √(h/(4η)). Somewhere in the reflected set F ≤ EF +
    √(h/(4η)), by the same variance bound. Undo the reflection. The sets can coincide.

7. Two necessary widths. Define

        l₀ = 1 + γ − w/8,       l₁ = l₀ + w/2 = 10/9 + 19w/72.

    For significant v,v′ (possibly the same), apply the cube fact to their good sets. There
    exist compatible t,t′ agreeing on at most b + √(L/η) positions, including fixed positions.
    Among the L one-sign neighbors s of t in rows (J,v,s), at most one triple was deleted, at
    most b rows were visited, and at most 2m unvisited rows are deficient under one of the two
    choices. As L > 1+b+2m, choose an unvisited neighbor nondeficient for both. Its one fixed
    interval contains 1+C(v,s;v,t) and C(v,s;v′,t′). By (2) their difference is at least

        1 + γ − γ(b+√(L/η)+2)/L + (w/2)·1{v≠v′}.

    Here √(L/η) ≤ 10m^5, so the loss is ≤ 13/m³ ≤ w/8. Thus W < l₀ allows no significant v; W <
    l₁ allows at most one. Strict inequalities leave equality charged to the corresponding
    width. These statements involve the same row and tape; the hypothesis comparison does not
    give any hidden information to the reporter.

8. Cost of preparing the small regions. Let H be the event that the selected subset contains
    more than m²/2 people of U_J. Because the U_j are disjoint and J independent of the design,
    Pr(H) ≤ 2b/(g m²) ≤ 1/8. For fixed J and tape on Hᶜ there are at most 2^(m²/2) distinct U_J
    reply patterns. A uniform V gives E[1/N_* | J,tape] equal to the number of nonempty patterns
    divided by K, hence ≤ 2^(−m²/2) there. The rest of the transcript does not encode V under
    this prior.

    Since 2^(−m) ≤ η, steps 6–7 give pointwise

        W ≥ l₁ (Q − 2η − 1_{Hᶜ}/N_*) − (w/2)·1_H.                (3a)

    Indeed below l₀ use Q ≤ 2η; from l₀ up to but not including l₁ use Q ≤ 2η + 1/N_* on light
    designs and Q ≤ 1 on heavy designs; above that use Q ≤ 1. Charging a heavy design only the
    difference l₁−l₀, rather than discarding its whole width, is essential because the excess
    over the target is of order w. Averaging and using E Q ≥ ρ and 2^(−m²/2) ≤ η gives

        sup_y E_y W ≥ E W ≥ l₁(ρ−3η) − w/16 ≥ 1 + (23/200)w > 1.

    The last inequality uses l₁ < 2. The positive margin holds for every rule at that cap and
    therefore for the infimum. Together with steps 3–4 this proves the claimed separation.
    Nothing here requires adaptive choice of the completion.
```

## Stress test

```text
The proof of the lower bound must charge the failure event as well as successful outputs. For
    example, in (3a) replacing the last penalty by the whole width on heavy designs would lose a
    constant, more than the available margin. With the stated penalty the coefficient is
    (19/72)(9/10) − 6/100 − 1/16 = 23/200.
```

## Credit and scope

Kunsch and Wnuk 2408.01098v1 §3.2 Thm 3.1 use adaptive linear information on a norm ball. Maiti, Xu and Jamieson, PMLR 336 (2026), Thms 7–8 screen and refine blocks for one PAC arm. Neither model charges distinct binary entries for simultaneous intervals.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
