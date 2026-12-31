# Rare refreshes defeat eventual divergence · 31 December 2026

[Decision](../experiments/square-proof-preserving-placement-certificate.md#review-anytime-memory) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

No. There exists one deterministic, horizon-free public-clock machine and a finite absolute constant K such that for every p in [0,1], on independent Bernoulli(p) inputs,

- Pr_p(p in I_t for all integers t >= 1) >= 1 - 159/4064 > 0.9;
- on every path and at every t, |I_t| <= 36 w_t, where L_t = log(e + log t) + log 10 and w_t = min(1, sqrt(L_t/t)), with natural logs;
- at the unbounded, deterministic sequence n_k below, P_{n_k} L_{n_k}/n_k <= 12K for every k >= 8, counting every earlier layer and intermediate update and reporting configuration.

Thus the proposed divergence is false even with the sparse control's multiplier 36. This is a written counterexample (level 2), not a claim of an optimal lower envelope. The key is to reuse the same counter for several independent refinements of a held display. Accept a group whose offsets are close, not necessarily equal. If even one member is accurate, it certifies the representative, and no growing vote count has to coexist with the display.

Source locators refer to registration `deccbaa594ed0168396bf92b1030668f53de011b`. Peak means the largest number of possible configurations at any layer or intermediate phase through n, not bits and not the sum of layer sizes. No private clock, external record or readback.

## Argument

1. Public schedule. Epoch j >= 0 consists of B_j = 2^j consecutive observations, times B_j through 2B_j-1. For integers k >= 8 put

   A_k = 2^(16·4^k),   J_k = {A_k,...,A_k+2k-1},   n_k = 2^(A_k+2k)-1.

   These are runs of epoch indices, not time indices. They do not overlap: A_{k+1} = A_k^4 and A_k > 2k. Outside the runs, take a single block of m = B_j bits. In J_k take 2^k groups of k consecutive disjoint blocks each, each block of length m = B_j/4^k = 2^(j-2k). This uses k·2^k m <= B_j bits since k <= 2^k. Process them from the start of the epoch, ignoring remaining bits. All boundaries, including which bit ends a group, are functions of the public time only. No n_k is an input.

2. Grid and display. Set u_j = 1 + floor(log_2(j+1)), and take g_j the largest power of two with g_j^2 u_j <= B_j. It exists because u_j <= j+1 <= B_j. Then u_j/B_j <= 1/g_j^2 < 4u_j/B_j. Since u_j stays fixed or rises by one, B_j/u_j is nondecreasing and grows by at most two per step. With g_{-1}=1, write G=g_{j-1}, g=g_j, rho=g/G in {1,2}. In a run u_j >= 16·4^k, so m/g^2 >= 16. Ordinarily m/g^2 >= u_j. Thus H=m/g is an integer power of two in both cases. All these parameters index time-dependent maps; e.g. the exponent of g is floor((j-ceil(log_2 u_j))/2).

   Start with a=0 at denominator 1. Hold the previous label a in {0,...,G} unchanged throughout all blocks. At every time before the last time of the epoch report

   I(a,G) = [max(0,a-3)/G, min(G,a+3)/G].

   At the last time, after processing or ignoring that bit, replace a by the new label specified below and immediately report it on denominator g. Carry just that label forward. Epoch 0 has only the last-time case; its report is [0,1].

3. One reusable counter. At each block start set R=0. On each selected bit X overwrite R by (R+X) mod (32H). At the block end compute

   b = floor(R/H + 1/2) mod 32,
   v = the unique integer in [-16,16) congruent to b - rho a modulo 32.

   Rounding halves upward and the half-open interval specify every tie. Reset the residue for the next block. In an ordinary epoch let z=v. In a run initialize z=0. For each group save its first v as h, and maintain one flag indicating that every subsequent v in this group has satisfied |v-h| <= 2, in ordinary signed distance, not circular distance. At the end of each passing group overwrite z=h; otherwise leave z alone. Process all groups irrespective of their outcomes. This keeps the last passing representative, or zero if none pass. Finally set

   a' = clip_{[0,g]}(rho a + z).

   This includes all failure paths. No true mean, accuracy indicator, full count, old report readback, random seed or retained input is part of the transition.

4. Deterministic correctness on qualifying blocks. Fix p. Assume |a-Gp| <= 3 on entry, true at initialization. For analysis only, let x be a block's full count and y=floor(x/H + 1/2). Since x-R is a multiple of 32H, y is congruent to b modulo 32, even when rounding b wraps through zero. Call an ordinary block good if |x/m-p| <= 2/g and a run block good if |x/m-p| <= 1/(2g). Respectively |y-gp| <= 5/2 and <= 1. In both cases

   |y-rho a| <= 5/2 + 3rho <= 17/2 < 16,

   so on a good block v=y-rho a exactly. An ordinary good block therefore gives |a'-gp| <= 3. In a run, all-good groups pass: each member has v within one of gp-rho a. Moreover, if a passing group contains even one good block, then |rho a+h-gp| <= 2+1 = 3, whether or not its first block was good. Clipping cannot increase distance to gp. Thus it suffices that some group is all good and no group is all bad. The invariant resets without accumulating rounding error. This deals with p at a rounding threshold, p=0 or 1, and labels near the clipped edges.

5. Reliability for the entire infinite stream. For a Bernoulli bit the log mgf of X-p and its derivative vanish at zero; the second derivative is a tilted Bernoulli variance <= 1/4. Hence the log mgf is <= lambda^2/8 on both sides of zero. Multiplying over a fresh length-m block and using exponential Markov at lambda = +/-4r gives Pr_p(|x/m-p|>r) <= 2 exp(-2mr^2), also conditional on the pre-epoch history. Good-block events use only the individual fresh bits and p. They are independent across the disjoint blocks, not assertions about independence of successive displays.

   Ordinary error costs at most 2 exp(-8u_j). There are at most 2^(u-1) indices with level u. Since exp(-8)<1/256 the sum is at most sum_{u>=1}(2/256)^u = 1/127.

   In J_k each block is bad with probability at most 2 exp(-m/(2g^2)) <= 2 exp(-8) < q = 1/128. Conditional on the past, the probability of no all-good group is bounded by

   (1-(1-q)^k)^(2^k) <= exp(-(2(1-q))^k) <= exp(-(3/2)^k) <= exp(-2k) <= 4^(-k).

   The penultimate exponent comparison follows at k=8 and then by induction since (k+1)/k <= 3/2. The probability of any all-bad group is <= 2^k q^k = 64^(-k). Across all runs the sum is at most

   sum_{k>=8} 2k(4^(-k)+64^(-k)) <= 4 sum_{k>=8} 2^(-k) = 1/32.

   Here k <= 2^k. Exclude the union of these adverse events and the ordinary bad blocks. Induction by step 4 gives simultaneous coverage of every refresh and hold. The failure probability is at most 1/127 + 1/32 = 159/4064. There is no union over p, no need to detect bad blocks, and no spending per redisplay.

6. Width on every path. The label produced by epoch j is displayed precisely from 2B_j-1 through 4B_j-2, so B_j <= t < 4B_j. On this span 10(e+log t) >= 5(j+1); log 2 > 1/2 implies u_j <= 1+log_2(j+1) <= 2 L_t. Hence

   |I_t| <= min(1,6/g_j) <= min(1,6 sqrt(32 L_t/t)) <= 36 w_t.

   No fallback display is wider, including when no group passes.

7. Joint storage including transients. At each fixed time the product for old label and residue has size

   (G+1)·32H <= 64m,

   because G <= g. The two saved offsets h,z and the transient v have 32 possibilities apiece; the pass flag, bit, carry and phase have fixed finite alphabets. No round, epoch, group, block or sample index is stored. R is a single power-of-two cyclic register. Its high five bits and, when H>1, the next rounding bit give b by a five-bit increment modulo 32; for H=1 take the high five bits as is. Only the low five bits of a are needed for v. Thus the vote and comparison use bounded extra configurations, including rollover and |v-h| up to 31. Resetting R does not require a second register. During unused bits z can simply be held with a.

   At refresh discard R, shift a by zero or one bit in place, add z and clip; the signed intermediate range lies in [-16,g+16]. No second large label is live. For output, the maps are determined by the label and public denominator. Even emitting endpoints in succession, add -3 or +3 in place, clip with a bounded deficit flag and restore before the next operation. With R still held the extended old-label range has at most G+7 values; after refresh g <= m. These are fixed phases of time-indexed maps, with cyclic successor and in-place label updates as in research/proofs/sparse-peaks.md:37, not a private clock or a circuit-size bound. The next epoch initializes its workspace only on its own first transition. Consequently a single finite absolute K bounds the number of configurations, even summing the fixed phases, by K m throughout epoch j. This charges all combinations, not just likely ones.

8. All past peaks. In every epoch i < A_k, block length is at most 2^i <= 2^(A_k-1). In J_k it is 2^(i-2k) <= 2^(A_k-1). This covers everything through the last report at n_k. Thus P_{n_k} <= K 2^(A_k-1) and P_{n_k}/n_k <= K/4^k since n_k >= 2^(A_k+2k-1). Also e + log n_k <= e + (A_k+2k)log 2 <= 3A_k, so

   L_{n_k} <= log(30A_k) = log 30 + 16·4^k log 2 <= 12·4^k

   for k >= 8 (log 30 < 4, log 2 < 0.7). This proves the bounded ratio without deleting prior peaks or allocating any of the next epoch early.

Controls and failed shortcuts. In research/proofs/linear-peaks.md:11–15,43–45 summability of integrated first-miss masses yields an infinitely-often small error for the restarted experiment, not that bound at a prescribed rare subsequence. The original-law odds packing does not upgrade this quantifier. In the sparse control, simply taking a single block at the new thinning would give only a constant-order exponent from this block bound: u_j = 16·4^k+1 on J_k and m/g^2 is between u_j/4^k and 4u_j/4^k. That upper-bound calculation does not certify summable errors; it does not disprove the single-block machine. Requiring exact bin agreement would also discard the all-good guarantee when good labels straddle a boundary. The tolerance test above avoids a unique-vote hypothesis. A separate full block count with the held label would charge (G+1)(m+1) configurations, not the product in step 7.

## Independent challenges

The last passing group is not an independent draw from the original block distribution. I checked the implication pathwise instead: one all-good group guarantees acceptance somewhere, and a passing group with any good member certifies its first offset within three of truth. Thus selecting the last needs neither a conditional unbiasedness assumption nor an unbounded vote counter. Group failures should be charged only over the designated epochs, not every time the same display is read. At k=8, (3/2)^8 exceeds 25 while 2k=16; the ratio to 2k increases. The ordinary and exceptional bounds add to 159/4064. The lack of a hidden peak depends on counting the cyclic residue together with the previous label, not separately maximizing each register: (G+1)32m/g ≤ 64m. The largest earlier and current block lengths through the final report have the same upper bound. The logarithmic coefficient log(30)/4^8 + 16 log 2 is below 11.091 and only decreases. There is no free workspace other than the specified clock and time-dependent maps, and no lower bound at these epochs follows from infinitely many peaks elsewhere.

## Credit and limits

- Wu, Wang and Deng, The Cost of Working Memory in Streaming Mean Estimation, https://arxiv.org/pdf/2610.39540v1, 29 Oct 2026, wu.pdf, eda04eff02f1ed3e423630142152a75d2eb8e8e0f97b3eec1db6454648a72bc8. §2 p.4 (2.1)–(2.3): known n, public time, persistent states, terminal Gaussian squared loss and baseline protection, unrestricted within-step computation. Appendix A pp.13–16 (A.3)–(A.4), Lemma A.3 (A.6)–(A.7), (A.8)–(A.11), (A.15): modular Bernoulli measurements, clocked unanimous opposition with a decision and flag for independent identical binary votes of reliability >= .99, joint label-counter charge, conditioning on the frozen old label. The proof uses flip rates u^ell and (1-u)^ell; no such unique correct bit is assumed here. Credit these precedents, including the run-test lineage noted on p.14. The added argument uses a last passing cluster of signed offsets around a still-displayed estimate with a nonmonotone spending schedule. Neither the terminal theorem nor this witness implies the other's full risk and memory guarantee.
- Howard, Ramdas, McAuliffe and Sekhon, Time-uniform, nonparametric, nonasymptotic confidence sequences, https://arxiv.org/pdf/1810.08240v10, version stamp 23 Nov 2026, howard.pdf, af405f91fa3fde0e40e29751d012bfae916a05788b4895baf1361367c3df4133. Eq. (1) p.1; Theorem 1 p.8 and Appendix A.1 pp.25–26 (38)–(46): geometric epochs with summable crossing allocations for a sub-gamma process, increasing h with sum 1/h(k) <= 1. The proof uses monotonicity at (43) and the union at (46). Credit the spending method, not an application of that smooth boundary to the nonmonotone run allocations. No state accounting follows from it; this Bernoulli witness is not a general sub-gamma theorem.
- Hughes, Sharp S^(2/3) law for decision graphs, https://zenodo.org/records/25803644, edition dated 26 Dec 2026, sharp.pdf, ffce95c40fe55e0756e80cc259157a745630e12c3d30661a5640f798f3c9e293. Read-once independent bits, total internal nodes; Lemma 4 p.2 and Remark 5 p.3 give the variance/covariance and spread/Hölder argument behind the lower-bound control, not an all-horizon peak or reliability inequality. Comparison only; no reliance on a formal verification claim. Prior locators: research/unassigned/anytime-memory.md:25–37 and research/proofs/live-state-bound.md:13,29–37.
