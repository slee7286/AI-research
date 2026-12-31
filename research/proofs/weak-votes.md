# Sparse serial amplification with weak votes · 31 December 2026

[Decision](../experiments/square-certified-print-fidelity.md#review-anytime-memory) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

No. There is one randomized, horizon-free public-clock machine such that, for every p in [0,1] on independent Bernoulli(p) inputs, the probability over the inputs and fresh independent fair bits that p belongs to every report is at least 1 − 639/65024 > 0.9. On every path at every integer t ≥ 1 the length is at most 36 w_t, where w_t = min(1, sqrt(L_t/t)), L_t = log(e + log t) + log 10, with natural logs. For a finite absolute K and the deterministic n_k below, for every k ≥ 10,

    P_{n_k} L_{n_k}/n_k ≤ 2K/2^k.

Here P_n charges the maximum number of possible joint configurations through n, including intermediate update and reporting phases. Thus the liminf is zero. This is a counterexample for one fixed multiplier, not an assertion for every prescribed multiplier. It uses neither an output tape nor any retained information outside the charged state.

A single narrow counter need not return an accurate estimate. It can instead return a bit with a small, controlled bias. At very sparse epochs there is time for enough independent trials to distinguish the two signs using only two aggregation flags. The cost of the held display times this narrower counter is smaller than the cost of one accurate refinement.

## Argument

1. Grid and held reports. As in research/proofs/sparse-peaks.md:9–25, epoch j ≥ 0 is B = 2^j through 2B−1. Write u = 1 + floor(log_2(j+1)) and let g = g_j be the largest power of two with g²u ≤ B. Set g_{−1} = 1, G = g_{j−1}, ρ = g/G. We have u ≤ j+1 ≤ B, u/B ≤ 1/g² < 4u/B, and ρ is 1 or 2 since B/u is nondecreasing and grows by at most a factor two. Start with a = 0 at denominator 1. Keep a in {0,...,G} throughout the epoch's measurements. At every time except the last report

       I(a,G) = [max(0,a−3)/G, min(G,a+3)/G].

   At the last time process or ignore that observation as scheduled, discard workspace except for a bounded signed offset z, replace a by a' = clip_{[0,g]}(ρa+z) and immediately report I(a',g). Carry only a' forward. The invariant needed on successful paths is |a−Gp| ≤ 3 at entry. It holds initially; epoch 0 has only the last report, [0,1]. All rules below are defined even off the invariant.

2. Sparse runs of epochs. For each k ≥ 10 put

       f = 2^k,   ℓ = f^4,   R = 2^ℓ,   U = 2^(2ℓ),   A = 2^U,
       J_k = {A,...,A+3ℓ−1},             n_k = 2^(A+3ℓ)−1.

   These are epoch indices except for n_k, an observation time. Since A > 3ℓ and the next A is at least 2A, runs are disjoint and u = U+1 throughout J_k. Here g ≥ ℓ: log_2(ℓ²(U+1)) ≤ 8k+2ℓ+1 ≤ A ≤ j, and ℓ is dyadic. The extraordinary size of A buys time per squared grid denominator; the run length separately dilutes the peak preceding it. Outside the runs use step 3; inside use steps 4–6.

3. Ordinary epochs. With H = B/g, count the B bits modulo 32H by cyclic increment on a one, starting at zero. For the final residue r put b = floor(r/H) and let z be the representative of b−ρa modulo 32 in [−16,16). For analysis let x be the full count. If |x/B−p| ≤ 2/g, then y₀ = floor(x/H) satisfies |y₀−gp| ≤ 3 and, on valid entry, |y₀−ρa| ≤ 3+3ρ ≤ 9. Since y₀ is congruent to b modulo 32, z = y₀−ρa. Thus |a'−gp| ≤ 3. For independent fresh bits the conditional probability of the contrary count event is at most 2 exp(−8B/g²) ≤ 2 exp(−8u): the centered bit log mgf has value and slope zero at zero and second derivative a tilted bit variance ≤ 1/4. Integrate twice, multiply mgfs and use exponential Markov at ±4 times the deviation threshold. This argument includes p = 0,1. This is the ordinary residue mechanism of sparse-peaks.md:17–31 with a fixed 32-bin modulus.

4. A narrow vote in J_k. Set

       M = g/f,   m = g²/ℓ,   h = m/g = g/ℓ,   d = log_2 M.

   M,m,h are integral powers of two, M is even and d ≤ g ≤ m. For each integer v = −6,...,6 in order, perform R disjoint groups of ℓ votes per group. Each vote starts at zero, counts m fresh observations modulo M, then spends 3d further observation times ignoring their inputs. Denoting the full count only in the analysis by x, the desired unsigned word and vote are

       W = (x − h(ρa+v) + M/2) mod M  in {0,...,M−1},
       vote = 1 with probability W/M.

   Concretely, in the first d ignored slots overwrite the residue by subtracting hρa modulo M from low bit to high, one bit per slot with one borrow. Each subtrahend bit is zero or a single bit of a because hρ is dyadic. In the next d slots add the public constant (M/2−hv) mod M likewise with one carry; discard the final carry or borrow. In the last d slots compare fresh independent fair bits, most significant first, to W, retaining just less/equal/greater at the first difference. Vote one precisely for strictly less; equality loses. No uniform integer or second word is stored. The bit positions and v are public. Erase the residue after the vote. In particular neither p nor a putative probability (ρa+v)/g has to be supplied to the machine, even next to the endpoints.

   A group passes if all its votes are one. Accept v if at least one of its groups passes. Maintain a within-group AND flag initialized to one and a within-threshold OR flag initialized to zero. Reset them at the public boundaries, processing every scheduled vote regardless of the flags. Initialize z = −6 and overwrite z by each accepted v. Thus z is the largest accepted v, or −6 if none. Ignore all remaining inputs in the epoch until the common refresh in step 1. The slots used are

       13 R ℓ (m+3d) ≤ 52 R ℓ m = 52 R g² ≤ U g² ≤ B,

   since R ≥ 52 and U = R². This includes the actual time for the coin comparison and both bit passes. The display never stops during this computation.

5. Reliability of a weak vote, including wraps. Fix p and condition on the pre-epoch history with valid entry. Write y = gp−ρa, so |y| ≤ 6. For a fixed v let N = x−mp, D = x−h(ρa+v), Z = W−M/2. Thus Z is D reduced into [−M/2,M/2), and

       E[D]/M = (y−v)/f³,       |E[D]| ≤ 12 M/f³ ≤ M/4.

   If Z ≠ D then |D| ≥ M/2, |N| ≥ M/4 and |Z−D| ≤ 2|D| ≤ 4|N|. This also covers multiple wraps and the positive half-modulus tie. For m independent centered bits of absolute value ≤ 1 and variance ≤ 1/4, expansion gives E[N⁴] ≤ m/4 + 6 binom(m,2)/16 ≤ m²: all terms with a singleton vanish. Consequently, writing q_v for the conditional probability of vote one,

       |q_v − 1/2 − (y−v)/f³|
         ≤ E|Z−D|/M
         ≤ 4 E[(|N|/M) 1{|N|≥M/4}]
         ≤ 256 E[N⁴]/M⁴ ≤ 256/f⁴ ≤ 1/(2 f³).

   Here m/M² = 1/f² and f ≥ 1024. This controls bias, not the probability that every vote in the epoch avoids wrapping. In particular q_v ≥ (1+f^(−3))/2 for y−v ≥ 1 and q_v ≤ (1−f^(−3))/2 for y−v ≤ −1. No sign condition is needed between these cases.

6. Amplification and the new label. Conditional on the fixed history, votes for each v are iid: fresh disjoint sample slots and fair bits, a frozen label and no flag feeding back into vote generation. If y−v ≥ 1, rejection has probability

       (1−q_v^ℓ)^R ≤ exp(−R q_v^ℓ) ≤ exp(−(1+f^(−3))^ℓ) ≤ exp(−f),

   since (1+f^(−3))^ℓ ≥ 1+ℓ/f³ = 1+f. If y−v ≤ −1, acceptance costs at most R q_v^ℓ ≤ (1−f^(−3))^ℓ ≤ exp(−f). Union bound only these required decisions, for cost ≤ 13 exp(−f) per epoch. When all required decisions are correct, z ≤ y+1 because no v ≥ y+1 can pass and the default is ≤ y. If y ≥ −5 then floor(y−1) is tested and must pass, giving z > y−2. If y < −5 the default lower bound z ≥ −6 already suffices. Hence |z−y| < 2 even if all ambiguous answers conspire or are nonmonotone. Clipping does not increase distance to gp. In particular the invariant resets rather than adding a new error to an old one.

7. One infinite-stream guarantee. For fixed p bound the probability of the first failed invariant update by summing the preceding conditional bounds on histories with no earlier failure. There are at most 2^(u−1) epoch indices of level u. Since exp(−8) < 1/256 the ordinary sum is at most ∑_{u≥1}(2/256)^u = 1/127. In J_k the total is at most 39ℓ exp(−f) ≤ 2^(6+4k−2^k) ≤ 2^(−k), since 2^k ≥ 6+5k at 10 and thereafter by induction. These costs sum to at most 1/512. Step 1 then gives simultaneous coverage with the claimed probability, without a union over means or over redisplays. On all paths the label made in epoch j is shown exactly from 2B−1 to 4B−2. On this span 10(e+log t) ≥ 5(j+1), so u ≤ 1+log_2(j+1) ≤ 2L_t. Thus length ≤ min(1,6/g) ≤ min(1,6 sqrt(32 L_t/t)) ≤ 36 w_t. No exception on failures.

8. Joint workspace. Use the public-clock state conventions of research/proofs/rare-refresh.md:68–74 and sparse-peaks.md:37. At ordinary sample layers (G+1)32H ≤ 64B. The high five bits of the residue give b and only the low five bits of ρa are needed for z. In a run the old-label by residue alphabet is (G+1)M ≤ 2g²/f. The bounded offset, current input or coin, vote, AND, OR, comparison, borrow, carry and a fixed number of transition/report phases cost only an absolute factor, even on bad paths. The three passes of d slots are actual distinct public times, not d private phase values within one update. Cyclic successor overwrites one residue, as in the controls. There is no second counter, large threshold word, stored random string, position or group number. Reports are functions of time and the current label. Even to emit endpoints successively, shift the label in place by ±3, clip with a bounded deficit flag, and restore it, leaving the residue alone; the extended old range has at most G+7 values. At refresh erase the residue, shift a by at most one bit, add z and clip in place; the signed range is contained in [−16,g+16]. No old/new label product. Since g ≤ B and in runs g ≤ g²/f, one absolute K bounds every layer including transients by KB ordinarily and K g²/f ≤ KB/(Uf) in J_k. Allocate next epoch space only at its first transition.

9. All previous layers. Every epoch i < A, including all earlier runs, costs at most K 2^(A−1). Every epoch in this run costs at most K 2^(A+3ℓ−1)/(Uf). These cover through the last report at n_k. Since n_k ≥ 2^(A+3ℓ−1) and e+log n_k ≤ 3A,

       P_{n_k}/n_k ≤ K max(2^(−3ℓ), 1/(Uf)),
       L_{n_k} ≤ log(30A) = log 30 + U log 2 ≤ 2U.

   Thus the normalized peak is at most 2K max(2^(−ℓ),1/f) = 2K/f. This proves the claimed zero liminf by nonnegativity. It does not bound the limsup.

Controls and failed shortcuts. Research/experiments/square-proof-preserving-placement-certificate.md:126–132,248–266 and research/proofs/rare-refresh.md:17–46,76–82 retain the deterministic multiplier-36 bounded-subsequence witness with error ≤ 159/4064. Its guarantee that a good group gives an accurate representative cannot just be assumed at m/g² = 1/ℓ: the old one-block tail bound 2 exp(−m/(2g²)) is then vacuous. Requiring all votes to avoid wraps, or treating a weak vote as .99 reliable, is not the argument here. Counting a full new sample total next to the held label would also mischarge space. The proof in research/proofs/linear-peaks.md:7–15,43–45 obtains its small first-miss mass infinitely often, not on these prescribed runs. The divergence at P_{n−1} L_n²/n in band-survival.md:7 and the terminal comparison in live-state-bound.md:29–37 are not reversed.

## Independent reconstruction and limits

I charged the cycle position to public time only where the schedule fixes it without reference to votes. Both flags, the held output and the active residue are charged simultaneously, including unsuccessful histories. The serial slots require no stopping rule depending on success. Conditional on the old label, the samples and random bits in disjoint slots are fresh; unanimity is amplified in only one direction. Rechecked 1/127 + 1/512 = 639/65024, 256/f ≤ 1/4, and 6√32 < 36. Earlier bad or very large layers count at the run endpoint; dropping them would not prove a bound on the peak. Only the prescribed subsequence is small. This does not resolve an upper limit, a prescribed smaller width multiplier, or storage of a private clock.

## Primary comparisons

- Wu, Wang and Deng, The Cost of Working Memory in Streaming Mean Estimation, https://arxiv.org/pdf/2610.39540v1, 29 Oct 2026, wu.pdf. §2 p.4 (2.1)–(2.3) uses known horizon, public time, terminal Gaussian risk and unrestricted within-step computation. Appendix A pp.13–16 (A.3)–(A.4), Lemma A.3 (A.6)–(A.7), (A.8)–(A.11), proof at (A.15): credit modular measurements, fixed-label conditioning, product storage and clocked runs. Their four-state lemma assumes iid votes correct with probability ≥ .99 and flips on unanimous opposition, citing Cover (1969). Here the margin can vanish, and the one-sided OR of unanimous groups is analyzed directly. Their terminal theorem does not supply this simultaneous guarantee, nor does our witness establish their terminal minimax theorem.
- Howard, Ramdas, McAuliffe and Sekhon, Time-uniform, nonparametric, nonasymptotic confidence sequences, https://arxiv.org/pdf/1810.08240v10, arXiv stamp 23 Nov 2026, howard.pdf. Eq. (1) p.1, Theorem 1 p.8 and Appendix A.1 pp.25–26 (38)–(46), especially (43),(46). Credit geometric epochs and summable spending. Their stitched sub-gamma boundary uses increasing h with summable reciprocals bounded by one; the nonmonotone run spending here uses a direct union bound, not that substitution. No state bound follows from stitching; this is not a general sub-gamma result.
- Hughes, Sharp S^(2/3) law for decision graphs, https://zenodo.org/records/25803644, 26 Dec 2026 edition, sharp.pdf, Lemma 4 p.2 and Remark 5 p.3. The variance/covariance and spread/Hölder calculation for read-once independent bits charges total internal nodes, not an eventual peak at this normalization. It is background for the lower controls, not needed in steps 1–9. No certification claim.
