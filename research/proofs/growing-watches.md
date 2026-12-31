# Destructive refresh for growing watches

31 December 2026 · [Review, sources and AI contributions](../experiments/paid-endpoint-first-print-audit.md#review-anytime-memory) · Base 752bbcffe1036037a50d4704adbd80b0e0f8e49b. Written level 2 for the stated result only, not formal or human verification.

In the [doubling-watch model](doubling-watches.md) keep the public clock, fresh fair coins, IID Bernoulli observations for each fixed p in [0,1], state and clock determined reports, no readback, horizon or notification. Write L_s = ln(10(e+ln s)), w_s = min(1,√(L_s/s)). For every deterministic t separately require simultaneous coverage with probability ≥0.9 through U(t) = t⌈L_t^(1/10)⌉ inclusive, pathwise width ≤36w_s even on failures. There is **one** machine with P_n = O(√n) for the peak number of joint configurations through n including transient and failure paths. In particular the proposed positive liminf of P_n L_n²/n is false. This is not a guarantee on a data-selected start or all watches simultaneously.

1. A calendar with a bounded age and no stored random real.

Write r = 17/16, h = ln r, c = ln 5, D(s) = ln L_s + c, B_j = ⌈r^j⌉. Use the integer epochs [B_j,B_{j+1}) from a sufficiently large fixed j₀ on. Use exact prefix counts until a path's first selected epoch. At each epoch j select an unconditional probability mass q_j of paths to rebuild. Selection is independent of the observations. We require

    h/D(B_j) ≤ q_j ≤ h/D(B_j) + 2·2^(-j).                         (1)

Select **oldest first** by last rebuild index, with never-rebuilt paths oldest. The only scheduling information needed on a path is this index (or warm), plus a bounded comparison flag. Here is an exact fair-coin implementation. The cohort masses before j are deterministic from the preceding calendar, starting with warm mass one. Round the target h/D(B_j) up to a multiple of 2^(-j). Take entire cohorts in order, then, if needed, a fraction of the next cohort: divide the remaining target by that cohort's mass and round this fraction up to a multiple of 2^(-j). Use the resulting actual mass in the recursion, not the ideal target. Each rounding adds at most 2^(-j) in total probability. These are fixed time- and cohort-indexed maps, not a simulated population or a record of the observations. A public dyadic upper approximation within 2^(-j) works equally for the first rounding. For j large the target is below one. Perform the possible split by comparing j fresh fair bits, most significant first, to the prescribed threshold in the last j ticks before B_j. Only less/equal/greater and the selected flag are needed; thresholds zero and one are deterministic. Public time gives the bit position. Reserve this padding also before the first selection. No phase real, past coin string or state-law array is retained. This uses the same public time-dependent transition convention as doubling-watches.md:28,116.

For any consecutive epochs l,…,b after activation,

    Pr(no selection in l,…,b) = (1 − Σ_{i=l}^b q_i)_+.             (2)

Indeed all paths not selected since l precede every path already selected since l. Each step removes min(remaining unselected mass, actual q_i) from this first set. This is not an independence approximation. In particular the warm population disappears after finitely many epochs since Σ q_i diverges (D(B_i) = O(1+ln ln i) for large i). Every finite coin history has positive probability; disappearance also bounds the last possible warm path. For a last rebuild j still current at epoch b ≥ j, necessarily Σ_{i=j+1}^b q_i < 1. By monotonicity of D, for u in epoch b,

    (b−j)h < D(u),        x_j := B_j L_u/u ≥ 1/6                   (3)

for all sufficiently large u. Indeed u < r^(b+1) for integer u < ⌈r^(b+1)⌉, and B_j ≥ r^j, so x_j > 1/(5r) = 16/85. The empty-sum case is included. This bounds the age on paths, not just on average. It permits multiplicative age of order L, not a fixed number of doublings.

2. Output and destructive switch.

On a warm path at s report the empirical prefix mean ±18 w_s clipped to [0,1]. At the first tick B of a selected epoch erase the previous payload, holding at most the incoming bit and selection information during erasure. Throughout that entire epoch, including the last tick and any padding, output [0,0]. Install a new estimate Z on a power-of-two grid G, constructed below only from observations of that epoch. Until the next selection ignore inputs and report Z ± a_s/G clipped to [0,1]. Here a_s is ⌊18 G w_s⌋ rounded down to its leading eight binary digits (set lower digits to zero; leave short words alone). Denominator and radius are public functions of the source index and time. All widths obey the cap even on an arbitrary misdecode. For G w_s ≥ 6,

    a_s/G ≥ (127/128)(18−1/6)w_s > 17 w_s.                        (4)

The function w_s is nonincreasing since the derivative of L_s/s has the sign of 1/(e+ln s)−L_s. In a watch ending at sufficiently large u, with no selected epoch intersecting the watch and with last label j, we will have G ≥ 16√B_j and hence G w_s ≥ 16√x_j > 6 for every watched s. Thus a single event |Z−p| ≤ 17 w_u suffices. A pending selection for the next epoch does not change the current report.

3. A coarse subroutine with a second moment, including recovery after an error.

For a rebuild starting at B = B_j let A = 16384, and M = 2^J the largest power of two with 32 A M² ≤ B/128. Take j₀ large enough that M ≥ 4. We need a fresh estimate R on denominator M/2 satisfying

    E_p (R−p)² ≤ C/B,               C = 2^34.                       (5)

This uses Wu, Wang and Deng's modular recovery and last-incorrect-layer argument, with the raw preset, truncation and group vote of doubling-watches.md:64–97. We give the details because the latter note's constant success bound alone would not imply (5).

Put θ = 1/4 + p/2 for analysis, k = 0 initially. In layer i = 1,…,J, freeze k < 2^(i−1), f = M/2^i. The candidates for fθ mod 1 are k/2^i and k/2^i + 1/2. Each vote uses Af² fresh bits in a disjoint block. Count modulo V = 2Af, starting at (f mod 4)V/4. The final counter divided by V is f(1/4 + X̄/2) mod 1. Its circle error exceeds 1/64 with probability at most 2 exp(−A/512) < .01, by the Bernoulli bound at 1/(32f). Here and below the bound Pr(|X̄−p|>z) ≤ 2 exp(−2mz²) on m bits follows by integrating the centered log mgf's second derivative (a tilted bit variance ≤ 1/4), multiplying the mgfs and using ±4z. It includes both endpoint biases.

Truncate the measurement and both candidates down to eight binary places and vote for the nearer in circle distance, ties to zero. For previous circle error d at frequency 2f, true distances are d/2 and 1/2−d/2 in some order (double a point after rotating the first candidate to zero). If d > 7/16 both are ≤ 9/32. Otherwise the gap ≥ 1/16 exceeds 2(1/64+2/256); a good measurement chooses correctly. Use 8·2^i groups of i+1 votes, AND within each group, OR across groups. Append this bit F via k ← k + 2^(i−1)F after clearing the residue. No early exits. Conditional on the layer entry the votes are iid; the vote does not depend on the flags. Call a layer bad only when d ≤ 7/16 and it chooses the farther candidate. Its conditional probability is at most

    e_i = 8·2^i (.01)^(i+1) + exp(−7i).

For correct zero use a union over all-one groups; for correct one use (1−.99^(i+1))^(8·2^i) ≤ exp(−8·.99·1.98^i) ≤ exp(−7i), since (3/2)^i ≥ i. No past success is assumed. The total number of bits is 8AM² Σ_{i=1}^J (i+1)2^(−i) < 24AM².

On no bad layer the final circle error is ≤ (9/16)/M: the first good layer gives 9/32 and consecutive good layers halve. If the last bad layer is i, the same restart one layer later gives ≤ (9/16)2^i/M, valid also for i=J by the half-circle bound. The last-bad event is contained in the layer-bad event, not conditioned on later successes. Since

    Σ_{i≥1} 4^i e_i ≤ (8/100)(8/92)+1/31 = 699/17825 < 1

(using e > 2), the mean squared circle error is < 1/M². Clip k/M to [1/4,3/4], double it and subtract 1/2 to obtain R. For θ in this protected range, ordinary distance before clipping is at most four times circle distance (a wrapping arc costs ≥ 1/4). Thus E(R−p)² ≤ 64/M² < 2^34/B by maximality of M. This proves (5) on fresh data uniformly in p. The estimate is deliberately only a coarse anchor.

4. Fine estimate first, then the anchor. Charge aliases, not a constant failure per age.

Take G the least power of two ≥ 16√B, K = 2^56 fixed, d = ⌊B/(19G)⌋, m = Gd. Eventually B/20 ≤ m ≤ B/19 since G < 32√B. Use the first m bits of the outage for the fine measurement. For their sum T, only maintain a remainder mod d and a quotient mod K, increasing the quotient on a wrap of the remainder. Keep z = ⌊T/d⌋ mod K and erase the remainder. Now run step 3 on fresh bits, retaining just z beside the subroutine. All samples and the next selection comparison fit: 1/19 + 1/128 = 147/2432 < 1/16, B_{j+1}−B_j = B/16+O(1), and j+1 = o(B). All choices are made by the public calendar, not a terminal horizon.

For analysis Y = ⌊T/d⌋/G, within 1/G of T/m. The machine never stores the full count. Among the unbounded lattice (z+Kℤ)/G choose Y′ nearest R, ties to the smaller. Output Z equal to Y′ clipped to [0,1]. This is a finite operation: GR is integral, and one adds to GR the representative of z−GR mod K in [−K/2,K/2) before clipping. Y is a lattice member, including when T=m. Nearest choice and projection imply

    |Z−p| ≤ |Y−p| + 2|R−p|,       Y′ ≠ Y ⇒ |Y−R| ≥ K/(2G).          (6)

For a held label and late endpoint u as in (3), write x = B L_u/u, w = w_u. On |T/m−p| ≤ 16w, we have |Y−p| ≤ (16+1/6)w by G w ≥ 6. A miss of the 17w target then requires BOTH a wrong lift and |R−p| > w/3. Now E(Y−p)² ≤ 2/(4m) + 2/G² ≤ 11/B, so E(Y−R)² ≤ 4C/B. Apply the two separate second-moment bounds to that intersection, not an independence assertion:

    Pr(|Z−p|>17w) ≤ 2 exp(−(512/20)x) + min(2^14 C/K², 9C/x)
                   ≤ 2 exp(−(512/20)x) + 384 C/(K√x).             (7)

Indeed 4G²·4C/B ≤ 2^14 C and the minimum is at most the geometric mean. The first term is the full-quality empirical tail. A fixed, even extremely small, wrap probability by itself would not be summable over growing ages. This lift from a new anchor, not an earlier accurate answer, is what permits the old payload to be destroyed. Compare the preceding-label lift in research/proofs/sparse-peaks.md:16–25.

5. Joint risk at an arbitrary deterministic start, including both endpoint ticks.

Let u = U(t) and let a,b be the epochs containing t,u (extend the geometric partition backwards for large t before activation). A watch meets precisely a,…,b, even if u is the first tick of b. There are at most ln(u/t)/h + 2 such epochs since r^a ≤ t < r^(a+1) and likewise at u. Call a selection in any of these epochs an exposure, including a rebuild already active at t. Charge its full probability. Otherwise the watch is all warm or holds one and the same label from j<a. The schedule depends only on fresh calendar coins, so even conditioning on the whole schedule leaves the data blocks iid. There is no conditioning on successful estimation.

Warm misses are bounded using the raw centered prefix sums S_s, whether counted or not. A miss requires max_{s≤u}|S_s| ≥ 18√(t L_t) (when w_s=1 there is no miss). At the first crossing, the conditional expected square at u dominates the crossing square by independent centered increments. Summing the disjoint crossings bounds this probability by

    (u/4)/(324 t L_t) = ⌈L_t^(1/10)⌉/(1296 L_t).

It is < 1/10 for all t, and o(1/D(t)).

Uniformly over epochs from a to b and every possible held j in the watch, q_i ≤ h/D(t) + o(D(t)^(−2)) when active, and zero otherwise. Indeed B_i lies between u/(6L_u) and u for all these indices eventually, by (3) for old labels and the watch ratio for a,…,b. Across this range ln B_i differs from ln u by O(ln L_u), so D(B_i)−D(t)=o(1), and dyadic rounding in (1) is o(D(t)^(−2)). These estimates are uniform in the activation index. Also ln(u/t) = (ln L_t)/10 + o(1), including the ceiling. Hence

    D(t) Pr(exposure) ≤ (ln L_t)/10 + 2h + o(1).                 (8)

For an unexposed, nonwarm watch, the probability that its source is j is at most q_j. List possible such indices from oldest to newest, starting with number k=0. If j* is the oldest, r^j* > u/(5r L_u) by (3)'s proof, hence x_j ≥ r^k/6, even with skipped indices. Empty lists cost zero. Use (7) only once per source, for u, not once per tick. The coefficient of 1/D(t) for all held misses is bounded by

    h Σ_{k≥0} [2 exp(−4r^k) + (384 C √6/K) r^(−k/2)] + o(1)
    ≤ 2h exp(−4)/(1−r^(−4)) + 384 h C √6/[K(1−r^(−1/2))] + o(1)
    < 1/80 + 1/100 + o(1).                                     (9)

Here (512/20)/6 > 4 and r^k ≥ 1+kh. Use h<1/16, exp(−4)<1/50, 1−r^(−4)>1/5, (1−r^(−1/2))^(−1)<34 and √6<3. In particular the uniform o(D^(−2)) error in the weights multiplies a convergent sum.

Combining warm, (8) and (9), for every p,

    D(t) Pr_p(any watch miss) ≤ (ln L_t)/10 + 59/400 + o(1)
                              < (ln L_t + ln 5)/10 = D(t)/10

for all sufficiently large t, because 2h < 1/8 and ln 5 > 8/5. All remainder bounds are deterministic and uniform in p and in sufficiently late activation. First choose a finite t₀ beyond the risk estimates, then j₀ sufficiently large for the sample, grid and padding requirements and B_{j₀} > U(t₀). Since U is increasing, every earlier start is entirely warm; later starts crossing initialization were already included. Neither t₀ nor j₀ is supplied by the observer. This is an existence construction with a very large finite startup.

6. Historical joint memory.

At a tick in epoch b sum over the charged last-rebuild indices, not their probabilities. A held source j uses G_j+1 possible numerators and bounded mode/selection flags. Public time and this charged index specify the maps. The disjoint union has size O(Σ_{j=j₀}^b √B_j) = O(√B_b) by geometric growth. The index is not free, but does not multiply every index by the newest grid size. There is only one currently rebuilding cohort. Its old payload is cleared before any increasing new one is opened. The first counter has Kd possibilities, O(√B) with a large fixed factor; the quotient z then has only K possibilities. During layer i the joint inner alphabet, before the retained z and bounded factors, is

    2^(i−1) · 4 · 2Af = 4AM.

All block, round, layer and comparison positions across ticks are public given the mode and source. There is no simultaneously stored second estimate of growing size. Padding after conversion holds just the installed label. The calendar comparison uses one fresh bit at a time and a constant number of flags; its timing fits in padding. Activation changes only at B_j.

For clarity about within-tick charges: compare the remainder to the public d−1 by a predicate, or stop at the first unequal high bit (matched prefixes give a geometric count including position). Increment or clear in place. With ℓ propagated carry/borrow or cleared positions, the affected ℓ bits are fixed, hence summing positions costs at most a constant times the word alphabet even for a padded non-power-of-two range. The inner preset uses the high two bits; comparisons use bounded eight-bit fields. Save a vote, clear before appending, and obtain the clipped coarse numerator by its top-two-bit class and remaining low bits as in doubling-watches.md:120. Rescaling the dyadic word to G reinterprets it with zero padding. The lift uses only a fixed number of low bits, a bounded signed offset and in-place carry, clipping by padded high bits. Even |offset| unit shifts cost only a fixed factor since K is fixed. The radius in (4) has at most eight public nonzero places. For each endpoint shift the numerator by these powers of two, emit clipped at 0,G using signed padding, and restore. For a shift from a given bit position the same geometric count holds with the lower, unaffected bits free. There are boundedly many such operations. No independent full numerator or readable output is needed. Input bit, finite mode and all transient flags are charged. Failure paths and ties take the same alphabets. The finite warm period and its last erasure can even use separate exact registers: charge their finite maximum C₀ forever. Thus P_n ≤ C₀ + O(√n) and P_n L_n²/n → 0. Conversely positive marginal coverage forces 36w_n P_n ≥ 1 by covering [0,1] at the tick; this does not close the remaining factor √L_n in state count.

7. Competing mechanisms, adversarial starts and failure of early survival.

A fixed 32-epoch phase from doubling-watches.md:99–134 eventually exposes every phase to a sufficiently late growing watch. Simply budgeting exactly 0.1 for positive-mean outages would also leave no room for label error: if the remaining mass is positive and the terminal cap is <1, a finite unexposed coin/input history of positive probability has a report omitting some interior p, and that history has positive probability under that p. The constant added to the log cycle and the age-dependent price in (9) are consequential. The display-preserving approach in watch-count.md:27–49 pays for jointly keeping a quotient and a decoder. Its long-watch converse at lines 70–95 requires one guarantee across the early prefix, which is missing here.

In detail, take p=1/4, q=p+64√(L_n/n), s₀=⌊n/(64³ L_n)⌋ and m=⌊n/2⌋, with n sufficiently large. At s₀ the two raw-prefix laws, hence the state laws, have total variation ≤ ½√(exp(1/12)−1) < 1/4: multiply the bit likelihood-ratio second moments 1+(q−p)²/[p(1−p)] and apply Cauchy–Schwarz. Yet **every path** has an outage between s₀ and m. The epochs whose first ticks lie in this interval have total q_i at least [ln(m/s₀)−2h+o(1)]/D(n) > 1 by (1), since m/s₀ ∼ (64³/2)L_n. Apply (2). Both biases are positive, so there is no surviving common mass there. Even the unrestricted state laws at m now have variation ≥ .8: 36w_m < q−p eventually, and testing whether I_m contains p makes at most .1 error under each bias by the separate guarantee starting at m. The distinction was acquired while not obliged to maintain the previous display on that path.

For an explicit adversarial sequence put t₀′=s₀ and t′_{i+1}=U(t′_i). At each of these deterministic starts the preceding risk calculation applies separately. For each fixed i through 11, t′_i ∼ s₀ L_n^(i/10), by slow variation on this range and negligible relative ceiling error. The first ten watches together end before m; the eleventh reaches past m eventually. The union of just the first ten meets epochs with total selection mass tending to one by (1)–(2) (log span ln L_n+o(1), endpoint allowance O(h)). Thus even their joint survival tends to zero for positive means; through m it is zero. This computes exposure under the constructed law, not an assumption about intersections of the eleven success events. At p=0 the placeholder even covers; at p=1 it misses, but the same upper bounds apply. At either bias the raw bit tail and protected-circle argument remain valid.
