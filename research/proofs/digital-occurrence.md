# Occurrence costs more than rank information

[Decision and independent check](../experiments/square-anonymous-print-equivalence.md#review-icalp) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, checks and drafting. The AI integrator independently reconstructed the argument and edited this record. Not human or formal verification. No priority claim.

No. For every sufficiently large integer W, set N = floor(log₂ W), d = floor(√N) and give the machine L = 2^d. Every correct deterministic one-pass algorithm needs Ω(N² log₂ N) worst-case peak bits, even with arbitrary operations on the integer keys and arbitrary joint bit states. This one legal choice of L rules out a uniform O(log² W) construction over the requested range. It does not give the same lower bound at every smaller delay.

The input has at most W records, integer stamps s ≥ 1, arrivals in [s,min(s+L,2W+L)], and keys in [W]. Queries follow all arrivals at each tick W+L through 2W+L, including silence, for (t−L−W,t−L]. Empty must be exact; otherwise an occurring key must have some occurrence rank within m/8 of the supplied integer rank in [1,m] for the true population m. Only rank one on nonempty windows is needed. No mass oracle, free queue, output readback or uncharged scratch. The bound already holds at boundaries inside a single pre-query burst. Written argument, not formal or external verification. No novelty claim.

Full construction: [Appendix Q, numeric proposition](../paper/icalp/comparison-burst.tex). The earlier comparison result has a different range and a different exponent. Here the clock, key alphabet and state model matter, not a ban on arithmetic.

## 1. Burst

Put M = 2^h with h = floor(log₂(d/2)), k = floor(N/8), R = 2^M, p = floor(N/2). Interleave k groups in M rounds. A group-i label is a run of 16^i identical copies, with a separate p-bit payload in a disjoint numeric cell. For coordinates x,y in {1,…,R−1}, payload z, use stamp W+iR+x and key 1+((k−1−i)R+y)2^p+z, i from 0 to k−1. All arrivals are at W+L−1. Since M≤d/2, eventually kR<L, kR2^p≤W and M(16^k−1)/15<W. Group order increases in time and decreases in key. Each group's two coordinate orders can be built online: bisect integer gaps in (0,R), independently on each axis. The total geometry description costs at most 2kM² bits, even if every choice depends on the input.

## 2. State fibers

At a round boundary, hold the coordinates of all labels so far fixed. Among ALL payload assignments to those labels reaching this same machine state, call a label fixed if its payload is constant. If not fixed, two such prefixes differing there can be followed by precisely the same actual suffix. They stay in the same later state with the same later geometry. Hence fixation cannot reappear for that label. This is a consequence of determinism and legal continuations, not of how values are addressed. Do not restrict the fiber to prefixes the adversary itself would generate.

## 3. Two axes

Recursively produce in every dyadic block v of rounds a lower-left rectangle containing H_v labels but no fixed one from v at its end. Require also that no label of v be strictly northeast of its corner. Insert the right block into the two gaps immediately above the left corner. The combined corner gives H_v ≥ H_left + H_right. If no left label is fixed at the end, the two one-coordinate cuts of the left block cover it and each excludes the entire right block. Taking the better of these or the combined cut gives H_v ≥ |v|/4 in this case. These are cuts in one actual stream, not two orders assumed indistinguishable to an integer algorithm.

## 4. A rank-one query

Expose the root's time cut on silence. The H root labels in its rectangle give exactly the bottom H·16^i occurrences. Every common occurring answer must be from a fixed cell. The first rank outside is H·16^i+1, whereas the population is at most (16/15)M·16^i. Thus H ≤ 2M/15, including duplicate runs. If H=0 the bound is automatic. No expiration is possible yet, so lazy expiration cannot help.

## 5. A shared boundary

At each internal depth at least 7M/15 rounds by length are in nodes with a left label fixed at the node end. It was fixed at every boundary in that node's right half. Nested simultaneous charges have disjoint left halves; different groups have disjoint labels. Averaging over the same M boundaries forces at least (7/30)kh fixed labels somewhere on every payload input.

## 6. Encoding

Count all 2^(pkM) payload vectors. A busy boundary, prefix geometry and state describe a class of size at most 2^{p(kM−(7/30)kh)}. Allowing variable-length states gives S ≥ (7/30)pkh − 2kM² − h − 1 bits. The subtracted geometry cost is O(N²) and the positive term is Ω(N² log N). This pays even for adaptive address choices. It is not a product of separate worst-case memory estimates.
