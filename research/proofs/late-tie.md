# One late tie defeats the sum of endpoint variations

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-icalp).

See also [Pooled levels](pooled-levels.md) for the difference between an exponent span and occupied cells.

The construction through the last body is the nested burst in [Nested overlap](nested-overlap.md) (lines 26–34); the terminal insertion and its charge are the change. Use the definitions in that note, lines 7–16, and `research/proofs/pooled-levels.md` §§1–3. All logarithms are binary.

## Statement

Write \(N=\lfloor\log W\rfloor,\ d=\lfloor\sqrt N\rfloor,\ L=2^d\). At most \(W\) records with integer stamp \(1\le s\le A\le\min(s+L,2W+L)\) and key in \([W]\) arrive at the same tick \(A\). At each insertion prefix use the windows \((u,W+u]\) at \(W+L+u\) after arrivals, for integer \(0\le u\le W\). For true visible mass \(m\), the partial-box weight and, separately for each key cut, the fully visible straddling weight are each at most \(m/64\). Count a charged box in full. Insert points and only unite whole boxes, retaining exact mass, both coordinate extrema and an inherited actual pair; no readback. Physical unions require equal current levels, recomputed after each binary step. At rest no two boxes of the same tag pair have the same current level.

Each occupied tag pair \(p=(v,w)\) has a coarsening stamp enclosure \([a_v,b_v]\) and a coarsening key enclosure. **Hull payment:** if the actual contents of \(p\) meet both sides of a legal stamp cut, the entire pair weighs at most \(m/64\) there, irrespective of level. Distinguish accounts even with identical intervals. In the current partition let \(P(s)\) sum weights with actual stamp minimum at most \(s\), and \(Q(s)\) weights with actual maximum at least \(s\). Put \(e(0)=-1\) and \(e(t)=\lfloor\log t\rfloor\) for \(t>0\). The level of an actual stamp hull \([l,r]\) is \(2^{e(\min(P(l),Q(r)))}\). With \(Y_v\) occupied secondary accounts at \(v\), write

\[
\mathcal V=\sum_vY_v\{1+e(P(b_v))-e(P(a_v))+e(Q(a_v))-e(Q(b_v))\}.
\]

**Theorem.** For every sufficiently large \(W\) there is a finite family of common-tick, unit-run streams, even with a single key, on which every valid deterministic online controller has some resting prefix with

\[
\mathcal V\ \ge\ \min\{R-2,\ k(N-h)\}=\Omega(N^{3/2}/\log(N+2)),\qquad
r_0=\lceil\log(N+2)\rceil,\quad R=2^{3r_0},\quad k=\lfloor d/(3r_0+4)\rfloor,\quad h=1+(2k-1)3r_0.
\]

Thus the worst-case ratio to \(N\log(N+2)\) diverges, regardless of the bit allowance. The lower bound holds separately for either orientation. On this family the order of the charge is attained by a valid rule using only \(O((N+1)(k+1))\) peak bits there. This is a lower bound on the proposed accounting, **not** on physical space.

## Proof

1. **What an edge costs.** Let \(S=\sum_vY_v\) and \(H_c=\sum_{v:a_v\le c<b_v}Y_v\). For integral endpoints, telescoping gives the exact identity

\[
\mathcal V=S+\sum_c H_c\big[e(P(c+1))-e(P(c))+e(Q(c))-e(Q(c+1))\big].                 \tag{1}
\]

Each exponent difference counts every power passed, including 1 on moving from zero. If nonintegral enclosures are allowed, the \(P\) step at integer \(x\) has multiplicity \(\sum_{v:a_v<x\le b_v}Y_v\), and the \(Q\) drop just after \(x\) has multiplicity \(\sum_{v:a_v\le x<b_v}Y_v\); the pairs spanning an entire integer edge pay both corresponding differences in any case. A point enclosure costs just its base term. No maximum multiplicity is substituted.

2. **Legal histories.** Use offsets \(x=s-W\) and \(A=W+L\). For \(0\le c\le L<W\), choosing \(u=c\) exposes exactly \(x\le c\). For reflection use \(s=W+1-x,\ A=W+1,\ u=W-c\): the lower boundary is strict, so \(1-x>-c\) is exactly \(x\le c\); the upper boundary includes every such stamp. All stamps below lie in the allowed range, and all tests follow arrivals. Work in increasing \(x\); in the reflected stream actual \(P,Q\) exchange roles under this reversal, preserving levels and charge. Write \(m(c)\) for true mass through \(c\) at the prefix in question. A useful inequality valid for every reached partition is

\[
 m(c)\le P(c)\le (65/64)m(c).                                      \tag{2}
\]

Indeed all visible occurrences contribute to \(P(c)\), and any excess belongs to partial boxes. This remains true for an empty prefix of the stamp order.

Put \(M_i=R^{2(i-1)},\ B_i=2R M_i,\ T=8B_k\). Start with \(T\) copies at offset \(L\). Beginning at \(a_1=0\), stage \(i=1,\ldots,k\) uses an empty interval \([a_i,a_i+16R f_i)\), where \(f_i=(16R)^{k-i}\). Send \(B_i\) copies at \(a_i\), then \(M_i\) copies at each site in increasing \(j=0,\ldots,R-1\):

\[
 x_{ij}=a_i+(16j+2)f_i+\delta_{ij},\qquad \delta_{ij}\in\{0,1\}.
\]

Zero jitter suffices. After the stage select one \(j<R-1\), setting \(c_i=a_i+(16j+4)f_i\). If \(i<k\) put \(a_{i+1}=a_i+(16j+10)f_i\). The next interval has length \(f_i\) and is strictly between the two adjacent sites, to the right of \(c_i\). At the last stage, **append \(J=2^{N-1}\) copies at \(z=c_k+1\)**. This is strictly inside the last gap even when the left jitter is 1. Every selected gap at its stage boundary contains the final edge \([c_k,z]\) between its incident sites. Every later insertion is strictly to the right of the earlier selected cut. All copies are unit runs with key 1, so the second bill is identically zero.

The initial interval fits because \((16R)^k\le 2^d\). Each stage weighs \(3B_i/2\), and

\[
 F_i=\tfrac32\sum_{j\le i}B_j < \tfrac32 B_i/(1-R^{-2}) < (128/65) B_i.
\]

Here and below take \(W\) sufficiently large that \(k\ge1\). We have \(B_k=2^h,\ h\le1+2d\), so \(T+F_k<10B_k<2^{N-1}\). Even after the tie the length is strictly less than \(2^N\le W\). All choices of gaps give the same total length. These streams, or their prefixes, form a family specified independently of the controller.

3. **Force a crossing or pay the base term.** At the resting boundary of stage \(i\), test the \(R-1\) candidate cuts. If each physical crossing weight is below \(M_i/2\), then at each of the \(R-2\) interior sites some occurrence is in a box with that stamp alone. Otherwise the two incident crossing sets would cover all \(M_i\) copies: there is no other stamp in the cell between the two cuts. The sum of their weights is too small. These point-stamp boxes are distinct. At every body site \(x\), the front pad and (2) give \(B_i\le P(x)\le(65/64)F_i<2B_i\), and \(Q(x)\ge T\) by the tail. Thus all these boxes have the **same current level** \(B_i\). Saturation forces distinct occupied pairs, so \(\mathcal V\ge S\ge R-2\) at that boundary. This uses no relation between storage slots and bits. Finish arbitrarily within the family if a full history is wanted.

Otherwise select the leftmost cut of physical crossing weight at least \(M_i/2\). Repeat until the last stage unless the base case already applies. Determinism and online operation ensure that this selection specifies one fixed stream for the controller; a later choice cannot change an earlier resting state. No query needs to be issued mid-burst.

4. **Retain the multiplicity on the edge, even under reassignments.** For each stage \(i\) mark the occurrences then in boxes crossing \(c_i\). Their weight is at least \(M_i/2\). The minimum and maximum of every such box flank the two adjacent sites or extend farther, because the intervening gap was empty. A whole union can only decrease its minimum and increase its maximum, independently of level migration. Consequently every final box carrying even one of those marked occurrences still crosses \(c_i\) and spans \([c_k,z]\). The true mass at \(c_i\) is at most \(F_i\) even after the tie. Thus every final pair containing such a box has total weight

\[
 \operatorname{wt}(p)\le m(c_i)/64\le F_i/64<B_i/32.               \tag{3}
\]

This is where actual pair-hull payment, not merely physical safety, is used.

If fewer than \(k\) occupied pairs span the final edge, for each \(i\) some such pair contains at least \(M_i/(2k)\) of its marked weight. For \(j>i\) this lower threshold at \(j\) is at least \(R B_i/(4k)>B_i/32\). By (3) no chosen pair can serve two indices, a contradiction. Thus at least \(k\) pairs span that edge. The marked sets need not be disjoint: the pigeonhole test is separate for each stage, and compares total pair weights, never a sum over marked sets. Even post hoc enclosing labels at the final state must pass this test.

5. **The tie forces an actual jump.** At the final rest, (2) at \(c_k\) gives \(B_k\le P(c_k)<2B_k\). At \(z\) every copy of the tie is counted by its box minimum, even if absorbed into an older box, so \(2^{N-1}\le P(z)<2^N\). Therefore the single-edge exponent gain is exactly \(N-1-h\). There is no assumption that the tie stayed intact or was stored at its own stamp. The left excess bound in (2) prevents moving its mass across the edge in bulk. By (1) and the base terms of those same pairs, \(\mathcal V\ge k(1+N-1-h)=k(N-h)\). In reflection it is the \(Q\) drop between the two adjacent physical stamps. Since \(R\ge(N+2)^3\), \(k=\Theta(\sqrt N/\log(N+2))\) and \(h=O(\sqrt N)\), both branches prove the assertion. At no point was an unequal-level union requested, nor a level sequence assumed to stay fixed.

## Family control and peak audit

Use the separate chunks of `nested-overlap.md:58–60`, not the common tag. The following version also handles arbitrary mixtures of keys in \(\{1,W\}\) on this family. The lower proof itself is independent of keys: fixing any such pattern in advance still permits the adaptive choice of a stream, since only the stamp bill and saturation were used. In particular the single-key family is sufficient for a controller required to work for all fixed positive integral run sizes and partial last runs.

Use \(C=256\) consecutive chunks of \(R/C\) sites per stage, an integer for large \(W\). Give each its own enclosing stamp interval, from the first possible left site to the last possible right site, and distinct identities across stages. Give each pad, the tail and the terminal tie separate point stamp labels. Use exact key labels except on the first chunk of each stage, which may use a single key enclosure \([1,W]\). Start labels only when occupied. Only the incoming point need be relabelled, expanding to its destination; no old interval shrinks. Repeatedly unite two equal-current-level boxes of the same pair, take the two minima, the two maxima, summed mass and one child's witness, and recompute all levels by rescanning after each binary union.

For any stamp predicate, partial weight is bounded by the mass of split chunks, at most one per stage because the chunk intervals of a stage are disjoint. This bounds actual pair-hull payment as well. Independently, a key cut can charge fully visible straddlers only in the one special chunk per stage. Either charge uses at most \(B_i/(2C)\) from stage \(i\). If the stage contributes to the relevant actual bill, some body occurrence is visible. For a prefix in offset order its whole front pad is visible, for a suffix the whole tail is visible; all and none are immediate because the stamp range is shorter than \(W\). The same implication holds for a split actual pair hull. Thus for the largest contributing stage \(j\), \(m\ge B_j\), and each bill separately is bounded by \(\sum_{i\le j} B_i/(2C)<m/C\). With no contribution the bill is zero, in particular at \(m=0\). The argument applies even during a partial chunk, to any physical subdivision within pairs, before and after each merger, and while installing the tie. The choices of strict or weak cut do not split equal keys or stamps.

During a body's construction, all its actual boxes have level \(B_i\): the front pad is present, non-tail mass so far is at most \(F_i\), the tail is kept at its own stamp, and \(Q\ge T\) on the body. All boxes of an active point pair likewise agree in level since their stamp is the same. Thus each active pair leaves one box at rest. Finished pairs get no new records and do not split when their levels change. There are at most \(2(C+1)k+4\) pairs on the family. At every rest the direct charge is at most their number times \(1+2(N+1)\), hence \(O(kN)\). Without the final tie total mass is below \(10B_k\), so the same rule has charge \(O(k(1+h))=O(k(1+d))\) on all the original nested prefixes. This contrast does not follow from the maximum overlap.

Recognition checks the ordered template record by record with stage index, base, stride, site, jitter and copy counters. The first next pad specifies the child choice; the first tie record specifies the final gap. Test membership in the allowed arithmetic progression and range, not whether the gap was heavy. No run has to be buffered. If parameters, tick or input deviate, use a fresh isolated point identity for the offending record and every later record. The old pairs already have one box each; their actual bills and assigned masses do not change and denominators cannot decrease. Hence the rule remains valid on arbitrary continuations, with the small-space assurance only on the template. Before the next update there are \(O(k+1)\) slots there, the incoming point adds one and each union removes one. A constant number of list copies suffices for transfers, operands and compaction. Store only occupied identifiers, tag endpoints, extrema, weights, witness, input, clock, recognition counters, scan indices and sums; each slot or register costs \(O(N+1)\) bits. Compute parameters and levels by shifts, integer tests and rescans with a constant number of registers of this size. No level table, history tape or external scratch is needed. This proves the claimed peak, separately from the charge. No worst-case upper for all interleavings or lower on selection space follows.
