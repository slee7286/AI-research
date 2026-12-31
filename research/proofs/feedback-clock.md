# AS08: actual move time pays for feedback on the square

[Decision and review](../experiments/square-anonymous-print-dependency-equivalence.md#review-adaptive-sgd) · 31 December 2026 · Written proof, level 2. Hermes gpt-6.3-astra assisted with the proposed argument, checks and writing. The AI integrator reconstructed the argument and edited the record. No human or formal verification or priority claim.

**Feedback separation at the divergent log profile.** Put L_k=log(e+k), B_k=(L_k/k)^(1/4), D=[0,1]^2. The deterministic feedback rule below is fixed first; write x₁=(1,0). For each fixed globally convex Euclidean 1-Lipschitz F on the plane and each fixed admissible, possibly history-dependent oracle protocol, with h(x)=F(x)−min_D F, it gives

    E Σ_{k≥1} a_k²/B_k² < ∞,
    P{there is K<∞ such that h(x_k) ≤ 2√2 B_k for every k≥K} = 1.

The event is per instance. The conclusion is for the actual projected iterates from (1,0), not an average, selected subsequence, common event across instances or little-o claim. This separates predictable feedback from deterministic sequences and private pre-play laws at this profile, conditional on the checked controls below. It does not determine the optimal feedback profile.

## Policy and proof

**1.** Model and exact rule. Write E_k for conditional expectation given the pre-response field containing x_k, the committed a_k and the past. At every query, even if a_k=0, g_k=E_k G_k is a global subgradient of F at x_k, and E_k||G_k||²≤2. G_k is known by the next field. Set ξ_k=G_k−g_k, so E_k||ξ_k||²≤2. The update is always x_{k+1}=Π_D(x_k−a_k G_k), Euclidean projection. There is no bound on the realized response. No independence or invariance of the active subgradient with respect to the step is required.

Set a_1=0. For N=2^j, j≥1, on [N,2N) write b=B_N, P=N/2, m=ceil(b^(−5/2)), J=floor(P/m), t_i=N+P+i m for 0≤i≤J. Use P zero steps and let T be the vector average of those P replies. Open iff ||T||>b/4. For i=0,…,J−1 set the step throughout [t_i,t_{i+1}) to a=32/(Nb) iff open and every completed prefix l=1,…,i passed

    ||x_N−x_{t_l}|| ≥ 2 l m/N − b/4.                                      (G)

Otherwise the step is zero. Failure is irreversible within the block; test also at the cap if reached. Idle on [t_J,2N). Empty lists impose no test. The scalar is finite, nonnegative and known before each reply. Only observations already made enter T and (G). This changes the AS07 signed test to net Euclidean displacement and spreads the moves over up to half a block. There is no multiplication by a direction estimate, clipping, second sample for an update, value query, supplied minimizer, restart or averaged output.

**2.** Two costs and the problem with the cap. Let C≤J be the number of executed chunks, r_j=Cm/N, D_j=max_{N≤t≤2N}||x_t−x_N||. Write b_j=B_{2^j} where multiple blocks occur. Then

    Σ_{[N,2N)} a_k = 32r_j/b,    U_j := Σ_{[N,2N)} a_k²/b² = 1024 r_j/L_N,
    Σ_{[N,2N)} a_k² ≤ 512/√(N L_N),       Σ_{[N,2N)} a_k²/B_k² ≤ √2 U_j.   (1)

Indeed b⁴=L_N/N and b²/√2≤B_k²≤b² there; log(e+x)/x decreases. The cap gives a summable ordinary square cost, but its relative cost bound 512/L_N is not summable in j. If C≥1, the prefix C−1 passed, including the vacuous case. Thus in all cases

    r_j ≤ D_j/2 + b/8 + m/N.                                                (2)

This includes the last failed or capped chunk, even if projection suppresses every move. Both b and m/N≤N^(−3/8)+1/N are summable on dyadic blocks. We need to pay for D_j when r_j is appreciable. Simply replacing signed motion by its norm in AS07's telescope is unjustified: a motion can be nearly tangential to a sphere about a minimizer. Here the relevant time for bounding oscillations will be the sum of committed steps, not the query index.

**3.** Coarse inequalities, before relative confidence. Fix any constrained minimizer z for the proof. For y∈D the pathwise projection and support inequalities give simultaneously

    ||x_{k+1}−y||² ≤ ||x_k−y||² − 2a_k(h(x_k)−h(y))
                     − 2a_k〈ξ_k,x_k−y〉 + a_k²||G_k||².                       (3)

A countable intersection suffices since each global supporting inequality holds for all y. With y=z, condition before the reply, sum and use (1) and monotone convergence:

    2 E Σ_k a_k h(x_k) ≤ ||x_1−z||² + 2 E Σ_k a_k² < ∞.                       (4)

For each calendar block put Z_j=Σ_{[N,2N)} a_k²||G_k||². For each of the four vertices v let M_t(v)=−2Σ_{N≤k<t} a_k〈ξ_k,x_k−v〉, N≤t≤2N. Put H_j=max_{v,t}|M_t(v)| and R_j=Z_j+2H_j. Each scalar martingale has conditional increment second moment ≤16a_k² (diameter √2). Orthogonality and the L² maximal inequality give E H_j²≤4·4·16 EΣ_block a_k². Also E Z_j≤2 EΣ_block a_k². Consequently E R_j=O(2^(−j/4)). This uses only the cap. Equivalently, the maximal tail inequality follows by stopping at the first absolute hit, retaining the increment into it.

For any subinterval of the block the noise sum for y is affine in y and is a convex combination of the four vertex sums on that same interval. Each vertex increment over the interval is bounded by 2H_j. Thus on summing (3) over any finite [s,t), the total error above the drift is ≤Σ R_j over intersected blocks, simultaneously in the endpoints and y. In particular it is now legal to choose a comparator retrospectively in this pathwise bound. We have not asserted conditional centering for a future-selected comparator.

**4.** Squared diameters in cumulative-step time. Let S_n=Σ_{k<n}a_k, τ_l=inf{n:S_n≥2^l}, inf ∅=∞. Since a_k≤32, a finite crossing has S_{τ_l}≤2^l+32. For l≥7 let d_l be the diameter of the states from τ_l through τ_{l+1} inclusive; take all remaining finite states if the right endpoint is infinite, and diameter zero if the left endpoint is infinite. Take d_6 for the initial states from 1 through τ_7 with the same right-end convention. We claim

    E Σ_{l≥6} d_l² < ∞.                                                      (5)

For l≥7 with β=τ_l finite, let α=τ_{l−1}, γ=τ_{l+1}, H=2^l. The preceding interval [α,β) has total step mass between H/2−32≥H/4 and H/2+32≤H. Write A_{l−1}=Σ_{α≤k<β} a_k h(x_k), with empty/uncompleted intervals interpreted using the finite indices in them. Pick a positive-weight index s in this completed interval with h(x_s)≤4 A_{l−1}/H by weighted averaging. For each finite t∈[β,γ], S_t−S_s≤2H+32≤3H. Moreover s≥2^(l−6), since S_s≥H/2 and every step is ≤32. Apply the simultaneous (3) from s to t with y=x_s and drop all nonpositive gap terms:

    ||x_t−x_s||² ≤ 2(S_t−S_s) h(x_s) + Σ_{j≥l−6} R_j
                 ≤ 24 A_{l−1} + Σ_{j≥l−6} R_j.

Taking the diameter gives d_l²≤96 A_{l−1}+4Σ_{j≥l−6} R_j. The preceding intervals are disjoint in update indices. Sum (4) and use Σ_j (j+6) E R_j<∞; d_6²≤2. This proves (5), including paths whose clock stalls. A large change of direction within a clock interval is covered by its diameter; no monotone objective trajectory or bounded total path length was used.

**5.** Counting revisits to a clock interval. Define p(s)=max(6,floor(log₂ s)) for s>0 and p(0)=6. Set s_j=p(S_N), e_j=p(S_{2N})=s_{j+1}. By the shared crossing states in step 4 and the triangle inequality,

    D_j ≤ Σ_{l=s_j}^{e_j} d_l.                                              (6)

In particular the update crossing a clock threshold is not lost. For r_j<1/j, Σ r_j/j over these blocks is already finite. Call the other blocks significant, without any assumption that significance is predictable. For each such j,

    32·2^(j/4)/(j+2)^(5/4) ≤ 32/(j b_j) ≤ S_{2N}
                           ≤ 16 Σ_{i=1}^j 2^(i/4) ≤ const·2^(j/4).          (7)

Here L_{2^j}≤j+2 and L_{2^i}≥1. Hence e_j=j/4+O(log(j+2)) uniformly on significant blocks. For a fixed large l the significant blocks ending at l therefore have j comparable to l, then |j−4l|=O(log(l+2)); there are at most O(log(l+2)) such integers. The finitely many small l also have a deterministic finite bound by (7). The other charges to l have s_j≤l<e_j; there is at most one such j by monotonicity and e_j=s_{j+1}. For that charge j≥c l for large l by the upper bound in (7). Thus pathwise, for an absolute deterministic K_0,

    Σ_{j significant: s_j≤l≤e_j} 1/j ≤ K_0 log(l+2)/(l+1).                   (8)

This bound, not a bounded number of calendar blocks in every clock interval, is what is needed. The right side is square summable. Combine (5)–(8), Tonelli and Cauchy–Schwarz to obtain EΣ_{j significant} D_j/j<∞. Equation (2) gives EΣ_j r_j/j<∞. As L_{2^j}≥j log 2, (1) proves EΣ U_j<∞ and the claimed finite expected normalized energy. No probe accuracy or success event has been invoked to justify this expenditure.

**6.** Entry at every late block. Now EΣ Z_j/b_j²≤2 EΣ U_j and EΣ H_j²/b_j²≤256 EΣ U_j are finite. Thus R_j=o(b_j) almost surely. For the probes at x_N, let ḡ=P^(−1)Σ_probe g_k. Martingale orthogonality gives

    P(||T−ḡ||>b/8 | F_N) ≤ 128/(P b²).

These bounds are summable since P b²=√(N L_N)/2. Every ḡ is a subgradient at x_N, by averaging supporting planes, even if its summands were chosen adaptively. Almost surely on a tail, a skip implies h(x_N)≤√2·3b/8<b. An opening does not certify a large gap.

On the same tail take R_j≤b/2, J≥1. Suppose no state in [N,2N] has h≤b. The gate opens. At any executed prefix l, put q=l m/N. Inequality (3) against z gives

    64 q − R_j ≤ ||x_N−z||² − ||x_{t_l}−z||² ≤ 2√2 ||x_N−x_{t_l}||.           (9)

Indeed all executed steps have gap >b at their pre-states. The lower bound on displacement in (9) implies (G), even at the first putative failure, since 64≥4√2 and (b/2)/(2√2)≤b/4. All J chunks must run. But 64 Jm/N−R_j tends to 32, whereas the squared-distance drop is at most 2. Contradiction. This uses the drift at the cap, not a false claim that the final gate threshold exceeds the square diameter. It covers arbitrary changing normals, ties, projection onto edges and corners, and returns toward x_N.

**7.** No late exits. For each dyadic N use the deterministic closed convex set K_N={x∈D:h(x)≤b}. Let V_i=dist(x_i,K_N)². With the old nearest point y_i=Π_{K_N} x_i in (3), h(y_i)≤h(x_i), and y_i is pre-response measurable. Minimizing again after the update gives E_i V_{i+1}≤V_i+2a_i². Let τ be first entry in [N,2N], ∞ on a miss, and σ first i∈[τ,4N] with V_i≥b², ∞ if absent. These are stopping times for analysis only. Multiply the increment inequality by 1{τ≤i<σ}, known before G_i, and sum up to 4N−1. On entry the realized sum starts at zero and ends at the full stopped value, nonnegative and ≥b² on an exit; on a miss it is zero. Therefore

    P(σ≤4N) ≤ 2 E Σ_{i=N}^{4N−1} a_i²/b² ≤ 2 E Σ_{i=N}^{4N−1} a_i²/B_i².

The update into an arbitrarily large exit is included. Each i occurs in at most two such windows. By step 5 and first Borel–Cantelli there are almost surely only finitely many exits. This estimate was not conditioned on eventual entry. By step 6, eventually every [2N,4N] has h(x_i)≤b+dist(x_i,K_N)≤2b by Lipschitz continuity. Since b/B_i≤(i/N)^(1/4)≤√2 there, the windows cover every sufficiently late index, including the next probes and moving interiors. This proves the claim.

**8.** Controls and nontransfer. The following are comparisons, not assumptions inserted into steps 1–7.

- AS07: research/proofs/motion-certificate.md:7–12,18–39,45–84,88–94 and research/experiments/square-reversible-attribution-certificate.md:248–258. The earlier rule used 8b³, ≤floor(N/L_N) moves and a horizontal signed prefix. Its charge (4) relies on ordering about a minimizer and controlling a last crossing; its stated bound is at 2N for horizontal losses. The probe timing, one tolerance and coarse-before-fine logic are inherited. Neither the signed telescope nor the terminal side argument was imported. The new rate proof needs the actual random clock, its relation to calendar time, and the exit argument. AS03 (research/proofs/marked-recurrence.md:5–19) conditions recurrence on divergent energy under its own marked law; that event is null here. AS04's changing one-block losses do not supply one hard path; AS05's failure to accumulate compulsory nested charges (research/proofs/nested-travel.md:29–40) does not bound actual spending.
- Deterministic: Σ 1/(k L_k) diverges by comparison to 1/(k log k). For each fixed deterministic sequence of finite nonnegative steps one fixed square instance chosen before draws forces infinite normalized limsup a.s., not just a positive limsup. See research/proofs/square-proof-cut.md:5–13,32–48, research/icml-backlog.md:53–59,223–233,291–303; the historical 1/2 witness alone would not suffice. The point-law argument below suffices independently. The finite-mass control uses a_k=1/(kB_k) with summable relative cost; its stopped sublevel test, research/proofs/stopped-sublevel.md:15–33,47–70, is reused in step 7 with expected actual costs. Its deterministic mass argument cannot pay at L=log(e+k).
- Private pre-play: research/proofs/randomized-schedules.md:7–16,34–53,55–92,94–138; second construction/check research/proofs/fixed-law-frontier.md:41–74,76–122. For each Borel law μ of a full finite-coordinate nonnegative schedule independent of fresh oracle innovations, arbitrary dependence within the schedule allowed, one objective and protocol fixed from μ before either draw force limsup h/B=∞ jointly a.s. Check: for S_n=Σ_{k<n}a_k, E=Σ(a_k/B_k)², Cauchy with weights k^(3/4) and the integral tail of n^(−5/4) give Σ (B_n S_n)²/(nL_n)≤16E. Integrate on E≤j; divergence permits deterministic n_j with μ{E≤j,B_{n_j}S_{n_j}>2^(−4j)}≤2^(−j) and T_j=2^(−4j)/B_{n_j} increasing by at least one. Thus S_{n_j}≤T_j eventually on almost every finite-energy schedule. In the first note's construction the horizontal inverse profile z(t)=Σ 2^(−j−1)exp(−t/(4T_j)) has speed q=−z′, 0≤−q′≤q/4; the even potential with derivative q(t) at z(t) has height ∫_t^∞ q². At 4T_j the j-th term alone gives ≥4^j B_{n_j}/(32e²). Center at u=1/2 and add v/2. The continuous multiplier avoids exact interior hits; on the small-step tail the inverse clock advances ≤3a_k, so at n_j it is eventually ≤4T_j. On infinite-energy schedules the same kernel's negative vertical mark m has probability ≥2^(−m)min(1,(a_k/B_k)²)/(4(1+m)²) eventually and leaves height ≥min(1,mB_{k+1}) after projection. Independent innovations for a fixed exogenous schedule, then countably many m and integration of the probability-one sections, give the joint conclusion. The squared Lipschitz bound is 17/64 and the all-query raw bound 589/768 including zeros. Point laws give the deterministic control. The alternative weighted-mean selection t(a)=(1+E)^(−1/2) in the second note also chooses times before draws, not from an observed schedule.
- Nontransfer: conditioning on this policy's whole step path can reveal prior innovations; more fundamentally its induced law can change with the very objective selected from that law. A feedback rule implemented without coins is not a deterministic sequence. The joint pre-play lower theorem does not cover it. Conversely this success does not defeat the lower bound for a fixed exogenous law or imply a faster polynomial exponent.

## Independent audit: where circularity could enter

The probe uses an average of oracle responses for a decision only. No averaged iterate or second response at a given index appears in the output. A failure can cost one whole extra chunk, even if a projection erases all its displacement. At a constrained optimum a persistent outward normal can open every block, so counting openings would be wrong. The penultimate test instead bounds realized expenditure by the oscillation plus a summable slack. In a block with zero motion it still allows a positive cost, but at most the tolerance and one chunk in calendar units.

I split the proof into three implications to check for self-financing assumptions:

- From the deterministic cap alone, the expected ordinary energy tail decays geometrically on the dyadic scale. Bounding signed noise for the four vertices first controls any hindsight choice of a single comparator for the entire interval. The state minimizing the preceding weighted gap need not be a stopping time. Replacing that pathwise inequality by conditional centering at the hindsight point would be false. A clock stopping just below a power of two creates one final diameter, not an infinite sequence of incomplete charges. If an update crosses the boundary it is included in the preceding interval ending at the new state; together the intervals cover even a last crossing at exactly 2N.
- At each clock level split calendar visits into strict traversals and blocks ending there. There can be arbitrarily many tiny blocks. Their r/j charge is summable without counting visits. For the others, taking binary logs of (7) sandwiches the level between j/4−(5/4)log₂(j+2)+O(1) and j/4+O(1). The squared coefficient sum is bounded by a constant times Σ(log(l+2)/(l+1))². Applying Cauchy–Schwarz first pathwise and then in expectation uses only the square-diameter sum, not summability of path length or the sought relative energy.
- Only now use relative energy. A skipped block is certified by a small averaged supporting vector, not its converse. If all gaps stay high, at every test the displacement lower bound is at least 64q/(2√2)−b/(4√2), above 2q−b/4. The end contradiction uses squared-distance drop, not diameter versus the gate threshold. For exits freeze the sublevel, not the trajectory. The last update into an exit receives weight one. Unconditional summation before restricting to the eventual-entry event prevents selection bias.

For the negative control see [the joint pre-play proof](randomized-schedules.md) §§2–6. Integrating the finite prefix bound on truncated energies avoids assuming a finite mean of the whole schedule energy. The interior minimum avoids a projected boundary hit and the continuous multiplier rules out exact interior landing. The marked coordinate and smooth horizontal term together cost 589/768 even conditional on a fixed exogenous schedule. That independence is not available after conditioning on feedback.

Ou–Paudice–Wang v1 (4.1)–(4.3), Assumption 6 and Appendix E supply comparison arguments, not this endpoint for feedback. Li–Orabona, AISTATS 2019 (2), Thms 1 and 3 pp. 4–6 concern smooth-gradient convergence or a moment of an averaged gap with stronger noise hypotheses. Ou–Wang v1 Thm 3.1 and Appendix A (A.1)–(A.4) use current-gradient normalization and an expectation obstruction. The distinctive candidate contribution is the clock charge for predictable net motion, not the projection, [AS07 probe](motion-certificate.md), [stopped exit](stopped-sublevel.md) or pre-play controls. A direct earlier trajectory theorem could reduce that contribution. No optimal profile, little-o, known minimizer, no-probe result or ICML credit. Reopen on an unpaid crossing, nonpredictability or a fixed admissible law violating the tail bound.
