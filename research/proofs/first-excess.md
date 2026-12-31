# First excess need not pay for certified keys

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-icalp). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra built the thinning counterexample and checked the crossing arithmetic. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

The per-execution implication is false, even counting the marker and every visited off-path subtree. There is one deterministic numeric strategy, correct on every legal input, such that for all sufficiently large W at the specified delay and **every** assignment of the traversal payloads, first excess occurs in block zero, band 128. Up to and including that boundary the number of distinct certified keys is at most

\[
  1+8h+256(129h+1)(h+1)=O(h^2)=o(gq).
\]

Thus no universal positive constant times gq works somewhere through first excess on every such execution. This meets the registered negative criterion. It does **not** refute a worst-case Ω(pgq) space bound. The machine deliberately pays for large arrays and exact fallback. The unconditional numeric Ω(N² log N) result in Appendix Q is unchanged.

## Derivation

Model: at most W records with keys in [W], integer stamps s ≥ 1 and arrivals in [s,min(s+L,2W+L)]. Query after arrivals at each tick W+L through 2W+L on (t−L−W,t−L]. One pass, all scratch charged, no readback; the rank requirement is in step 6.

1. **Pin the exposure experiment.** Use `research/proofs/branch-spill.md:29–85`, not the separate h-level trees in `research/paper/icalp/comparison-burst.tex:123–155`. Let N=⌊log₂ W⌋, d=⌊√N⌋, L=2^d, h the largest power of two ≤√d/2, H=h², R=2^H, g=⌊N/(16h)⌋, K=gh, p=⌊N/2⌋, q=H/2. In block a=0,…,g−1 use H levels, root depth zero. At depths jh,…,(j+1)h−1 the band is i=ah+j, with B_i=2^(⌈N/4⌉+3i+ah), b_i=B_i/h. At A=W+L−1 send the marker (stamp W, key W), then for each visit to v send b_i identical copies with

   \[
   s=W+aR+X(v),\qquad x=1+((K-1-i)R+Y(v))2^p+z_v,\quad 0\le z_v<2^p.
   \]

   X is one-based root-right-left preorder, Y zero-based inorder, both on the whole block. Cells are disjoint and below W. Indeed H≤d/4, log₂ g=o(d), 3i+ah<4K≤N/4 with integer slack, so eventually b_i is integral, gR<L<W, KR·2^p<W and even 1+gR·2^⌊N/2⌋<W. Every tree stamp lies in [W+1,A], all waits are legal. This is one real burst; erased payloads never subtract records from it.

   At a run boundary intersect key sets over **all** marker-first histories at A with other stamps in [W+1,A], the same full state and the same record length. Membership is certification. Do not require alternative histories to follow the adversary. An absence witness persists under any common fitting suffix missing the key. This is the common-continuation principle of `research/proofs/digital-occurrence.md:15–25`, here with the broader branch-spill fibers. Select the first block with fewer than q certified keys on its current path. Visit the root if empty; otherwise repair the shallowest lapsed left turn by visiting its right child and dropping only the lower path. Without a repair, descend left at a certified vertex and right otherwise, stopping for exposure at a leaf. Stop jointly if all blocks are rich. Count runs by band over the entire input, not the path.

2. **Why erasing the abandoned path wholesale fails.** Use the splitting pattern below. The first repair turns right at depth 128h−1 after the first test at depth 129h. Immediately after visiting that right child, expose the cut through the old test, at tick W+L+X(test). It includes the new child too. The old left suffix consists of band 128 and the test. Inorder puts all its band-128 keys below the right child; the test is smaller still. These are the bottom B_128+b_129 occurrences. The mass is 1+Σ_{i=0}^{128}B_i+b_129+b_128. In units b_128 the bottom segment is h+8 and the mass is at most 1+8h/7+8+1. The segment exceeds m/8. If only current-path keys and the marker were certified, rank one on silence would be impossible: for any attempted old key an equal-state, equal-length history missing it admits the very same requests by the marker. A viable repair must keep some off-path answers. The previous large machine (`branch-spill.md:122–174`) kept too many to settle this question.

3. **A stream recognizer, not a promise or an oracle.** For h≥512 and the displayed delay and legal geometry, generate the following payload-independent template by counters and tree positions. Otherwise store everything exactly. The template describes the old stress-test repairs (`branch-spill.md:140–150`); the new part is how to forget most nonsplitting keys too.

   In block zero mark the last h/16 depths in each band 0,…,127 as splitting depths. There are 8h. Descend initially left through the test vertex at depth 129h. At completion of a test release the key at the deepest splitting ancestor currently turned left, if any. The next visit is its right child; descend left on the fresh suffix to the next test. Equivalently enumerate all 8h-bit words in increasing order, left=0, most significant first, regenerating only below the flipped zero. At the all-ones test release nothing. Extend left to a path of q+8h vertices. Then take one all-right path of H vertices in block one, releasing each block-one key upon run completion. End the template there. No other block is put into the template.

   Start matching only with no earlier records and the specified marker at A. Check arrival tick, stamp, cell, number of copies and equality within each run; the first key in a cell may have **any** payload. Commit only complete matching runs. Until completion buffer the partial run exactly. On any mismatch, end of burst or end of template, freeze the matching completed part and treat every remaining record, including a partial run and the mismatching record, exactly. Never restart matching. If the marker does not match, use exact storage throughout. In particular an arbitrary continuation need not resemble a tree. All compression decisions on a match depend on positions, not payloads. Use a fixed-layout array with stamps, multiplicities, indices, holding flags and the held values; clear released values, previous comparison operands and all scratch carrying payload information before the next boundary. The template can itself be tabulated, with positions and cells but no payloads. Its size is at most the full legal trees above. Charge the table, control, input buffer, all records' metadata, exact fallback, output workspace and sorting copies together: O(W log W) bits, with no update-time claim. No output readback or free pending queue.

4. **Thin each nonsplitting depth online.** During the enumeration, separately at each nonsplitting depth in block zero number completed visits k=1,2,… in arrival order. At count n keep exactly the keys satisfying

   \[
                  n-k < 256\,2^{\nu_2(k)},
   \]

   where ν₂ is the exponent of two dividing k. The newest always qualifies; a discarded key never has to be restored. Keep unreleased splitting keys exactly. Keep the marker and the final extension after the all-ones test exactly. Freeze the thinning lists when the enumeration ends. Retaining one value of a run represents all its identical copies. Beyond the explicit releases and thinning, nothing is forgotten.

   At a fixed depth the visited vertices are incomparable. Arrival visits increase in ordinary root-left-right preorder, so their Y and keys strictly increase and X strictly decreases. For every output tick t=W+L+u, 0≤u≤W, the window is (u,W+u]. No tree record expires, so the visible part of each list is a **suffix** of length l, determined without payloads. For l>0 take the least j≥0 with 256·2^j≥l. Every multiple of 2^j in the suffix is kept, since its age is at most l−1. If j=0 no gap exists; otherwise any consecutive gap of missing keys has length at most 2^j−1<l/128. This includes the oldest end. Replace each missing run for this query by the next held run's key in its own list, moving upwards in key order. That run is visible, since the newest is kept. This is a choice of occurring answers, not a modification of the input.

   At any threshold, strict or weak, only one gap per list can cross it: runs before a held key on the lower side cannot cross. With equal weight b_i at a depth, the total crossing mass G at any threshold is at most the sum of l b_i/128 over the lists, hence ≤m/128. This remains true after merging arbitrary additional exact keys, including ties inside the cells. It does not charge a union over requested ranks.

5. **Pay the genuine deletions at every possible freeze.** Let D count visible occurrences of released splitting and block-one keys, not the thinned runs represented in step 4. For every visible released split vertex pair it with the distinct completed test that released it. If the test is visible, the split weight is at most b_129/64 because its band is at most 127. These charges total at most m/64. If the test is invisible, the cut in X lies between the vertex and its descendant test. Subtrees are intervals in X, so all such vertices are ancestors (possibly including the endpoint) of the last tree position through the cut, even if that position was never visited. In each affected band there are at most h/16 of them, backed by at least 15h/16 visible nonsplitting ancestors of the same weight. These backing records are distinct across bands and count in true mass regardless of thinning. This costs at most m/15. The argument uses only pairs already made; it works right after a release, before the repair, and for a permanently interrupted enumeration.

   Whenever any released block-one run is visible, every block-zero test is visible. Their actual mass T₀=2^(8h)b_129 satisfies T₀/B_(2h−1)=2^(h+390)/h. Even the entire second path weighs less than (8/7)B_(2h−1)<T₀/32. Thus D≤(1/64+1/15+1/32)m=109m/960. No estimate relies on the marker, which expires at u=W. Exact extra arrivals cannot shrink the mass at a fixed tick. These bounds need no small-spill premise.

6. **All-stream decoder.** Every tick after arrivals from W+L through 2W+L, compute true m by stamps, including all the missing payloads; return exact empty at zero. Otherwise form the weighted list of step 4, omit the D released occurrences, and include all other visible keys exactly. The resulting mass m−D is positive. For any supplied rank 1≤r≤m return the key y at list rank k=min(r,m−D). It occurs in the true window. Write F and U for true and list counts. Moving upward and omitting records give

   \[
     F(<y)\le U(<y)+D+m/128\le k-1+D+m/128,\qquad
     F(\le y)\ge U(\le y)\ge k.
   \]

   The true occurrence interval [1+F(<y),F(≤y)] therefore comes within D+m/128≤233m/1920<m/8 of r, since r−k≤D. Integer ranks, ties and r=m are covered. This proves correctness even on streams that depart from the template after information has already been lost. It does not assume knowledge of m from outside the state.

7. **Check the actual fibers and force the traversal.** On every template run boundary each held value is certified: a valid occupied slot in this state witnesses an actual input key, including on any other history reaching it. For each unheld visited key change the payload of that entire run within its cell, leaving everything else identical. The length, checks, indices, retained values, pending work and full cleared state agree. No other run or marker supplies the old value. This is an absence witness in the required fiber; in fact all unheld payloads can be varied independently. There is no need to infer noncertification merely from low storage or an array flag.

   A current nonsplitting path vertex is the most recent visit at its depth; a later visit there would have removed it from the path. Thinning cannot lapse such a turn. At a test with a remaining left split, exactly the designated left turn lapses. All deeper splitting turns are already right, so no unreleased splitting key is stranded off path when repairing. Previously right turns stay uncertified. The shallowest-lapse rule thus implements exactly binary increment, with genuinely new descendants. Until enumeration finishes, path length ≤129h+1<q, so no other block intervenes. At the final extension all 8h right splits lack keys, and q+8h≤H; precisely q path keys are certified at its end. Block zero stays rich. Each block-one vertex is uncertified at once, giving exactly the prescribed right path to a poor leaf and no visit to later blocks. Silence and legal requests may follow. The machine does not stop the input at first excess.

8. **Locate first excess and count globally.** Number words starting at zero. Each word contributes h fresh band-128 runs and one band-129 test, since every flip is above band 128. Through the first 2^h words band 128 has exactly h·2^h runs. Transitions into odd words flip only the last split at depth 128h−1 and touch no earlier band. Through entry into word number 2^h, each earlier band therefore has at most h(1+2^(h−1))<h·2^h runs including the initial descent. There are only 2^h tests before its first band-128 visit. Thus τ is precisely that visit, the first run of band 128 in word number 2^h. The word exists well before the enumeration ends.

   At every boundary through τ, each nonsplitting depth has n≤2^h+1 visits. For valuation j, retained indices are multiples of 2^j in the last 256·2^j indices, hence at most 256. There are at most h+1 valuations, at most 129h+1 such depths, and at most 8h unreleased splitting keys by step 7. Add one marker. This counts **all** stored representatives from all abandoned subtrees; other blocks have not started. Even inside a partial run at most one additional actual key appears. Since N≥16h⁴, g≥h³ and gq≥h⁵/2, the claimed ratio tends to zero. An arbitrary positive universal constant fails.

## Independent check

The minimality claim being rejected is universal per execution. If, instead, each payload vector in the traversal admitted some boundary fixing b distinct nonmarker keys, choose one per vector. With J = g(R−1) possible cells including unvisited ones, a fixed length and complete state permits at most 2^{p(J−b)} vectors: the intersection fixes keys, each revealing its cell and payload. There are at most W positive lengths and fewer than 2^{S+1} bit strings up to peak S. Hence S ≥ pb−1−log₂ W. It is the premise at first excess, not this counting argument, that fails. A huge exact fallback neither proves a tight upper bound nor licenses summing certificates from different states.

I split deleted ancestors by whether their matched test has entered. Invisible tests leave one cut path with at least fifteen backing positions per lost one in each affected band. Visible tests charge at most 1/64 and the second block at most 1/32. Including thinning gives 233/1920 below 1/8 even without marker mass. Mismatches preserve that budget. At alternating increments the last split alone flips, so earlier bands cannot reach excess before the first band-128 run of word 2^h. A new payload in any erased cell preserves every comparison outcome and cleared field at that boundary. Counting all depth lists still gives order h².

## Attribution and limits

Cormode and Veselý 1905.03838v3 Def 2.1 and Thm 2.2 restrict comparisons and stored items. Cormode et al. PODS 2006 biased quantiles §§1.1, 3 and Thm 3 use rank brackets, not this occurrence certificate. The previous branch-spill.md template kept too many abandoned keys.

The exact fallback can cost order W log W bits. This does not give a matching numeric upper or contradict an existential worst-case bound. Keep Appendix Q unchanged. Reopen the implication only for a failure of the all-stream decoder or fibers, or a genuinely different quantifier or space restriction.
