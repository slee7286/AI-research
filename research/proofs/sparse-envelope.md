# No universal divergent multiplier on sparse peaks

[Decision and independent check](../experiments/square-heading-necessity-certificate.md#review-anytime-memory) · 31 December 2026 · Written proof or proof audit, level 2. Hermes gpt-6.3-astra assisted with the argument, challenges and writing. The AI integrator reconstructed and edited the result. No formal verification, human sign-off or priority claim.

In the [public-clock model](serial-refinement.md), let F be any eventually positive nondecreasing divergent envelope. The [strict divergence and first-miss bound](overlap-halving.md) still apply.

Yes. For every eventually positive, nondecreasing, divergent real envelope F on the positive integers, there exist ONE horizon-free public-clock machine and deterministic times n_k increasing to infinity such that

    P_{n_k} L_{n_k}² / (n_k F(n_k)) → 0.

In particular the requested inequality with coefficient one holds infinitely often. Here L_t = log(e + log t) + log 10 (natural logs), w_t = min(1,√(L_t/t)), and P_n counts the maximum number of possible joint configurations through time n, including all earlier peaks, within-update and reporting phases. For each p in [0,1] and iid Bernoulli(p) data, the probability over data and fresh independent fair bits that every integer-time interval contains p is at least 1 − 639/65024 > .9. On every path, including failures, every length is ≤ 36 w_t. Neither constant depends on F. The machine depends on F through its fixed sequence of time-indexed kernels, not on p, a supplied horizon, observations outside its current update, or an output history.

The point is to remove two scale costs. Fold a noisy residue into a continuous triangular wave rather than using the discontinuous centered residue. Two small random shifts let a reflection argument bound the centered bias uniformly, even when the vote signal is tiny. Spend more confidence farther BACK from each selected endpoint, where the epoch is cheaper. The resulting endpoint cost is O(k²) in run number k, independent of how far out that run must be placed. This is consistent with strict divergence, not a bounded subsequence.

1. Calendar and invariant. Epoch j ≥ 0 has B = 2^j observations at times B through 2B−1. Put u = 1+floor(log₂(j+1)), let g = g_j be the largest dyadic power with g²u ≤ B, set g_{−1}=1, G=g_{j−1}, ρ=g/G. Since u ≤ j+1 ≤ B and B/u is nondecreasing and at most doubles, g exists and ρ is 1 or 2. Also u/B ≤ g^−2 < 4u/B. Start at a=0 with denominator 1. The only payload passed across epochs is a label. During the epoch hold a in {0,…,G}, reporting

       I(a,G) = [max(0,a−3)/G, min(G,a+3)/G].

At the last observation, after processing or ignoring it, replace a by a′ = clip_[0,g](ρa+z) and report I(a′,g) immediately instead. The entry invariant |a−Gp| ≤ 3 holds initially. On a valid entry write y = gp−ρa, so |y| ≤ 6. An offset with |z−y| ≤ 3 preserves the invariant since projection cannot increase distance to gp. All rules below are defined even on invalid entries.

2. Outside the selected runs, including all gaps, use the ordinary refresh (serial-refinement.md:19–25). H=B/g is integral. Count the B bits modulo 32H. For residue r choose the representative of floor(r/H)−ρa modulo 32 in [−16,16) as z. If the full count x satisfies |x/B−p| ≤ 2/g then |floor(x/H)−gp| ≤ 3; its offset from ρa has magnitude ≤ 9 on valid entry and is therefore recovered exactly. Conditional failure is at most 2 exp(−8B/g²) ≤ 2 exp(−8u). Here and below an independent sum of N bits deviates from its expectation by ≥ s with probability ≤ 2 exp(−2s²/N): the centered log mgf and its derivative vanish at zero, its second derivative is a tilted bit variance ≤ 1/4, and integration and exponential Markov with parameter ±4s/N give the bound. This includes degenerate bits.

3. Place the runs. Fix c=1024 (block calibration). For each integer k ≥ 10 choose an integer D = D_k ≥ k, strictly increasing, set

       U = 2^D,    A = 2^U,    J_k = {A,…,A+2D−1},    n_k = 2^(A+2D)−1.

Take D so large that A > 2D, the run starts strictly beyond the preceding run, F(n_k) ≥ k⁴, U ≥ 1024 c² (6D)², and g_A ≥ 32(6D)c U². Also require for d_k=37 w_{n_k} that d_k ≤ 1/4 and n_{k−1}d_k ≤ 1/4 (take n_9=1). These are compatible: w_n → 0, F tends to infinity along the candidate endpoints, u at j=A is U+1, and g_A > √(2^A/(4(U+1))). Choose, for example, the least qualifying D at each step. This defines the whole calendar before seeing any data. During J_k, A ≤ j+1 ≤ A+2D < 2A so u=U+1. At other j use step 2 without interruption. The long gaps are not free resets.

4. Tune each epoch separately. In J_k let ℓ = A+2D−1−j, the number of remaining epochs after this one. Let b be the least power of two ≥ k+ℓ. Thus k+ℓ ≤ b < 2(k+ℓ) ≤ 6D. Put

       f = U/(1024 c² b²),    M = g/f,    m = M²/c,    h = m/g = g/(c f²),
       W = M/16,    d = log₂ M,    T = b c² f²,    R = b c f,    Q = 32R.

The choices ensure f ≥ 1 and g ≥ 32 b c f²; hence M ≥ Q, h ≥ 32 b and d ≤ M ≤ g ≤ m. All the displayed quantities except the bit length d are integral powers of two; d is an integer. In particular m p need not be integral, but the actual shift hρa is. T=cfR and R²/T=b. The small-block calibration c does not grow with f.

5. A single word and a legal vote. Define the real, M-periodic function φ by φ(v)=v on [−M/4,M/4] and φ(v)=M/2−v on [M/4,3M/4], extended periodically. It is odd, continuous, 1-Lipschitz and bounded by M/4 in absolute value. For an active slot, x denotes the count of ones in m designated fresh positions. Let J be the difference of two independent uniforms on {0,…,W−1}, independent of x. Take a bit V with conditional probability

       Pr(V=1 | x,J,a) = 1/2 + φ(x−hρa+J)/M.

This uses only integer residues. Start the score at zero modulo Q. There are T rows. At each row start the score is ready. Visit all slots r=0,…,Q−1 in public order. Only a ready score equal to r enters that slot. It is erased; at that instant the old score is determined by the clock. After voting reload (r+2V−1) mod Q and mark done until the next row. All other paths hold their words and ignore inputs. No later slot can engage a done path. Every path thus votes once per row. The final score is held through padding; interpret it in [−16R,16R) as S, and take z=floor(S/(2R)) at refresh (four signed high bits). Do not store an unbounded score.

Each slot lasts exactly 16m observation times. Use a d-bit word, including zero extension of scores, and the following seven passes of d actual positions apiece, with two additional segments between passes 2 and 3:

(i) Compare a ready score with r, keeping an equality flag. (ii) Clear the active word. For each sign + then − and each i=0,…,d−5 draw one fresh fair bit on the first of 2^i public ticks and hold it for that group. If set, take the corresponding unit cyclic step at each of those ticks, including the first. This implements J modulo M in 2(W−1) ticks, not two stored uniforms. Then count the m sample bits by cyclic increment in the same word. (iii) Subtract hρa modulo M low to high using one borrow: each subtrahend bit is zero or one bit of a since hρ is dyadic. (iv) Fold the resulting residue v in place to M/2+φ(v). If the two high bits differ, negate modulo M by complement and carry-in one; otherwise toggle the top bit. The quadrant flag is taken before mutation. These formulas agree at both fold points. (v) Compare fresh fair bits high to low against the folded word with a three-way comparison flag, taking V=1 only for strict less. (vi) Clear the word, keeping the vote. (vii) Load the public bit string for (r±1) mod Q selected by that vote. Mark done. Pad with idles. Outside the m sample positions ignore all observations in this slot. Waiting and done paths do not perform active arithmetic. All phases, including comparison and padding, still report step 1.

The prescribed work fits since m+7d+2(W−1) ≤ 16m. Even paying for every skipped slot, the run epoch uses

       16m T Q = 512 b² c² f g² = U g²/2 ≤ B/2.

Ignore the remainder of B, retaining the old display and the bounded score or offset, and refresh on the last tick. No path selects a clock boundary.

6. Bias without a logarithmic wrap cost. Condition on a whole valid pre-epoch history at fixed p. Before a row its selected address is determined, and that row's blocks and coins are fresh. The law of the vote is the same at every address; the address enters only the reload. Iterating this conditional statement gives iid votes conditional on the entry history. Conditioning on future addresses would not justify this. In one selected slot set N=x−mp and s=hy. Then x−hρa=N+s. We show, for q the vote probability under that conditioning,

       |cf(q−1/2)−y| = |E φ(N+J+s)−s| / h ≤ 85/384 < 1/2.             (1)

First center at zero shift. Only for analysis couple J to J* = U₁−U₂ for independent continuous uniforms on [0,W), taking their floors for J. Then |J−J*| ≤ 1. Set ψ(v)=E φ(v+J*). This odd function has continuous second derivative

       ψ″(v) = [φ(v+W)−2φ(v)+φ(v−W)]/W²,

by integrating twice over the rectangular uniform densities. Thus ψ″ has Lipschitz constant ≤ 4/W². A quadratic Taylor expansion at any point has remainder ≤ 4|z|³/(6W²) at displacement z, by integrating the Lipschitz bound. In N=Σ Y_i, Y_i=X_i−p, replace one summand at a time by its negative. Conditional on all the others, the constant, linear and quadratic expectations agree; E|Y_i|³ ≤ E Y_i² ≤ 1/4. The difference in expectations per replacement is at most 1/(3W²). After all replacements the sum is −N, so oddness gives

       2|E ψ(N)| ≤ m/(3W²) = 1/12,    |E φ(N+J)| ≤ 1+1/12.

The last bound deliberately drops the factor-two gain. No normal approximation, no symmetry assumption on a biased bit and no continuous coin in the machine are required.

Next |s| ≤ 6M/(cf) ≤ M/16 and |J| ≤ M/16. On |N| ≤ M/8 the entire displacement from N+J to N+J+s is in the linear segment. Else the error in its increment relative to s is ≤ 2|s| by Lipschitz continuity. The latter event has probability ≤ (m/4)/(M/8)² = 16/c by the second moment. Therefore the left side of (1) is at most (1+1/12)/h + (32/c)|y| ≤ (1+1/12)/32 + 192/c = 85/384, using M/h=cf. This bounds the effect of arbitrarily many wraps at once, including ties.

7. Confidence and reports. Let S* = Σ(2V_i−1) over T votes, for analysis only. The score is S* modulo Q by the row rule, regardless of intermediate wraps. By (1), |E S*/(2R)−y| < 1/2. The bit tail in step 2 gives

       Pr(|S*−E S*| ≥ 2R) ≤ 2 exp(−2R²/T) = 2 exp(−2b).

Off this event |S*/(2R)−y| < 3/2, so |S*| < 15R and S=S*. Flooring loses less than one further unit and the invariant is preserved. This reasoning does not need a reset after errors.

Sum the conditional costs of the FIRST invariant failure. There are at most 2^(u−1) ordinary epochs of level u, so their total is ≤ Σ_{u≥1}(2/256)^u = 1/127. Each (k,ℓ) occurs at most once; all run costs together are at most

       Σ_{k≥10} Σ_{ℓ≥0} 2·4^(−k−ℓ) = 1/294912 < 1/512.

On survival every report covers. This is one event per p, not a union over p and not a product of marginal guarantees. Endpoints p=0,1 are allowed throughout. The label made in epoch j is displayed exactly from 2B−1 through 4B−2, including the next epoch's waits; epoch zero has only its refresh at time 1. On this range t ≥ B, so 10(e+log t) ≥ 5(j+1) and u ≤ 1+log₂(j+1) ≤ 2L_t. Since t < 4B, the length is ≤ min(1,6/g) ≤ min(1,6√(32 L_t/t)) ≤ 36 w_t on EVERY path. No output is read back.

8. All configurations. The union at a fixed public time includes different paths simultaneously. Ordinarily the held label and residue cost (G+1)32H ≤ 64B before constant factors. The ordinary offset uses only five high bits of the residue and the low five bits of ρa. In a scan the held label multiplies the word alphabet. A ready or done path needs a Q-valued score; an active, clearing, comparing or reloading path fits a single M-valued word. Even charging separately costs O((G+1)(2Q+M)) = O(g²/f). There is no stored score during accumulation and no second word for the dither or comparison draw. The current observation, current or held random bit, ready/active/done, equality, borrow, quadrant, carry, comparison, vote, bounded offset and a constant set of update/report phases cost an absolute factor. Bit positions, i, repetitions, segment, row, slot, k, ℓ, parameters and padding boundaries are fixed by time; the serial passes use actual ticks. Cyclic ±1 and unchanged are in-place state maps. The observation or fresh coin itself need only be binary at any tick.

As in serial-refinement.md:72–74, reports are deterministic label maps; even successive emission can shift by ±3, clip with bounded deficit and restore in place with a constant phase flag. Endpoint pairs have no independent alphabet. At refresh keep z, erase the word, scale a by ρ (at most one bit shift), add z and clip in place in [−16,g+16]; carry just the label, without preallocating the next workspace. This also covers invalid labels relative to p and bad votes. Thus a universal K bounds all configurations in an ordinary epoch by KB and in a run epoch by K g²/f ≤ KB/(Uf), including transitions across boundaries. No private clock, random tape, stored observation history or path-dependent program counter is used.

9. Dilute every earlier peak. Before epoch A the entire past, including all previous runs, costs at most K 2^(A−1), because every epoch costs ≤ KB. Write B_* = 2^(A+2D−1), so n_k ≥ B_*, and B=2^−ℓ B_* in this run. The pre-run ratio to B_* is ≤ K 2^(−2D)=K/U². Within the run it is ≤ K·1024 c² b² 2^−ℓ/U². But b² 2^−ℓ ≤ 4(k+ℓ)² 2^−ℓ ≤ 4k², since the consecutive ratio for the latter majorant is at most 121/200 for k ≥ 10. Finally e+log n_k ≤ 3A and L_{n_k} ≤ log(30A) ≤ 2U. Hence

       P_{n_k} L_{n_k}²/n_k ≤ 4K max(1, 4096 c² k²).

Dividing by F(n_k) ≥ k⁴ proves the claim. Waiting longer for the envelope makes D larger but introduces no D in this bound.

Failed shortcuts and controls. Serial-refinement.md:54–59,76–82 controls the sawtooth bias by an absolute √(8/b) exp(−b/16); holding that b fixed while f grows does not certify a bias ≤ 1/(2bf). This is a failure of that estimate, not a lower bound on its actual bias. Worse, a single error allocation 2 exp(−2b) per epoch over 2D epochs gives 4D exp(−2b), not a uniform run budget when D is arbitrary. Folding with two shifts deals with the first issue, reverse spending with the second. A lone small epoch could not dilute the preceding ordinary peak. Reload without the done tag could vote again one slot ahead. The earlier endpoint negative and reopening criteria are in research/experiments/square-anonymous-print-dependency-equivalence.md:262–280; the serial countercontrol and its failure conditions are in square-reversible-attribution-certificate.md:232–246 there.

## Integrator checks and scope

At fixed entry first condition on the ready score. All addresses have the same conditional vote law; unused rows still cost time, not an extra random-access channel. On the two middle quadrants the required folded word is M−v, and on the outside ones v±M/2. These are in-place maps even at 0, W, 4W, 8W, 12W and M−1. Rechecking the curvature estimate, replacing one centered summand by its negative costs twice the third-order remainder, so the total error before undoing the continuous dither is at most m/(3W²), not a constant probability multiplied by the modulus. The shift bound gives 13/384+192/1024=85/384. Ordinary and run failure allocations sum to at most 1/127+1/512. Survivor conditioning is only on past epochs, never on future votes. Charging a Cartesian product of score and block count would break the result; erasure and reload in the public slot are essential.

This is ∀F ∃machine, not one machine for every F. The prespecified kernels need not arise from a finite uniform program for a noncomputable F. No gap observations, failed paths, temporary registers or payments for old peaks have been dropped. The conclusion does not hold here as an asserted all-time upper envelope, nor is it a separation from every fixed-horizon algorithm.
