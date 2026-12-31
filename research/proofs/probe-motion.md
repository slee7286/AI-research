# AS06 · Probe before moving, continue only after displacement · 31 December 2026

[Decision](../experiments/square-certified-print-fidelity.md#review-adaptive-sgd) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

Yes for D6: AS06. There is one deterministic, predictable, horizon-free rule, specified below before the instance, such that for every fixed globally convex 1-Lipschitz horizontal loss F(u,v)=f(u) and every allowed fresh horizontal sign kernel, on one probability-one event for that instance,

    Σ_{k≥1} a_k²/B_k² < ∞    and    h(u_{2N}) ≤ B_N for all sufficiently large N=2^j,

where h=f−min_[0,1] f, L_k=log(e+k), B_k=(L_k/k)^{1/4}. The run starts at (1,0) on [0,1]²; there is no reset. All N/2 first-half steps are zero; there are at most floor(N/L_N) nonzero steps in the second half. The key is to pay for a batch of moves only once without evidence of progress: every further batch requires a measured displacement in the same direction. On a fixed loss the sum of those displacements can be charged to decreases of distance to one fixed minimizer, with summable errors.

Written argument with a separate check, maturity 2, not formal or human verification. This is a restricted dyadic terminal result only, not a general rate or feedback separation. No ICML credit.

## Argument

1. One rule. Set a_1=0. At each dyadic N≥2 write

       P=N/2,  b=B_N,  m=ceil(b^(−5/2)),  J=floor(min(P,b^(−4))/m),
       a=8b³,  η=m b⁴,  R=a+η.

   At k=N,…,N+P−1 use zero steps and count the signs, T=Σ S_k. If J=0 or |T|≤Pb/4 stay at zero step for the remainder. Otherwise put σ=sign(T). Starting at N+P run up to J successive chunks of exactly m positive steps of size a. After a chunk from state u_s to u_t, t=s+m, continue only if

       σ(u_s−u_t) ≥ 2η.                                      (1)

   Call such a chunk successful. At the first failure, or upon exhausting J, set all remaining steps to zero. All indices still receive their one reply. Thus for C executed chunks there are P probes, Cm moves and P−Cm further zero steps. Cm≤Jm≤min(P,N/L_N). The step does not multiply the response by σ: the actual update is always u_{k+1}=Π_[0,1](u_k−a_k S_k), v_k=0. Direction enters only in the continuation test on past projected positions. The rule uses no values, known optimum, averaging of iterates, gradient clipping, current response for its own step, private randomization or future horizon.

2. Information and noise. In the pre-reply field including the committed step, write g_k=E_k S_k∈∂f(u_k). The fresh sign has plus probability (1+g_k)/2 and raw squared norm one, at every query including walls, ties and zero steps. No constancy of the selected active slope at a tie is needed. Fix any constrained minimizer z for analysis only. Support gives

       0 ≤ h(u_k) ≤ g_k(u_k−z),      h(u_k) ≤ |u_k−z|.

   In particular, off z the oriented mean pointing downhill has magnitude at least h, since the interval has diameter one. Let ξ_k=S_k−g_k. On a good block require |Σ ξ_k|≤Pb/8 over the probes, and |Σ_I ξ_k|≤mb/8 for EVERY contiguous subinterval I of each of the J deterministic second-half chunk slots. These are actual replies even if the rule idles. This event does not condition on which slots are executed.

   Given the past, log E_k exp(λξ_k) has value and derivative zero at zero and second derivative at most one: it is the variance of a tilted two-point law of range two. Thus it is at most λ²/2. Iterating and applying exponential Markov with both signs bounds a sum on n fixed indices in an interval by 2 exp(−x²/(2n)) for absolute deviation ≥x. The probability of a bad block, also conditional on the inherited history, is at most

       2 exp(−Pb²/128) + J m(m+1) exp(−mb²/128).

   This sums over dyadic N: Pb²=√(N L_N)/2, mb²≥b^(−1/2), and the interval count is at most polynomial in N. By the summable union bound almost surely only finitely many blocks are bad. On good blocks |T/P−Σ_probe g_k/P|≤b/8. A skip due to T therefore implies h(u_N)≤3b/8 by support at the common query. If h(u_N)>b, the observed sign is that of u_N−z and the gate opens. The test estimates the average of the actual conditional slopes at this one point, not a value or an unobserved slope elsewhere.

3. Scales and projection. Work on sufficiently late good blocks. Since η≤2b^(3/2) and a/η≤8b^(3/2), we have a<η, R<b/2 and, as L_N≥2 eventually, 2ηJ≥2(1−η)>1. Hence J≥1 and not all J chunks can succeed: the left sides of (1) telescope to at most one. Every activated late block ends with one failed chunk and no incomplete chunk.

   For either τ=±1 write y_i=τ(u_i−z). For any interval [s,t] within an executed chunk with y_i>0 throughout, projection gives

       y_t−y_s ≤ −a Σ_{k=s}^{t−1} τg_k + η ≤ η.              (2)

   Indeed the transformed projection interval contains zero. When the next y is positive the lower wall cannot have clipped the input upwards, and upper clipping only decreases it. Each τg_k≥h(u_k)≥0 here, and a·mb/8=η bounds the centered displacement simultaneously on all these intervals. If y_t>0 but some earlier y in the chunk was nonpositive, the first step after the last such state lands at most a above zero by nonexpansiveness. Applying (2) thereafter gives y_t≤R. In particular D_t=|u_t−z|≤D_s+R over any chunk, and if y_t>R all its states were positive in this orientation. This argument includes exact hits of z, sign changes without a query at z and boundary minimizers. No last crossing is treated as a stopping time.

4. Terminal accuracy, by backward implication. If the terminal gap exceeds b, a probe skip was impossible. The last executed chunk has end gap >b because all subsequent steps are zero. In any chunk with h(u_t)>b choose τ so y_t>0. Then y_t≥h(u_t)>b>R. All its states are on this same side and (2) on every suffix gives y_i≥y_t−η. Thus h(u_i)≥h(u_t)−η>b/2: use Lipschitz continuity for a nearer point and monotonicity away from z for a farther one (by convexity). In (2) on the full chunk this gives

       y_s−y_t ≥ a m b/2 − η = 3η.

   So its start is farther out on that side and has gap at least h(u_t)>b. Iterate backwards to the first chunk. The common side is precisely σ by the probes, hence every executed chunk passed (1). This contradicts the final failure in step 3. This proves the bound at the actual state u_{2N}, not an average or an earlier visit.

5. Actual energy. Let H be the number of successful chunks, u_* the state after those H chunks (u_N if none), D_*=|u_*−z|. If H>0 then σ(u_*−z)≥−R. Otherwise apply (2) with τ=−σ on the last successful chunk: its final y>R forces the entire chunk to be positive in that orientation, and y_t−y_s=σ(u_s−u_t)≤η contradicts (1). Consequently

       2ηH ≤ σ(u_N−u_*) ≤ D_N−D_*+2R    (H>0).

   The outer inequality holds trivially also for H=0. There is at most one further moving chunk, so D_{2N}≤D_*+R. For actual k∈[N,2N), B_k²≥b²/√2. Even movements projected to no change cost their full step energy. With C≤H+1,

       E_N = Σ_{k=N}^{2N−1} a_k²/B_k² ≤ 64√2 η C
           ≤ 32√2 (D_N−D_{2N}+3R+2η).

   This includes the unsuccessful chunk and applies also to skipped blocks. Sum on the entire good tail, not on a selected subsequence: D_{2N} is the next inherited distance to the SAME z. The distance terms telescope, and Σ_{N dyadic} (R+η)<∞ since b=(log(e+N)/N)^(1/4). Each exceptional or early block has finite cost. Intersecting with step 4 gives both conclusions on the same per-instance event. A full budget of moves at this size on every block would instead cost order one per block; applying only the deterministic cap would fail to prove summability.

## Independent reconstruction and limits

I checked the deterministic budget separately from the random energy. At N=2^40 the window allows 2ηJ about 1.9998 with R/b about 0.0474; asymptotically the former tends to two and the latter to zero. The crossing index need not be a stopping time: on the all-interval event fix the terminal orientation and work backwards. Terminal failure forces movement of more than the feasible diameter after all chunks; a failed chunk instead terminates spending. Charge projection even when displacement is zero. The successive blocks share the same minimizer and the next inherited distance, so summing over the full good tail, not just successful blocks, is essential. This eliminates compulsory repeated travel for this dyadic sign test; it neither changes the AS03 oracle nor proves an all-time advantage over pre-play schedules.

## Primary comparisons

Ou, Paudice and Wang, Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD, https://arxiv.org/abs/2611.24151v1 (18 Nov 2026), opw.pdf, 425955 bytes, SHA-256 5993026255fe6d8140f9cd9419d2d12b8ba31a395fc5cc46aa30d61aa002b104 matches registration :56. Checked twice via extracted document lines 1–17,43–61,201–229,914–952 and pdftotext -layout pp. 1, 3–4, 10–11, 35–36. A page-1 font warning did not obscure the version. Their (2.1), Definition 2.1 S_fin, Assumptions 1,2,6 cover predictable nonnegative steps and conditional subgradient/raw moments. Theorem 4.1's fixed instance against all S_fin at k^(−1/4)L_k^(−p), p>0, uses (E.3)–(E.6): another rectangle, start (0,2), two coordinates, step-dependent shocks and a continuous multiplier. It is not a horizontal sign obstruction. Theorem 4.2 and its §4.1 schedule use positive deterministic steps and log power 1/2+ε, ε>0; they do not supply this clock, energy and terminal guarantee. Conversely this restricted proof gives neither theorem. Compare research/proofs/predictable-transfer.md:30–34 and marked-recurrence.md:5–21; the latter's divergence event belongs to its own marked law. No theorem from a search snippet is used.
