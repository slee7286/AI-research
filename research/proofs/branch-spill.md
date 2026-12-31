# Simultaneous storage or a congested earlier block

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-icalp) · keep on the registered question.

The second alternative is permitted; no unconditional strengthening, optimal upper bound or impossibility of branch-specific storage.

## Statement and model

```text
Inconclusive for unrestricted selection. The missing step is a cross-block population bound. On
    one actual sequence of repairs, losing the old keys can make the earlier traffic so large
    that even abandoning an entire later path is legal. This is a defect in a proposed
    lower-bound inference, not a violation of the frozen branch rule. I have neither an upper
    bound at the target nor a stronger unrestricted lower bound.

A partial result is a simultaneous-storage versus traffic alternative for the traversal below.
    Write N = floor(log₂ W), d = floor(√N), L = 2^d. For all sufficiently large W and every
    correct deterministic numeric machine with S peak bits, either S ≥ pgq − 1 − log₂ W =
    Ω(N^(9/4)) with the parameters below, or on some legal burst the traversal reaches a band i
    where the marker and earlier blocks alone contribute more than (20/7) B_i at the selected
    cut. In particular some earlier band has sent more than h·2^h runs on that very execution.
    This second outcome is permitted. The space bound alone does not follow. The unconditional
    Ω(N² log N) control in research/paper/icalp/comparison-burst.tex:24–63 stands.
```

## Derivation

```text
1. Control. At most W records, keys in [W], integer stamps s ≥ 1, arrivals in [s,min(s+L,2W+L)],
    arbitrary order, ties, bursts and silence. Every tick W+L through 2W+L after arrivals uses
    (t−L−W,t−L]. Exact empty, otherwise an occurring key within m/8 of any supplied rank in
    [1,m] for true mass m. One pass, deterministic, known integer 1 ≤ L ≤ 2^sqrt(log₂ W), no
    free queue, mass oracle or readback. Charge joint peak, including branch codes, pending
    data, transfers and temporary workspace. The attempted lower bound uses just the indicated
    allowed L and rank one. Prior negatives: research/proofs/canonical-band.md:23–27 needs
    equality after clipping; pooled-recourse.md:40–50 protects earlier witnesses;
    probe-replacement.md:39–55 and
    research/experiments/colt-square-counter-dependency-cut.md:210–228 charge a union only under
    a shared reserve. None is assumed here.

2. Placement. Take h the largest power of two ≤ √d/2, H = h², R = 2^H, g = floor(N/(16h)), K =
    gh, p = floor(N/2), q = H/2. Here R is the size of a whole block, not the radix in Appendix
    Q. For block a in [0,g) use one full binary tree on H levels, with band i = ah+j on depths
    jh through (j+1)h−1, 0 ≤ j < h. Put

       B_i = 2^(ceil(N/4)+3i+ah),   b_i = B_i/h.

   At A = W+L−1 send a marker of stamp and key W. Visiting v in band i sends b_i identical
    copies at A, with stamp W+aR+X(v) and key 1+((K−1−i)R+Y(v))·2^p+z_v. X counts
    root-right-left preorder from one, Y counts inorder from zero, in the whole block tree. Each
    vertex has a disjoint cell and independent 0 ≤ z_v < 2^p. Earlier bands have larger keys.
    Eventually b_i is integral, gR < L < W, KR·2^p < W and 1+gR·2^floor(N/2) < W: H ≤ d/4, log₂
    g = o(d), and 3i+ah < 4K ≤ N/4 with integer slack. This pays for even the full trees. All
    waits are legal. No record is ever removed from the input.

3. Branch choice. At each run boundary call an actual key certified if it occurs somewhere in
    every prefix with the same full state and length among single-tick histories at A starting
    with the marker and with remaining stamps in [W+1,A]. This is a proof predicate, not access
    given to the machine. An uncertified key cannot become certified under a suffix not
    repeating it: append that same actual suffix to a history missing it. Both histories remain
    legal. In particular this works when the suffix contains newly chosen branches. This uses
    occurrence, not comparisons or a word decomposition (cf. digital-occurrence.md:15–25).

   Maintain one current root-to-vertex path per block, initially empty. Select the first block
    with fewer than q certified keys on its current path, revisiting a previously rich block if
    it becomes poor. If none, stop at a joint busy boundary. In the selected block visit the
    root if empty. Otherwise repair the shallowest left turn whose key has lost certification by
    visiting its right child, discarding the lower path only. If no repair is pending, go left
    at a certified current vertex and right otherwise; at a leaf without a repair stop for
    exposure instead. Earlier right turns cannot revive. Each visit advances strictly in
    ordinary root-left-right preorder in its block, so this terminates. The departure from
    comparison-burst.tex:138–155 is that a repair can go back across a band boundary and
    regenerate later bands with fresh vertices. No counterfactual continuation is charged.

4. Simultaneous cost. If all blocks are rich, gq distinct keys are certified at one boundary,
    including any information encoded in unfinished operations. Give every vertex a payload even
    if unvisited, J = g(R−1) payloads. For a fixed length and whole state these certified keys
    each identify a distinct vertex and its payload in every generating vector of that pair.
    There is no need to transmit the adaptive path: the key identifies i and Y. If every vector
    ends rich then

       2^(pJ) ≤ W · 2^(S+1) · 2^(p(J−gq)).

   This yields the stated first alternative since g = Θ(N/h), h = Θ(N^(1/4)). It gives the
    machine arbitrary packing and zero additional charge after that boundary. Otherwise take one
    actual vector ending at a poor leaf.

5. Single continuation and rank. In that block some band i has f > h/2 uncertified path labels,
    since the H-label path has fewer than H/2 certified. Let w be the last path vertex of that
    band. Stop arrivals and play silence with rank one through t = W+L+u, u = aR+X(w). The
    window is (u,W+u]; nothing has expired. Within this block the prefix consists of the path
    through w: every visited off-path subtree is on the left of a right turn, hence later in X
    than the current leaf. Deeper path labels also miss the cut. Inorder puts the uncertified
    band labels below all its certified ones, by the shallower turn of a mixed pair. All earlier
    bands are higher. Thus exactly the bottom f b_i occurrences are excluded as candidate
    answers by noncertification (possibly other answers are excluded too). For any attempted
    such answer, replay the same silence on a same-state history missing that key. The marker
    makes every request through t legal; determinism gives the identical answer, contradicting
    occurrence. This uses a single requested cut, not a sum of switches. Even the first copy of
    a tie outside the excluded segment requires

       f b_i ≤ floor(m/8),   hence m > 4B_i.

   The band's own mass is B_i and earlier bands of this block contribute at most B_i/7 by the
    factor eight. So the marker and earlier blocks contribute more than (20/7)B_i. If each
    earlier-block band ℓ had sent at most h·2^h runs, its mass would be at most 2^h B_ℓ ≤
    B_i·8^(ℓ−i); summing and adding the marker would give at most 1+B_i/7, impossible. This
    proves the alternative.

6. First unsupported transition. To force large space I would have to preclude that second
    outcome for a small machine. The bound of fewer than 2^h B_ℓ records in an old stage in
    comparison-burst.tex:149–155 holds for one visit sequence in ONE h-level tree. It does not
    cover repeated entries under different ancestors. Charging the full 2^H possibilities
    instead does not fit the factor 2^h between blocks. Keeping the actual records, rather than
    shortening the burst or counting incompatible reopenings, is decisive. This is the first
    unsupported transition.
```

## Stress test

```text
Check the failed population step against a deterministic, deliberately large-space machine. This
    is a falsification check of the transfer, NOT a counterexample to the target or a second
    candidate. It shows why prefix accuracy alone cannot restore the missing bound, even when
    the repair choices are generated by actual state fibers.

1. Use h ≥ 512. Store stamps, indices and all keys except releases prescribed by record index at
    A. Permit a release only if for each future output tick the erased count among records
    already received in its window is ≤ one eighth of that window's current population. Check
    from stamps only. Later additions only enlarge that denominator, and subsequent releases
    retest. Keep no key-dependent residue of a release. On arbitrary streams compute true m from
    the stamps; for m>0 with D erased in the window return retained order statistic min(r,m−D).
    It has an original occurrence between that index and that index plus D, within D of r. Empty
    is exact. Full arrays, a predetermined index schedule and scratch can all be charged O(W log
    W) bits. Unreleased keys are certified. On the constructed runs a released key is not
    certified: changing its entire run's payload preserves the schedule, checks and state and
    removes the key. This argument does not require a promise that the incoming stream follows
    the schedule.

2. Generate the index schedule as follows. In block zero mark the last h/16 depths of each of
    the first 128 bands as splitting depths. Descend left initially. At depth 129h send a test
    run; release the deepest splitting ancestor whose current turn is left, if any. The next
    visit is the repair to its right child; all newly encountered vertices again start
    certified. This is binary increment on the 8h splitting turns: the suffix is regenerated,
    not restored from memory. Until the all-right splitting word there are no other releases.
    There are 2^(8h) actual test runs, each of size b_129, before leaving this enumeration. No
    early rich stop is possible since 129h+1 < q. At the last test, release nothing, then extend
    left until q keys on the path are certified; q+8h ≤ H. Block zero now stays rich. In block
    one release every arriving run on a single all-right path. No turn there can lapse. This
    completely specifies the release indices without consulting payloads.

3. Check every release by reversing the cut order. For any prefix of the block-zero stamps, pair
    each visible released vertex with the distinct test run that triggered its release. Where
    the test is visible, the deleted weight is at most 1/64 of its weight, since its band is at
    most 127. Where the test is beyond the cut, the cut lies inside the vertex's subtree in
    right-first preorder. Such vertices form a chain, all ancestors of the last included tree
    position, even if that position was not visited. In each affected band there are at most
    h/16 of them, preceded by at least 15h/16 distinct visited nonsplitting ancestors of the
    same weight. Thus their total is at most 1/15 of visible mass. This argument works after
    each release, not just after the burst.

   At a cut containing any block-one arrival, all block-zero tests are present. Their mass T =
    2^(8h)b_129 satisfies T/B_(2h−1) = 2^(h+390)/h. The entire second path has mass <
    (8/7)B_(2h−1) < T/32. Thus even counting all three allowances gives 1/64+1/15+1/32 = 109/960
    < 1/8. All tree stamps exceed W so none expires through 2W+L. Losing the marker at the very
    end is harmless; these bounds did not use it. The prescribed releases really pass.

4. Concrete replay: after the first released run in block one, vary just that run's payload. The
    states coincide. Append the very same remaining right-path runs, then silence, requesting
    rank one through offset R+H (the rightmost descent has X=H). All second-block runs are now
    uncertified, yet a retained earlier-block key is legal. The earlier mass was actually sent.
    The check defeats an unconditional small-spill inference from path certification and rank,
    not one that also exploits a small whole-state bound: this machine retains many off-path
    keys.
```

## Credit and scope

CKMS, PODS 2006 §1.1 Defs 1–3 and §4.1 Thm 3: rank bracketing and node accounting, not a completed-cut occurrence bit bound. Cormode and Veselý 1905.03838v3 Def 2.1 and Thm 2.2 restrict to comparisons; our state may use numeric keys.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
