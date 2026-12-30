# Completed ranks beyond fixed powers of the logarithm

[Manuscript](../paper/icalp/README.md) · [Decision and independent checks](../experiments/square-edition-attribution-crosswalk.md#review-icalp) · Written proof, level 2. All logarithms are binary. We use the two orders and the ordered counting core of [batched prefixes](batched-prefix.md), the small-count rule of [the polylogarithmic construction](polylog-delay.md), and the last-read convention of [the nested storage audit](nested-flush-space.md). We reduce the first recursive universe and charge space according to the number of fields and their actual widths. The ordered counter is inherited; see [counting credit](watermark-rank.md) and [why a node bound alone is insufficient](biased-rank-accounting.md). In particular, **one logarithmic block per first child is not our estimate**.

**Theorem.** For all sufficiently large integers $W$ and every known integer
$$
  1\le L\le 2^{\lfloor(\log W)^{1/5}\rfloor},
$$
there is a deterministic one-pass algorithm with peak working storage $O(\log^2 W)$ bits, with absolute constants. There are at most $W$ records, with keys in $\{1,2\}$ and integer stamps and arrival ticks $1\le s\le a\le\min(s+L,2W+L)$. Ties, order within a tick and silence are unrestricted. After arrivals at every external tick $W+L\le t\le 2W+L$, let $b=t-L$. For any supplied threshold, let $Q$ count qualifying keys (at most that threshold) in $(b-W,b]$ and $M$ count the whole window. The returned integer satisfies
$$
  |\widehat Q-Q|\le (65/1024)Q\le(65/1024)M.
$$
No population oracle, output readback or running-time guarantee is assumed.

Put $N=\lceil\log W\rceil$, $d=\lceil\log L\rceil$ and $D=2^d$. Then $d^5\le\log W\le N$ and $L\le D<W$ for sufficiently large $W$, including $D=1$ for $L=1$. The algorithm need not evaluate a real fifth root. The upper limit eventually exceeds $(\log W)^c$ for every fixed $c>0$, since with $z=\log W$ we have $z^{1/5}-1-c\log z\to\infty$.

## 1. Prefix calls and destinations

A call $(r,n,f)$ receives up to $2^n$ units in arbitrary order on $[1,m]$, $m=2^r$, with $0\le f\le n$. For the true prefix $P(x)$ it returns a nonnegative integer with error at most $\delta\max(2^f,P(x))$, with $\delta<1/32$; at zero cut it returns zero. The period root is $(d,N,0)$. A call with $r\le128$ uses exact counters, so $\delta=0$. In every call, zero counts are allowed and prefix zero has a separate sentinel. Otherwise put $p=\lceil\log r\rceil$, $G=2^{3p}$, and set the child dimension
$$
 e=6p\quad\text{at the root},\qquad e=8p\quad\text{elsewhere}.
$$
Here $3p<r$, $r^3\le G<8r^3$, $48\le e\le r/2$ and $e^2\le32r$. Indeed at $p=8$ one has $8p\le2^{p-2}$ and $(8p)^2\le32\cdot 2^{p-1}$; both right sides double on increasing $p$ while the left sides grow by less. Use $r>2^{p-1}$.

At a nonroot nonterminal call maintain each position count clipped at $m$, omitting zeros. If their prefix sum is below $m$, it is exact; otherwise $P(x)\ge m$. If $n<r$ every answer is exact. Instead, at a nonterminal root store the $G$ smallest positions **with multiplicity**, or all if fewer, in sorted runs. Insert, then evict one largest on overflow. This keeps exactly $\min(G,P(x))$ through every cut, even at ties. Return it if below $G$. These tests affect queries only.

A scale $B=2^i$ has live prefix $[1,r_B]$, initially the whole universe, partitioned into dyadic leaves, initially one. Each active count represents mass at the right endpoint. Keep frozen masses at old endpoints separately, even at repeated ends. Write $E_B(x)$ for their sum together with active masses through a live cut $x$. After an addition, split every nonsingleton leaf with mass at least $\tau=B/G$ into halves with zero counters, freezing its former mass where it was. Next, in the new partition, remove the first leaf whose right end has cumulative mass at least $2B$ and the entire suffix from that leaf, deleting all their masses. If there is no such leaf retain everything. Frontiers never advance. At the root only, run the scales $G,2G,\ldots,m/2$ by direct unit increments in the containing leaf if live. Their nonsingletons accumulate at most $\tau$ each over their lifetimes. Thresholds are integral.

In **all** nonterminal calls, group the large exponents $\max(f,r),\ldots,n$ in increasing chunks of $r^2$ (possibly a shorter last chunk or no group). Every group sees every input, independently of every other group and the exact tests. For a group $[a,h]$ of length $g$, write
$$
 A=2^a,\ H=2^h,\ k=a-r,\ K=2^k=A/m,\ u=\max(0,k-2r-(h-a)),\ q=2^u.
$$
Its sole child $(e,k,u)$ has $0\le u\le k$ and exponent range
$$
 R'=k-u+1=\min(k+1,g+2r).
$$
Keep the partitions fixed for a batch. Sort the distinct live leaf ends across these scales. Each position through the last end maps to the rank of the first end at least that position; reject later positions, and reject all if no ends remain. Insert each admitted rank into the child; pad its unused right positions with zeros.

**Capacity.** In stable state the live mass is below $2B$, hence fewer than $2G$ frozen entries survive. Restrict the binary split tree to paths leading to live leaves. Any split vertex on these paths whose frozen end was removed straddles the one frontier, at most one per nonsingleton depth. Thus there are at most $C_r=1+2G+r\le3G$ live leaves, also valid when empty. A frozen endpoint still live is an active partition boundary, since refinements preserve such boundaries. The sorted union needs at most
$$
  g C_r\le 3\cdot 2^{5p}\le 2^{6p}\le2^e
$$
positive ranks. The zero sentinel is local, not a child item. Temporary post-split lists never address the child.

On the $K$th admission in this batch, finish the child insertion including its flushes. Query the stable child at each old rank in order, clip to $[0,K]$, take running maxima, then round down to multiples of $q$, obtaining $Y(z)$ at the corresponding old ends and $Y(0)=0$. For every old leaf $[l,v]$ at every scale in the group add $Y(v)-Y(l-1)$. These use old boundaries only: $l-1$ is zero or the preceding right end in that scale. The increments are nonnegative and telescope to $Y$ at that scale's old ends. Apply the split and deletion rule. Reset this child only after the last old-coordinate use. A nonsingleton receives less than $\tau+K$ over its entire life: the last addition is at most $K$ and a previous total at least $\tau$ would already have split it. The group begins a new batch with the new map and zero admissions. Queries never flush a partial batch, even at closure. If the exact test did not return, use $E_B(x)$ at the smallest live scale across the applicable lists.

## 2. Accuracy, deletion and the switch of scales

Induct on dimension. Let $\eta$ be the child's error coefficient. At an old end $z$ of a full batch let $C(z)$ be its true cumulative count. Clipping preserves the bound, as do running maxima: both envelopes $v\pm\eta\max(q,v)$ are nondecreasing in $v$. Consequently
$$
 (1-\eta)C(z)-\rho\le Y(z)\le(1+\eta)C(z)+\rho,
 \qquad \rho=\begin{cases}0&q=1,\\2q&q>1.\end{cases}
$$
For $q=1$ a true zero forces integer zero and other counts exceed or equal the floor. Otherwise rounding costs less than $q$ in addition to the floor error. Work through the hypothetical first $4mH$ admissions of this group, or all if fewer. For $J$ completed batches, $J\rho\le 8A/m$: when $q>1$, use $q=KA/(m^2H)$ and $J\le4mH/K$.

Fix a still-live cut $x$, including just before deletion. In each historical full batch take the predecessor and successor ends about $x$ **in that scale's old partition**, allowing equality and predecessor zero. No mass at or before $x$ has been erased. Thus predecessor estimates sum exactly to $E_B(x)$, and predecessor truths sum to at most $P(x)$. Successor truths cover at least $P(x)-K$: every insertion through $x$ was admitted, and only the partial batch can be absent. The sum of successor-minus-predecessor estimates is at most $r(\tau+K)$, even if a crossing endpoint was later removed. Only one dyadic nonsingleton per depth can strictly cross this cut, and none is recreated. Hence
$$
 (1-\eta)(P(x)-K)-J\rho-r(\tau+K)\le E_B(x)\le(1+\eta)P(x)+J\rho .
$$
This charges one cumulative error per batch on each side, not an accuracy guarantee for differences. Since $K\le B/m$, $\tau\le B/r^3$ and $(r+9)r^2\le 2^r$ (at 129, then the polynomial grows by less than two per step),
$$
 |E_B(x)-P(x)|\le\eta P(x)+2B/r^2. \tag{1}
$$
For the direct scales, $0\le P(x)-E_B(x)\le r\tau\le B/r^2$ by the same lifetime argument applied to actual units, with no batch error.

If a triggering leaf $[l,v]$ is a singleton, $E_B(l)\ge2B$ just before deletion. Otherwise it has had no descendants, and the only masses inside it are its own and those of ancestors ending at $v$. Their total is at most $r(\tau+K)\le2B/r^2$ (use $r\tau$ for direct scales). Thus $E_B(l)\ge2B-2B/r^2$ in either case. By (1), $P(l)>B$ since $2-4/r^2>1+1/32$. Every removed cut therefore has truth strictly above $B$ forever. Conversely a stable live cut, also during a partial batch, has $E_B(x)<2B$ and hence $P(x)<3B$, since $2+2/r^2<3(1-1/32)$.

Just before any admission at position $j$, some covering scale has $P(j)<3H$. The number of previous admissions at that same position is then less than $3H$, even if the covering scale changes. At most $3H$ admissions per position contradict a first $4mH$. This justifies the rounding budget without presupposing it.

The top scale cannot drop the cut since $P\le2^n$. At the first scale of a nonroot call the failed exact test gives $B=\max(2^f,m)\le\max(2^f,P)$. At the root's first scale it gives $P\ge G=B$. At every later selected scale the predecessor was dropped, so $P>B/2$, also across groups and at the direct-to-batched seam $B=m$. Thus $\delta=\eta+4/r^2$ suffices. Reading the nonterminal dimensions backwards they at least double, so $\delta\le 16/(3\cdot129^2)<1/32$. The root is exact at zero and otherwise has relative error below $1/32$.

## 3. Peak working bits, not just the active path

Use packed, scanned arrays with fixed offsets determined by the parameters. A group has a constant number of local banks for old, split and rebuilt lists, old and new refinement ends and the rounded vector. A split pass at most doubles the active leaf count and adds at most $C_r$ frozen entries per scale before pruning. Keep active and frozen fields distinct; aggregate all masses at an endpoint for the deletion test. The old bank and map persist while **all** differences of the same vector are read. Then finish splits and pruning, reset the child subtree in place and install the new map. Suspended callers keep cursors and all siblings retain their states. Only the selected child is updated at a time, depth first; a short batch persists. No subtree copy, burst buffer, full reply vector or historical log is used.

At one large scale the addition totals at most $K$ by telescoping. Even transiently, masses and subtotals are below $2B+K\le3\cdot 2^h$, and masses and stored $Y$ are multiples of $q$. Quotients fit in
$$
 h-u+2\le 2g+3r
$$
bits: $u\ge a-3r-(h-a)$ implies $h-u+2\le 2(h-a)+3r+2$. Ends through $2^r$ need $r+1$ bits. Tags, lengths, local indices and the sentinel fit this order of field widths; scan rather than attach full addresses. A group therefore uses $O(g C_r(g+r))$ packed bits besides a constant number of full words. In particular the root's large banks together use
$$
 O\left(\sum g\,d^3(d^2+d)\right)=O(Nd^5)=O(N^2).
$$
The root's exact test needs at most $G+1$ positions during insertion, and its fewer than $d$ direct scales have integer masses at most $2B$ before deletion. Including bank copies these use $O(d^5)$ bits total; no array indexed by $D$ is present at a nonterminal root.

**All residents.** Charge one block for each call and one for each large group, including idle and short ones. For $R=n-f+1$ let $S$ be the block count in a call's subtree. For $r\ge48$, put $v(r)=1-36/r$; then $S\le v(r)R+r^2$. This holds for a terminal. Otherwise there are at most $R/r^2+1$ groups and their lengths sum to at most $R$. Induction using $R'\le g+2r$ gives
$$
 S=1+\sum(1+S_j)\le1+v(e)R+(R/r^2+1)(1+2rv(e)+e^2)
 \le1+v(e)R+35R/r+35r\le v(r)R+r^2.
$$
Indeed $v(r)-v(e)\ge36/r$ and $1+35r\le r^2$. This also handles no groups and $g=1$. Dimensions below 48 occur only at an exact root. In all cases $S=O(N)$ since $d^2\le N$ when $d\ge1$. For instance, $N=d^5+d$ leaves a one-scale final group after $d^3$ full root groups. Its child can still have range $2d+1$; the additive term in the induction pays for it. The lower endpoint 48 matters: the old 64 cutoff for this induction would not cover every first child.

**Clipped lists and deeper banks.** Use sorted nonzero (position, clipped count) pairs with implicit zero, at most $\min(2^r,2^n)$ pairs of $2(r+1)$ bits per nonterminal descendant. On a new position at most one pair is introduced, and only with a new unit; scans and a second bank suffice. At the first level there are at most $(N+1)/d^2+1=O(N/d^2)$ children, each with $2^e\le(2d)^6$ positions. Their nonterminal clipped lists together cost
$$
 O((N/d^2)d^6\log d)=O(Nd^4\log d)=O(N^2).
$$
This bound uses the number of **root groups**, not the total number of blocks. Every nonroot group has dimension $r=O(\log N)$ so its packed banks cost $O(r^7)=O(N)$ bits. From the second child level onward the universe is at most $(2e)^8$ for first dimension $e=6\lceil\log d\rceil$; even with the field widths this is polynomial in $\log N$, hence $O(N)$ per call. Exact terminals, including the root if applicable, cost at most $2^{128}(N+1)$ counter bits each. The constants are not practical.

Reserve a constant number of $O(N+1)$-bit registers per block for parameters, progress through $K$, address arithmetic, suspended indices, a raw reply and running maximum, field operations, comparison and carry. Even sums of clipped counts fit (at most $2^{2r}$); group totals can be scanned one scale at a time. Fixed banks can be laid out by depth-first parameter enumeration with one cursor per frame and block bases, since the recursion strictly shrinks. Their polynomial total bit length, including fixed terminal constants, fits such addresses. Counting all scratch simultaneously now gives $O(N^2)$ bits per root tree.

## 4. Window assembly

Tile stamps from 1 in periods of length $D$. For each open period and key keep roots in both orders, mapping position $j$ to $j$ and $D+1-j$. Process arrivals singly before closure. Every needed open period meets $[\max(1,t-L),t]$, which intersects at most two periods even at $L=D$. Expire through $b-W$ on every tick, including silence. If $b$ reaches a period end, the period is complete and even its earliest stamp exceeds $b-W$. For each key scan suffix starts $s$ in increasing order, replacing reverse estimates by their running minimum $F(s)$, appending zero beyond the end. Both relative envelopes are preserved since the true suffixes decrease. Emit $F(s)-F(s+1)$ units at stamp $s$ in order. Keep both keys' states until their last reads. These nonnegative differences need not be accurate at individual stamps; they telescope for every suffix and for the whole period. The closed part is at most one partial suffix followed by whole periods. Its live synthetic mass has relative error at most $1/32$ before ordered counting. Lifetime synthetic mass per key is at most $33W/32$.

Use the Datar–Gionis–Indyk–Motwani exponential-bucket method for each ordered stream. Keep contiguous power-of-two buckets with newest stamps, sizes nondecreasing from newest to oldest. Insert singletons; on reaching 34 of a size merge its two oldest, keeping the newer end, and finish the carry before the next unit. This preserves contiguity and size order. Delete all oldest buckets ending at or before expiry, including ties. A merge leaves 32 at its size; whenever a larger bucket survives, the smaller sizes each retain at least 32, since expiration removes only an oldest prefix and a new merge restores 32. Only the oldest survivor of size $C$ can straddle expiry, losing at most $C-1$ units internally against at least $32(C-1)$ newer live units if $C>1$. Empty and singleton-oldest cases are exact. Thus returning the retained total overcounts live synthetic mass by at most $1/32$ relatively.

Add only the forward prefix through $b$ of its unclosed period (zero on closure); it begins after the left cut, and all its qualifying records have arrived. A period still unclosed at the horizon needs no final flush. The upper factors compose to $(33/32)^2$ and the lower factor is at least $31/32$. Summing over qualifying keys proves the assertion, including empty windows. There are at most 34 buckets per size including carries, $O(N)$ sizes and $O(N)$ bits per bucket. Two adjacent suffix values, a repetition counter, the signed clock and cuts, input, output and scan temporaries take constantly many more words. Two orders, two keys and at most two periods preserve the peak. ∎
