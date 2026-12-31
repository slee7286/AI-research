# Completed event-time ranks · ICALP Track A

**Track A draft; one export checked.** The [anonymous source](track-a.tex) is unchanged. A [distinct scalable-font export](layout-audit.md) puts the title and abstract alone on p. 1, merits and both cumulative-count transfers on pp. 2–3, references on p. 4 and the full peak-space proof on pp. 5–9. The [first build](../../experiments/square-italic-embedding-invariance.md#review-icalp) remains a failed control. The new PDF is for review, not release.

**Admission budget.** In [P.2's first-excess argument](../../proofs/admission-budget.md), charge the original position in the current call, not a rank in a child that resets. Even the last disappearing cover accounts for every preceding tie. The pre-deletion estimate and stable bound serve different purposes. Retain pp. 5–7 unchanged.

**Tied expiration.** The [P.4 carry proof](../../proofs/tied-carries.md) counts positions, not distinct end stamps. When the oldest survivor has size $C>1$, even a cascade at a single stamp leaves at least $32(C-1)$ newer live units. The positional proof also runs backwards through creation, without assuming current bucket boundaries survived. This retains the ordered factor on p. 9, not a check of the split between open and closed periods.

**Nested bank reuse.** The [printed-proof trace](../../proofs/nested-flush.md) separates a full 65-scale tail batch from a one-item batch in the preceding full-width group. Finish the recursive insertion, read every old-coordinate difference and only then retire the owner. A waiting sibling outside that subtree must survive. This checks the peak charge, not update time or a larger delay range.

**Which side counts each occurrence?** Write $e$ for the end of the period containing stamp $s$. Within the output ticks the occurrence belongs to the unfinished target on $[s+L,e+L)$ and the closed target on $[e+L,s+W+L)$. Arrivals at closure are included before the forward contribution becomes zero. The [reverse cut check](../../proofs/window-membership.md) recovers the same partition even when $L=D$, ties expire on silence or the horizon leaves the final period open. This checks the targets in P.4, not the accuracy of a synthetic unit at an individual stamp.

## When a delay costs no extra order of space

Consider a deterministic one-pass algorithm for at most $N$ records over $U$ ordered keys. An event at integer time $s$ arrives between $s$ and $s+L$, within a horizon $T$. At every tick $t$ from $W+L$ to $T$, after all arrivals, a supplied threshold asks for the number of keys at or below it in $(t-L-W,t-L]$. Count ties separately. The allowed error is $\varepsilon$ times the population **of this window**. The external clock advances without records. There is no bound on the number at a timestamp.

**Baseline, not a contribution.** Fix $U$ and $c>1$. For $W\le N\le W^c$, $2W+L\le T\le W^c$, $4<1/\varepsilon\le\sqrt W$, $0\le L<W$ and $L=O(\varepsilon^{-1}\log W)$, the optimal worst-case working space, including pending events, is $\Theta(\varepsilon^{-1}\log^2 W)$ bits. In particular a positive delay in this range does not change the order compared with ordered input.

The key is to separate delay in **ticks** from delay in **records**. All records could be early at once. But only the counts by key at each pending timestamp must be released to an ordered counting algorithm. Conversely, asking for the largest key reveals the window population. The binary counting lower bound still applies if ones become delayed records and zeros become silence. Making zeros into other keys would change the denominator.

[Proof and literature comparison, §§2–4](../../proofs/watermark-rank.md): a specialization of Datar, Gionis, Indyk and Motwani's counting arguments, with explicit expiration, singleton and bit accounting. Written, not formally verified. The result concerns forward ranks, not selection at a supplied quantile. It does not follow by substituting a current observation window for a completed window.

## What would justify continuing?

At $U=2$, $N=W$, $T=2W+L$, $\varepsilon=1/8$, take $L=\lceil\log W\log\log W\rceil$ for large $W$. The [ordered lower bound and exact pending upper bound](../../experiments/watermark-rank-priority.md) leave a factor $O(\log\log W)$. Reflecting the time axis lets the splitting trees in Busch and Tirthapura's presentation (slides 19–38) address the completed right endpoint. But even for periods of length comparable to the delay, the [exact retained counts](../../proofs/reflected-counts.md) at all dyadic thresholds can encode $\Omega(\log^2 W\log\log W)$ bits on legal bursts. This rules out lossless compression of that state to the target space, not a smaller state sufficient for the answers. The comparison here is with the presentation only. The [STACS author manuscript](../../experiments/square-abstract-bidirectional-equivalence.md#review-icalp) refers to a separate 2006 technical report; direct implication from the paper remains unresolved.

### Beyond exact pending counts

**Upper bound for this regime.** With binary logarithms and known delay as above, deterministic $O(\log^2 W)$ working bits suffice, including pending records and temporary storage. The error is at most $65/1024$ times the window population. This removes the extra asymptotic factor for this regime without compressing the exact state.

For each key, keep prefix summaries of a short period in both time orders. Instead of estimating the mass of every small subrange accurately, freeze the common partition of a group of count scales while a batch arrives. Use one recursive summary for the batch. Adjacent differences of its cumulative estimates telescope at every old partition boundary. A cut inside a leaf loses at most that leaf's lifetime allocation before the next split. Permanent removal of sufficiently large prefixes from consideration at a scale bounds how many batches can charge rounding error, even under late bursts.

Use the forward order for the unfinished right edge, and the reverse order to feed ordered buckets at period closure. [Construction, induction and peak-bit accounting](../../proofs/batched-prefix.md) · [audit](../../experiments/square-theorem-standalone-audit.md#review-icalp). The constants are enormous. No practical speed, general delay frontier or priority claim; compare deterministic relative-rank precedents before promoting the result.

### Any fixed polylogarithmic delay

For each fixed $c\ge 2$, the same peak bit and error bounds hold for all sufficiently large $W$ and every known integer $1\le L\le\lfloor(\log_2 W)^c\rfloor$, still with two keys, at most $W$ records, and $T=2W+L$. In fact the error is at most $65/1024$ of the true qualifying count. Keeping even a clipped counter at every position would exceed this space for some of these delays. Instead retain the smallest positions with multiplicity, use direct unit updates at the intermediate count scales, and batch only the larger ones. At the transition the preceding scale has certified a large enough true prefix to absorb the next scale's additive error. Only the root needs to change. [Proof and peak accounting](../../proofs/polylog-delay.md). The earlier exact-state obstruction remains specific to that state.

**Peak during nested flushes.** Each count-scale group keeps a separate child even while dormant. A full parent waits for the last insertion to finish in the child, scans child replies at the old boundaries, and saves the rounded running maxima. All scales read differences in that same vector before the old coordinates are retired. Splitting, deletion and reconstruction need copies of the local lists, never a second copy of the subtree. Charging every group's scratch at once still costs only quadratic logarithmic bits: the [block induction and last-read schedule](../../proofs/nested-flush-space.md) include short final groups, duplicate endpoints, both time orientations and both live periods. Full words per packed entry or retaining an entire burst would not follow from this accounting.

**Relative rank versus bits.** Cormode, Korn, Muthukrishnan and Srivastava already give the required rank accuracy [PODS 2006, Lemma 1 and Theorems 2–3](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/bq-pods.pdf). Strict rank at the successor includes every tie; use the total at the last position. The guarantee preserves zero. With fixed accuracy and $m$ positions their integer bound counts $O(\log(2m)(\log W+\log(2m)))$ nodes. Charging logarithmic bits per count gives $O_c(\log^2 W\log\log W)$ bits, not our claimed quadratic logarithmic certificate. Even a lossless code for all the field vectors permitted by their invariants faces the extra factor. This is **not** a lower bound for reachable states or for approximate answers. [Bit accounting and scope](../../proofs/biased-rank-accounting.md).

### Beyond every fixed power of the logarithm

**Theorem.** For two keys, at most $W$ records, $T=2W+L$ and all sufficiently large $W$, the same deterministic one-pass guarantee holds uniformly for every known integer
$$
 1\le L\le 2^{\lfloor(\log_2 W)^{1/5}\rfloor}.
$$
At each completed tick the absolute error is at most $65/1024$ times the true qualifying count, including exact zero. Peak working storage is $O(\log^2 W)$ **bits**, including pending records, dormant children and simultaneous scratch. This is an asymptotic space bound, not a practical running-time bound.

**Why the exponent changes.** Write $N=\lceil\log_2 W\rceil$, $d=\lceil\log_2 L\rceil$. At a nonterminal root, $O(N)$ scales each need only $O(d^3)$ live entries with $O(d^2)$ bits per field; never allocate a word per field. The resulting $O(Nd^5)$ fits. A child needs only the distinct ends of the old leaves in at most $d^2$ scales. With $p=\lceil\log_2 d\rceil$, $3\cdot2^{5p}$ ends fit a $6p$-bit rank universe. This replaces $8p$ **only** on the first descent. The $O(N/d^2)$ first children together pay $O(Nd^4\log d)$ bits for their nonterminal clipped counters. Smaller calls retain the old recursion. Keeping the old universe and charging every first child a full clipped table would not give this estimate.

The [proof](../../proofs/packed-root.md) counts all simultaneous residents, preserves old ranks until the last difference is read and checks the handoff from unit increments to rounded batches. It inherits the ordered counting method; it neither proves an optimal delay threshold nor settles priority against the unresolved asynchronous report.

The [contribution section](contribution.md) pairs this theorem with that proof as Appendix P. The old **rank** is an address, not an admission account; the latter follows a fixed original position across all resets. A call-path space bound would miss the live siblings. Keep the appendix with the section, including its singleton-tail and clipped-table charges.
