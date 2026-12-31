# Report count does not characterize the value of adaptive auditing

[Decision and sources](../experiments/colt-square-counter-dependency-cut.md#review-uai) · 31 December 2026 · Level 2. File locations and PDF pins refer to registration `e32cba828a8fc6606347ffaaae3b343edf147df8`.

For every integer r ≥ 3 there is a public incidence on the prescribed population with exactly n rows per block, hence n² reports, for which, as r → ∞,

    B_A = Θ(log r),    B_N = Θ(r),    B_N / B_A = Θ(r / log r) → ∞.

All core halves can even be distinct across the entire system. The point is that only r of the n blocks need many substantially different halves. All the other blocks can use slightly different versions of one half. An adaptive audit can screen the r blocks without learning which of their n rows is exceptional. A precommitted audit that misses the relevant private block can be forced to distinguish the row itself.

Here n = 2^r−1, d = r², P = 2^(r+d−1); there are n disjoint private P-blocks and a disjoint core of size 2P. All labels are missing binary outcomes and all scores are zero. A row joins its private block to a public core half. Write p_i for the private positive fraction and c_H for the fraction on H. The target in block units is p_i + c_H; divide both endpoints by two for the signed gap. B_C is the minimum integer cap b on distinct purchases on every path for which the infimum over valid rules of sup_y E_y W is at most one, W the maximum interval length in block units, failures included. Validity requires nonempty intervals and joint coverage ≥9/10 for every fixed completion y. Choose the rule before the completion, with coins independent of it. N chooses its randomized subset before replies; A can use previous replies. Either reporter can use the full labeled transcript, identities and private coins. These are the optimized budgets, not costs for specified reports.

## Argument

1. Incidence. Relabel the existing private blocks 1,…,n; the core is F₂^r × F₂^d with points (x,z). Let w be the first r bits of z. Index each block's rows by the n nonzero t ∈ F₂^r. For 1 ≤ i ≤ r use

       H_it = {(x,z) : x_i + t·w = 0 in F₂}.

   Call these blocks active. Each form is nonzero, and distinct such forms are linearly independent in pairs over F₂. Thus the halves have size P and different active halves intersect in P/2 points, including within the same block. For every i > r use the reference half D = {x₁ = x₂}, delete the origin and insert a different point u_it outside D for every (i,t). For example use x = e₁ and encode the pair's rank starting at zero in z: (n−r)n < 2^(2r) ≤ 2^d. Every altered half still has size P and lacks the origin, unlike every active half. There are no repeated halves, added people or absent reports. For any y, every altered fraction differs from c_D by at most 1/P. Any two altered halves differ by just two points in symmetric difference. Thus even choosing a different row in each block cannot give a constant-separated transversal of core halves: n−r of those choices lie in this one cluster. At fixed positive normalized separation, eventually at most r+1 blocks can contribute mutually separated representatives.

2. Sampling and reporting conventions. For h estimates of expectations of variables in an interval of length at most two, use

       s(u,h) = ⌈2 u^(−2) ln(400h)⌉

   independent trials per estimate. For one variable, the centered log moment generating function starts with zero value and slope, and its second derivative is a tilted variance ≤1 by comparison to the interval midpoint. The two exponential tails for the mean sum to at most 2 exp(−s u²/2); adding over h gives failure at most 1/200. Estimates may share trials. All index draws below are uniform with replacement on the stated sets. With y fixed, independent trial indices yield independent trial values; a repeated index just reuses its purchased bit. A pair is one trial, not two independent responses conditional on an observed label.

   For either upper bound, use one independent coin for all reports: with probability 15/16 report intervals of radius 17/32 about the specified centers, intersected with [0,2]; otherwise report [0,0] everywhere. Centers lie in [0,2]. A stated fallback can return points on either branch. Even on estimation failures, E_y W ≤ (15/16)(17/16) = 255/256 for every y. This uses expected width, not a pathwise limit of one.

3. Universal precommitment and its limit. For any admissible K rows, one precommitted sample of s(1/32,K) core indices estimates all c_H by the sample means of 2y(U)1{U∈H}, clipped to [0,1]. These variables have expectation c_H and range [0,2]. Use centers 1/2 + ĉ_H. On simultaneous accuracy the error is at most 1/2 + 1/32, and coverage is at least (15/16)(199/200) = 597/640. This proves B_N = O(r) even for K ≤ n³. It does not prove a constant ratio: the Ω(r) adaptive marker from the common Walsh family needs many distinguishable block representatives. In this cluster a hidden altered half would give other altered halves core fraction 1−1/P rather than 1/2, so the old width-3/2 decoder cannot be inferred on an all-block slice.

4. Adaptive screening. Put f = 2y−1 on the core, q = E y there, χ_it = (−1)^(x_i+t·w), and α_it = E[fχ_it]. All expectations in the identities are uniform finite averages. Then c_Hit = q + α_it/2 since 2·1_Hit = 1+χ_it and Eχ_it = 0. Define

       g_i(z) = E_x[f(x,z)(−1)^x_i],        E_i = E_z g_i(z)².

   For every z the r coordinate signs are orthonormal. Expanding the nonnegative squared residual after subtracting their projection from f(·,z) gives ∑_i g_i(z)² ≤ 1. Thus ∑_i E_i ≤ 1. Also α_it = E_z[g_i(z)(−1)^(t·w)], so α_it² ≤ E_i simultaneously for every t by Cauchy–Schwarz. No distributional assumption on y or union bound over t is needed.

   Fix η = 1/128 and h₀ = η^(−2) = 16384. Draw s(η²,r) independent triples (z,x,x′), independent uniform coordinates within each triple, and buy (x,z),(x′,z). For each i average

       f(x,z) f(x′,z) (−1)^(x_i+x′_i).

   Conditional independence of the two x draws at fixed z gives expectation E_i after averaging z. Flag i if its estimate exceeds 2η². On simultaneous error ≤η² every flag has energy >η² and every unflagged |α_it| ≤ √3 η ≤ 2η. If more than h₀ flags appear, stop with points and no second-round purchases. Such overflow is already inside screening failure.

5. Cover the cluster as well as the active blocks. In round one also estimate q and c_D separately, each from s(η,1) fresh draws on its own domain. After the screen, estimate p_i in each flagged block from s(η,h₀) fresh block draws. Conditional on the screen, the joint error probability for these private estimates is at most 1/200 when not stopped, since there are at most h₀ flags. The three other charges are the screen, q and c_D, each at most 1/200. On their joint good event use the following centers and error bounds (the centers are computed without observing that event):

       active, unflagged:  1/2 + q̂      error ≤ 1/2 + 2η;
       active, flagged:    p̂_i + 1/2   error ≤ 1/2 + η;
       all clustered:      1/2 + ĉ_D    error ≤ 1/2 + η + 1/P.

   The first uses the correlation bound, the second only c_H ∈ [0,1], the third the deterministic one-swap inequality. P ≥ 2048, so each bound is below 17/32. No private clustered prevalence has been assumed known. Joint coverage on each fixed completion is ≥(15/16)(1−4/200) = 147/160. On every path the distinct cap is bounded by

       2s(η²,r) + 2s(η,1) + h₀ s(η,h₀) = O(log r).

   The cap applies even if estimates are wrong; the number bought is also at most the population size. This establishes the adaptive upper bound for every assignment of labels to the entire population.

6. Converse for every randomized precommitment. Choose a uniform active pair L=(J,T) among rn possibilities, independently of the audit tape. For each L couple two legal completions. In both, core labels are 1_HJT. In the base completion all private labels are zero. In the changed completion only V_J is changed, to all ones. Run the same auditor with the same tape, including report randomness. Each completion separately has coverage ≥9/10, so both cover with probability ≥4/5 under the coupling, without any independence of successes. A precommitted subset meets V_J with probability at most b/r, since each tape touches at most b active blocks and J is independent of the subset. If it misses V_J, every observed bit and both reports agree.

   Decode from the base report alone: output the unique active row whose interval contains 2, or abstain if not unique. On both coverages and a miss, the changed truth forces inclusion of 2 on L. The base truth forces inclusion of 1/2 on every other active row, even others of block J. Thus if the base maximum width W₀ is strictly below 3/2 the decoder is correct. On fixing all coins, at most 2^b reply strings are possible for the precommitted subset. Whatever it does with identities or clustered labels, each string decodes at most one pair. Hence the average base decoding probability is at most 2^b/(rn). It follows for every valid rule that

       sup_y E_y W ≥ E W₀ ≥ (3/2)(4/5 − b/r − 2^b/(rn)).

   The bound is uniform in the rule, so take its infimum directly. Risk at most one requires b/r + 2^b/(rn) ≥ 2/15. For r ≥ 10 and b ≤ r/10, n ≥ 2^(r−1) makes the left side at most 1/10 + 2^(1−9r/10)/r ≤ 1/10 + 1/(10·2^8) < 2/15. This rules out every cheaper hybrid of core purchases and advance private coverage, not just a particular estimator. The same argument cannot charge b/r for an adaptive hit: the core replies can guide the next purchase.

7. Adaptive lower check for the exact order. Fix one nonzero t₀ and choose J uniformly among the r active blocks. Use the changed completion from step 6 at (J,t₀). On this active slice the truth is 2 at J and 1/2 at all other blocks. On coverage and W < 3/2 the unique slice interval containing 2 identifies J. Fixing the tape leaves a binary tree of depth ≤ b in new replies; queries, cached repeats, stopping and outputs do not branch independently. Its ≤ 2^b leaves imply sup_y E_y W ≥ (3/2)(9/10−2^b/r), so 2^b/r ≥ 7/30 is necessary at the infimal risk target. This is Ω(log r), not Ω(r). Zero purchases would also fail at any size: opposite constant completions force width at least two on the same tape with probability ≥4/5. Steps 3–7 give the claimed orders. The sequence needs no claim at r = 1,2.

## Attribution and limits

Polynomial-audits and screened-blocks supply the earlier tests. Kunsch and Wnuk (2408.01098v1, Theorem 3.1) use linear information; Maiti et al. (COLT 2026, Theorems 7–8 and Apps. I–J) use linear Gaussian observations. Neither is this simultaneous fixed-completion budget. The new contrast is incidence at fixed polynomial report count.

Independent reconstruction. Recomputed hard purchases separately from width: the shared coin gives 255/256 even counting failures and at least 147/160 joint coverage. On the base completion, missing private block J couples the two transcripts; averaging yields b/r + 2^b/(rn) ≥ 2/15. The adaptive slice still requires 2^b/r ≥ 7/30. This does not require an optimizer of the width infimum.

The inactive rows cluster near a common half. The result refutes a count-only criterion, not a general incidence classification. Expected width is not a per-run width guarantee.

Hermes (gpt-6.3-astra) assisted in deriving, challenging and drafting the argument. An AI integrator reconstructed the proof, checked primary passages and revised scope and attribution. These are informal checks, not external, human, formal or priority verification.
