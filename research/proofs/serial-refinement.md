# Serial refinement refutes a peak-state lower bound · 31 December 2026

[Decision](../experiments/square-reversible-attribution-certificate.md#review-anytime-memory) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

No. There is one horizon-free randomized public-clock machine for which, for every p in [0,1] and independent Bernoulli(p) observations, the probability over observations and fresh independent fair bits that **all** reports contain p is at least 1 − 639/65024 > 0.9. On every path, at every integer t ≥ 1, length is at most 36 w_t, where w_t = min(1,√(L_t/t)), L_t = log(e + log t) + log 10, natural logs. With P_n charging the peak of all joint configurations through n, including update and reporting phases, it has

    liminf_{n→∞} P_n L_n^(3/2)/n = 0.

The counterexample uses no output readback, hidden seed or auxiliary tape. Its key operation is to spend a separate public time slot on each possible value of a running vote score. A path waiting for its slot stores its score. A path taking a vote erases the score: its old value is the current slot index. The new score is written only after the vote workspace is erased. The two alphabets thus add instead of multiplying. The held display is still charged throughout. This is a written argument, not a formal or human verification.

Use the [public-clock model](../unassigned/anytime-memory.md) and [weak votes](weak-votes.md) as control. The machine is a sequence of time-indexed transition kernels independent of the parameter; charge every reachable joint configuration at each layer.

## Derivation

1. Conditional refinement control, with no fixed label assumption. Fix any finite segment of B fresh bits, the same initial state law at both biases, and a binary terminal decision (possibly with earlier absorption). If its probability differs by at least a > 0 at two biases distance d apart in [1/4,3/4], it needs at least c a³/d³ sensitive pre-bit nodes counted across time, for an absolute c > 0. Indeed freeze the experiment, not the bias. For an intermediate bias u let m_z be the visit probability, h the continuation probability, A_z the difference of the two conditional next h means given bit one versus zero, r = u(1−u). Differentiating the product of affine bit-averaged kernels gives F′(u) = Σ m_z A_z. Martingale variance gives r Σ m_z A_z² ≤ 1. For two independent copies, absolute h separation is a submartingale by Jensen; at a collision at z the expected gain is at least 2r|A_z| by conditioning on opposite bits. Hence 2r Σ m_z²|A_z| ≤ 1. Hölder gives |F′|³ ≤ N/(2r²) for N sensitive nodes. Use r ≥ 3/16 and the mean value theorem. This works with fresh stochastic transitions and a common random start. It does not assume that any part of that start remains in memory. For W states per layer it caps inverse detectable spacing at constant advantage by O((BW)^(1/3)); Cauchy–Schwarz also gives O(√B).

   In an anytime application kill at first exclusion of either of two means, deciding against the excluded one (break simultaneous exclusion arbitrarily). From the original common start, spacing d = (C+1)w_n forces termination by n with error ≤ .1 at each endpoint. Sensitive nodes after time i must report both. Integrating left endpoints over [1/4,1/2] for large n gives Ω_C(w_n^−3) ≤ 1 + C Σ_{1≤i<n} S_i w_i ≤ 1 + 2C P_n √(nL_n), i.e. only Ω_C(n/L_n²) by this calculation. Here S_i counts report states; an initial randomization can be folded into the first kernel. A conditional suffix restart would need a common law, not just two histories good at different means. See live-state-bound.md:13–27 and linear-peaks.md:11–15,31–39; the latter constructs such a law by taking the minimum of surviving sublaws. At an arbitrary late epoch one cannot simply assume a large overlap with exponentially small suffix errors. Below the machine beats the proposed bound even with a held label.

2. Common scheme. Use the grid, hold and ordinary refresh of weak-votes.md:15–19,28 (also sparse-peaks.md:13–27). Epoch j ≥ 0 comprises times B = 2^j through 2B−1. Put u = 1 + floor(log₂(j+1)), and g = g_j the largest power of two with g²u ≤ B. Set g_{−1}=1, G=g_{j−1}, ρ=g/G. Then u ≤ j+1 ≤ B, u/B ≤ 1/g² < 4u/B, and ρ is 1 or 2 since B/u is nondecreasing and increases by at most a factor two. Initially a=0 at denominator 1. Hold a in {0,…,G}, reporting

       I(a,G) = [max(0,a−3)/G, min(G,a+3)/G]

   until the last time of the epoch. After processing or ignoring that last bit, use a bounded integer z to replace a by a′ = clip_[0,g](ρa+z) and immediately report I(a′,g). Carry only a′ forward. The entry invariant |a−Gp| ≤ 3 is initially true. Its preservation, not a succession of marginal guarantees, will pay for the infinite sequence. Epoch 0 has only its last report, [0,1].

   Ordinarily H=B/g. Count all B inputs modulo 32H by cyclic increments. For final residue r take z congruent to floor(r/H)−ρa modulo 32 in [−16,16). If the full count x satisfies |x/B−p| ≤ 2/g, then |floor(x/H)−gp| ≤ 3, so on valid entry |floor(x/H)−ρa| ≤ 9. The residue therefore recovers exactly this offset. Conditional failure costs at most 2 exp(−8B/g²) ≤ 2 exp(−8u). For this and the bounds below a centered bit has log mgf with value and derivative zero at zero and second derivative a tilted bit variance ≤ 1/4. Integrate twice, multiply mgfs and optimize exponential Markov to get 2 exp(−2s²/N) for absolute deviation ≥ s in N independent bits. This includes degenerate input means.

3. Sparse run schedule. For each integer k ≥ 10 define

       f = 2^k,  b = 2^s the least power of two ≥ 64k,
       U = 512 b⁴ f = 2^D,   D = 9 + 4s + k,   A = 2^U,
       J_k = {A,…,A+2D−1},   n_k = 2^(A+2D)−1.

   J_k is a set of epoch indices, n_k an observation time, not a supplied horizon. We have s ≤ k (64k ≤ 2^k), b < 128k, D ≤ 6k, 4D ≤ 2^k. The runs are disjoint since A > 2D and the next A is at least 2A. In a run u = U+1 and g ≥ 32 b² f²: the base-two log of (32 b² f²)²(U+1) is at most 2(5+2s+2k)+D+1 ≤ 11+14k ≤ U ≤ A ≤ j. Outside all runs use only the ordinary rule.

4. One run epoch. Set

       M = g/f,   m = M²/b,   h = m/g = g/(b f²),   d = log₂ M,
       T = b³ f²,   R = b² f,   Q = 32R.

   M,m,h,T,R,Q are integral powers of two, M ≥ Q and d ≤ M ≤ g ≤ m. The score starts at 0 modulo Q. There are T rounds. Each round scans r = 0,…,Q−1 in fixed public order. One slot per r costs m+7d observation times, whether active or idle. At round entry mark the score ready. Only a ready score equal to r enters slot r's computation. Other paths hold the score and ignore inputs. The active path computes one vote V and exits with score (r + 2V − 1) mod Q marked done. Done paths wait even if their new score matches a later slot. At the next round boundary change done to ready. Thus every path takes precisely one vote per round. No clock position is chosen by the path.

   In the active slot let x denote, for analysis only, the number of ones in the m sample positions. Compute

       W = (x − hρa + M/2) mod M,      Pr(V=1 | x,a) = W/M.

   Here and below unsigned residues begin at zero. Use a single d-bit word, initially the zero-extended score. The slot consists of the following public segments: d bit positions to compare a ready score with r, d to clear the active word, m to count modulo M, d to subtract hρa modulo M from low to high with a borrow, d to add M/2 modulo M (toggle the high bit), d to compare independent fair bits to W from high to low, d to clear the active word, and d to load (r±1) mod Q into it according to the saved vote. Only the m sample positions consume observations for the count; ignore observations in the seven passes. In the subtraction, hρ is dyadic, so each subtrahend bit is zero or one bit of a. For the strict comparison retain only less/equal/greater, voting one for less; exact equality loses. The two reload bit strings are public constants of this slot. Inactive paths need none of the arithmetic. All these rules are total even on invalid entries.

   At the end let S be the signed representative of the score in [−16R,16R). Set z=floor(S/(2R)) in {−8,…,7}, the signed high four score bits. Ignore any remaining observations until the common refresh. The total slot cost, **including the slots a given path skips**, is

       T Q (m+7d) ≤ 8 T Q m = 256 b⁴ f g² = U g²/2 ≤ B/2.

5. Selected votes and wraps. Fix p and condition on an entire valid pre-epoch history. Write y=gp−ρa, so |y| ≤ 6. Given the history before each round, the selected r is already determined; its m bits and comparison coins are fresh and have the same distribution for every r. In particular r affects the reload but not W. Iterated conditioning gives iid votes given the pre-epoch history, even though their locations depend on previous votes. Equivalently expose the fresh row of Q independent blocks only after fixing the address. No conditioning on the final address sequence is used.

   For one selected block put N=x−mp, E=x−hρa, Z=W−M/2. Then E=N+hy and E[E]/M=y/(bf), where E[·] denotes expectation. Since |hy| ≤ M/4, a wrap (Z ≠ E) implies |E| ≥ M/2, |N| ≥ M/4, and |Z−E| ≤ 2|E| ≤ 4|N|. This includes the half-modulus tie and multiple wraps. Thus for q=Pr(V=1) under the conditioning,

       |q−1/2−y/(bf)| ≤ (4/M) E[|N| 1{|N|≥M/4}]
                        ≤ √(8/b) exp(−b/16) ≤ 1/(2bf).

   The middle inequality uses E[N²] ≤ m/4, the bit tail ≤ 2 exp(−b/8), and Cauchy–Schwarz. For the last, exp(−b/16) ≤ 2^(−4k) and 32 b f² ≤ 2^(5+3k) ≤ 2^(8k). This is a bias estimate, not an assumption that all intermediates are accurate.

6. Amplification. Write S* = Σ_{i=1}^T (2V_i−1) for the unbounded sum, never stored. The final score is S* modulo Q by induction, even if earlier partial sums wrapped. Since T=bfR and R²/T=b,

       |E[S*]/(2R) − y| ≤ 1/2,
       Pr(|S*−E[S*]| ≥ 2R) ≤ 2 exp(−2R²/T) = 2 exp(−2b).

   Off this exceptional event |S*/(2R)−y| < 3/2 and |S*| < 15R. So S=S*, and flooring costs less than one further unit. Hence |z−y| < 5/2 and clipping toward [0,g] leaves |a′−gp| ≤ 3. No threshold monotonicity, no small probability of *intermediate* score wraps, and no estimate of p on a tape is needed.

7. Simultaneity and deterministic width. Sum conditional costs of the first invariant failure. There are at most 2^(u−1) ordinary epochs at level u, hence ordinary cost ≤ Σ_{u≥1}(2/256)^u = 1/127 since exp(−8)<1/256. Run k costs ≤ 4D exp(−2b) ≤ 2^(−k); their sum from k=10 is ≤ 1/512. Thus the total is ≤ 639/65024. On no failure every report covers, with no union over p or over repeated displays. The argument is uniform in the fixed p, including 0 and 1.

   On *all* paths the label made in epoch j is displayed from 2B−1 through 4B−2. Here 10(e+log t) ≥ 5(j+1), so u ≤ 1+log₂(j+1) ≤ 2L_t. Since t < 4B and g^−2 < 4u/B, the length is at most min(1,6/g) ≤ min(1,6√(32 L_t/t)) ≤ 36 w_t. There is no fallback display after a bad vote.

8. Peak configurations. At a public time the old label multiplies the workspace. Ordinary sample layers have (G+1)32H ≤ 64B possibilities before flags. Only five high residue bits and five low bits of ρa enter the ordinary offset. In a scan, a waiting or done path has a Q-valued score; an active path has an M-valued word. Even counting these disjoint modes separately costs O((G+1)(2Q+M)) = O(g²/f), not O(GQM). The comparison-before-erasure, in-place clearing and reloading phases also fit one word. During sampling the erased score is recoverable because *every active path at this time had the same old score r*. An arbitrary waiting score is not erased. The current input or coin, ready/active/done, equality, comparison, borrow, vote, offset and a bounded number of operation/report phases cost a fixed factor. Bit positions, round, slot and sample boundaries are fixed by public time; even the seven bit passes use real observation times, not d hidden internal phase values.

   As in weak-votes.md:68 and rare-refresh.md:68–74, cyclic successor is an in-place state map. Reports are deterministic maps of time and label. Even emitting endpoints successively, shift the label by ±3, clip with bounded deficit and restore, leaving the word alone; at most G+7 old-label values are needed. At refresh keep z, erase the word, shift a by at most one bit, add z and clip in place, all within [−16,g+16]. There is no old by new label product. No following workspace is preallocated. Since g ≤ g²/f in runs, an absolute K bounds every layer, including transients and failed paths, by KB ordinarily and K g²/f ≤ KB/(Uf) in a run. In particular the bound charges all states simultaneously possible at a given clock time, not an average over paths.

9. All earlier peaks. Before epoch A every epoch i, including previous runs, costs ≤ K 2^(A−1). The run through n_k costs at most K 2^(A+2D−1)/(Uf). As n_k ≥ 2^(A+2D−1), e+log n_k ≤ 3A and L_{n_k} ≤ log(30A) ≤ 2U,

       P_{n_k}/n_k ≤ K max(2^(−2D), 1/(Uf)) = K/(Uf),
       P_{n_k} L_{n_k}^(3/2)/n_k ≤ 2^(3/2) K √U/f
                                  = 2^(3/2) K √512 b² / √f → 0.

   Indeed U ≥ f, b < 128k and f=2^k. This proves the zero lower limit by nonnegativity. A single isolated low-space epoch would not suffice.

10. Amplification comparison and failed shortcuts. The old weak-votes.md:21–26,41–45,60–75 schedule used ℓ=f⁴ votes per unanimous group, 2^ℓ groups and U=2^(2ℓ). Its peak certificate pays a factor √U/f at the new normalization, which does not vanish. With that recipe even the sample slots alone cost 13·2^(f⁴) g², while B < 4(U+1)g²; taking f above √U cannot fit. This rules out that retuning, not every possible amplifier. Conversely keeping a growing score beside the new residue would pay Q M per label, losing the saving. Merely omitting the done tag permits multiple moves per round.

    To compare directly to step 1, fix a=G/2 and p=1/2 ± 2/g in a large run epoch. Both entries satisfy the invariant. Testing the sign by z ≥ 0 separates them except for the error of step 6. For this fixed start the available width is O(M) (the held a is fixed) and the spacing is 4/g: amplification in inverse spacing over M is of order g/M=f. Step 1 permits at most order (BM)^(1/3)/M = O(f b^(4/3)) since B < 4(U+1)g². Thus the scan approaches the time-by-node bound up to a power of the logarithm of f; exact optimality is not needed. The sensitive-node argument does not require retaining a. A universal per-epoch lower bound strong enough to imply the proposed liminf cannot be deduced by multiplying a score alphabet into a vote counter. The scan itself is a legal competing architecture.

## Independent check and failure modes

The integrator check distinguishes waiting, active and done paths at the same public time. In the active case the erased vote score is uniquely the public slot address; it need not be recovered by reading old output. A score reloaded one slot ahead cannot vote a second time because it is done. Fixing the selected block **after** conditioning on all future addresses would be unsound. Condition only up to each row; the same fresh-block law then iterates. Charge the held display throughout and all earlier peaks. Since U=512 b⁴ f and b is below 128k while f=2^k, the bound at n_k is even O(b⁴/U²) for the peak ratio: every fixed power below two gives a vanishing normalized subsequence. This does not resolve power two or imply that ordinary epochs have the same space. Reopen if a score must coexist with a live accumulator or the clock must be stored privately.

## Attribution and limits

Wu, Wang and Deng, arXiv:2610.39540v1 §2 (2.1)–(2.3), Appendix A pp.13–16 Lemma A.3 and (A.6)–(A.11), (A.15): credit modular counters, scheduled voting and conditional iid amplification. Their high-accuracy base votes differ from the small biases below. Howard et al., arXiv:1810.08240v10 Theorem 1 and Appendix A.1 (38)–(46), give time-uniform stitching; our nonmonotone spending is summed directly. Hughes, *Sharp S^(2/3) law for decision graphs*, Zenodo 25803644, Lemma 4 (1) and Remark 5 pp.1–3: spread and variance argument for total internal nodes. Its stochastic-layer adaptation below does not import a sharp constant or formal verification. No separation from fixed-time estimation or all-horizon upper bound of the sparse order.
