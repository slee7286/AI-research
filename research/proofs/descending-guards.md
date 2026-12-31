# Descending runs expose the cost of storing exact counts

[Trial and independent checks](../experiments/square-iclr-direct-transfer-audit.md#review-icalp) · Written proof, level 2.

For the integer, full-ancestry variant in [Cormode, Korn, Muthukrishnan and Srivastava, PODS 2006](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/bq-pods.pdf), §4.1 with the printed **left-first** compression, even a lossless encoding of reachable states can need $\Omega(\log^2 W\log\log W)$ bits in one period. This is not a lower bound for the query problem. The earlier [invariant argument](biased-rank-accounting.md) did not prove reachability.

### Which transition is being compared?

Use a full dyadic universe of height $h$, leaves numbered from 1. For a node starting at $i$, the left count is the sum of counts at **strictly** smaller starts (Definition 5, p. 3). Internal capacity is the floor of this sum divided by $a=64h$. Copies are inserted individually down the item's path. On a zero-capacity path the new unit must reach its leaf, creating any missing zero ancestors. Repeated hits add units to that same leaf. No choice between two positive capacities will arise. These are the multiset, (2), path INSERT and integer substitutions on pp. 2–5 and 7, not the split algorithm's maxleaf test.

A sweep begins at the root with no debt. If the old count is $c$, incoming debt $d$ and subtree weight $w$, keep $c'=\min(\text{capacity}, w-d)$ internally. Pass $d+c'-c$ down, first to the left up to its old weight and only the remainder to the right. At a leaf subtract incoming debt. The right prefix adds the old parent count and old left weight; the left prefix stays put. See Fig. 3 lines 1–12 and pp. 6–7. Read the unbound right-child index in line 10 by the two-child prose and retain necessary zero ancestors under (7). Do not require (7)'s fullness at unswept instants. Theorem 3 gives a sketch, not implementation code. The proof works for any cadence of these whole sweeps, not the right preference also mentioned in note 5 or arbitrary rebalancing.

### Construct inputs, not abstract fields

Take $n=2^k$, $W=2^n$, $m=n^2$, $h=2k$, $r=nk$, $S=2^{n/2}$ for sufficiently large integer $k$. The first $2r$ positions fit. Let $q_j$ count all internal intervals starting at $2j-1$, including those extending beyond the occupied prefix. No internal interval starts at an even position. Choose $r$ arbitrary integers $Y_j\in[S,2S)$ independently. Starting with $P_0=0$, specify the multiplicities at positions $(2j-1,2j)$ by

$$C_j=\lfloor P_{j-1}/a\rfloor,\qquad (G_j,Y_j)=(q_j C_j+3S-Y_j,Y_j),\qquad P_j=P_{j-1}+q_j C_j+3S.$$

All pair totals are independent of the message. At height $l\ge1$ there are $\lceil 2r/2^l\rceil$ starts in the prefix. Hence $\sum_j q_j\le2r+h$ and iterating the recurrence gives $P_r\le3rS\exp((2r+h)/a)$. Its binary logarithm is at most $n/2+\log_2(3nk)+(n+1)/32<n$ eventually. Thus the horizon has room even for the guards.

Use $D=L=m$ (divides $W$ and $2k\le\lfloor n^{1/5}\rfloor$ eventually), key 1, stamps $W+x$ and common arrival $W+m$. Feed **decreasing** $x$ including all copies of a stamp before the next smaller stamp. The delay is in $[0,L]$; this is the first output tick, before closure at $W+2m$. The open forward summary alone suffices. Use silence elsewhere.

### Why messages survive

Maintain that the mass at each start equals the arrived multiplicity $F_i$ there. On arrival of $x$ there was no mass at smaller starts. Even with lower estimates, every ancestor on its path has capacity zero. Insertion preserves the assertion. For a sweep, split the tree into left-edge chains of fixed start $i$, each headed by the root or a right child. Assume a first positive debt into a right child. Up to that split, its chain starts free of debt and sees the old strict prefix throughout. If $i$ is no larger than the current minimum the capacity is zero. Beyond the occupied prefix there is no mass to borrow. Otherwise $i=2j-1$ is complete whenever it has internal nodes, with capacity $u\le C_j$ and $F_i=G_j\ge q_j u+S$.

In this last case let the old internal counts from the top be $c_1,\ldots,c_{q_j}\le u$ (prefixes only grew between sweeps). At the $t$-th node, after earlier fills, incoming debt is $(t-1)u-\sum_{l<t}c_l$. Even counting only this start, remaining weight after debt is at least $F_i-(t-1)u\ge u+S$. The node therefore fills. Outgoing debt $tu-\sum_{l\le t}c_l$ is at most the old same-start mass strictly below, less a reserve of $S$. All that mass lies to the left. Thus no first spill is possible. The leaf keeps at least $S$ and the chain total is unchanged. Zero capacity above live descendants sends no debt. This proves the assertion through every intermediate run and sweep.

The count at even leaf $2j$ is therefore exactly $Y_j$. Subtract $S$ to recover each independent $n/2$-bit message, at a common time and common total. There are $S^r$ distinguishable states: even all strings shorter than $rn/2=n^2h/4$ bits do not suffice. This says nothing about lossy encodings, indistinguishable answers or different algorithms.
