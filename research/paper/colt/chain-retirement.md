# When a feedback chain becomes unavailable

Suppose a learner assigns each round to a copy of an immediate-feedback algorithm. A copy can be reused only after its most recent report arrives. If each copy has a regret guarantee proportional to the square root of its number of rounds, adding the guarantees against the same expert gives a bound proportional to

$$ F(P)=\sum_{D\in P}\sqrt{|D|}, $$

where $P$ partitions rounds into the copies' histories. Can a clever rule for reusing copies keep this sum small whenever a good partition exists? With no advance notice of delays the answer is negative, even if the rule knows the horizon and sees exactly which reports are missing. If each copy uses only its own feedback, this can also cost regret against a single expert, even when the predictions are randomized.

## Setup

There are two experts. The entire labeled vector from round $s$ arrives at the end of round $b_s\in\{s,\ldots,T\}$, with no earlier signal. At $t$ a deterministic rule, given the history of labels and delivery times through $t-1$ and its own past assignments, irrevocably appends $t$ to a chain or starts a new chain. A chain may contain $s<t$ only if $b_s<t$. Write $I(S)$ for the least partition cost with the whole visibility graph $S_t=\{s:b_s<t\}$ available.

The fractional benchmark $UB(S)$ of Gatmiry and Schneider minimizes the sum of Euclidean row norms over nonnegative matrices with column sums one and one row supported on each maximal chain (COLT 2024, §3.2, (3); Theorem 4 gives the dual). Their graph is given in advance.[1][2]
We have $\sqrt T\le UB(S)\le I(S)$. Indeed, the row sum vector is all ones. Conversely, place each part's indicator in the row of a maximal chain containing it. Padding with zeros is free and merging indicators into one row cannot increase the sum of norms.

## Proposition: the cost of irrevocable assignments

For each integer $m\ge2$ and each deterministic rule at $T=m^2$, there is a delay schedule fixed before play such that

$$
 \frac{F(P)}{UB(S)}\ \ge\ \frac{F(P)}{I(S)}\ \ge\ \frac{T^{1/4}}{2}.
$$

**Proof.** Compute the schedule in advance by running a copy of the rule. Whenever an assignment makes its chain reach size $m$, mark the assigned round and set its delivery time to $T$. Deliver every other report at the end of its own round. Take every loss vector to be zero.

The construction depends on the rule, not on any observation made during actual play. Initially both runs have empty histories. If their histories agree just before $t$, the assignments agree by determinism. The same labels arrive at the end of $t$ because all delivery times through row $t$ have been fixed and later rows cannot deliver yet. Induction gives identical assignments throughout. This uses the strict cutoff: even a report due at $t$ cannot affect assignment $t$.

A marked round prevents any further use of its chain. Thus $|D|\le m$ for all parts, and $F(P)\ge\sum_D |D|/\sqrt m=m^{3/2}$. The $r$ marks belong to disjoint chains of size $m$, so $r\le m$. Offline, all unmarked rounds form a single chain. Putting each mark in a singleton gives $I(S)\le\sqrt{T-r}+r\le2m$. A mark at $T$ still counts even though its delay is zero. Dividing proves the claim. $\square$

An **integral** offline partition already suffices. This proves a statement about sums of guarantees. It cannot by itself imply large regret: on these zero losses every learner has regret zero. A different loss sequence on the same table changes that conclusion for copies that cannot exchange observations.

## Regret of isolated copies

Consider immediate-feedback copies that update only on their own rounds. For example, implement BOLD (Joulani, György and Szepesvári, Algorithm 1, p. 4) with no side information, separate Base states and a private stream of input-independent coins per copy. Choose the earliest-created free copy, creating one only if all are busy, and send each report just to its issuer.[8][10]
The arrival labels then determine every assignment. We specify this tie rule because choosing independently of past predictions does not by itself fix the assignment. Footnote 2 in the proof of Theorem 1, p. 5, uses the stronger premise that each copy's list is a function of the delays.[10]
The [interface audit](../../proofs/reduction-interfaces.md) distinguishes these statements. We claim applicability to this implementation, not to every algorithm called BOLD.

The proof of Theorem 1 in that paper (p. 5) gives an **upper** bound on regret against one comparator by summing the regrets on the individual lists.[8][10]
Lower bounds on those lists need not add: different experts could win on different lists.

**Proposition.** Keep the deterministic router above. Let each prediction depend only on the public timing and assignments, the previous vectors in that chain and a private random tape independent of the input, possibly shared by the copies. For every such learner and every $T=m^2$, $m\ge2$ integer, there is a fixed delay table and a fixed sequence of binary loss pairs such that

$$
 \mathbb E R_T\ge T^{3/4}/(2\sqrt3),\qquad \sqrt T\le UB(S)\le2\sqrt T.
$$

Here $R_T$ is cumulative loss minus the smaller of the two cumulative expert losses. Only private randomness is averaged. Loss information relayed through another copy's state or actions is not public timing.

**Proof.** Use the preceding schedule. Assign independent fair signs $\epsilon_1,\ldots,\epsilon_m$ to **positions**, not chains. Every $j$-th use of any copy gets $((1+\epsilon_j)/2,(1-\epsilon_j)/2)$. The entire routing table is independent of these signs. Holding the tape and all other signs fixed, flipping $\epsilon_j$ leaves that action unchanged: every previous local observation has smaller depth. The two losses for this action sum to one, so expected learner loss is $T/2$.

If $w_j$ rounds have depth $j$, the better fixed expert loses $(T-|Z|)/2$ for $Z=\sum_j w_j\epsilon_j$. Write $Q=\sum_j w_j^2\ge T^2/m$. Pairing indices gives $\mathbb E Z^2=Q$ and $\mathbb E Z^4=3Q^2-2\sum_j w_j^4$. Hölder yields $Q^3\le(\mathbb E|Z|)^2\mathbb E Z^4$, so the joint expected regret is at least $\sqrt{Q/12}$. Some fixed sign vector therefore gives at least that much expected regret over the tape alone. Neither the graph nor the offline partition has changed. $\square$

**Which graph?** Let $H$ expose only earlier rounds of the same copy. Its maximal orders are precisely the chains, so $UB(H)=F(P)$, whereas $S$ exposes all returned vectors. Once the table is fixed, averaging over the tape defines a distribution on experts for each local view. The regret order then follows directly from Gatmiry and Schneider's transitive-graph lower bound applied to $H$, not $S$ (Theorem 15, p. 17).[2]
Even the sign construction specializes Li and Li's Lemma 10 (pp. 23–24): give each position its own coordinate vector; their Gaussian projections then share exactly the proposed signs and yield $\sqrt Q/\pi$ as a lower bound.[9]
They also share signs across copies explicitly on p. 7.[9]

For the implementation above, the retirement rule holds exactly the multiples of $m$ until $T$. At the start of each block all earlier copies are busy. Until the block ends only the newest one can be reused. Thus there is no tie on this particular input; ambiguity about ties elsewhere is not a way to evade the example.

The point is that deterministic allocation can force the copies to discard useful observations. We do not establish a penalty for all learners lacking advance notice, or for randomized routing. See the [information audit, known-graph comparison and prior implications](../../proofs/shared-depth-regret.md).

## A test for randomized routing

What if a router can toss coins and create a copy even when another is free? Unlike Algorithm 1 of BOLD, this rule does not force reuse.[10]
A separate retirement table for each random seed will not do. The following criterion specifies what a single distribution must achieve.

Keep the setup, binary loss pairs and one hindsight expert. The input fixes the whole delivery table and loss sequence before play. At time $t$ the router sees only time, past assignments and labeled arrival batches through $t-1$, including empty batches. A selected copy sees this record, the assignment and **both losses** on each of its earlier rounds. The components may share a private input-independent seed, but no actions or other information about another copy's losses. Predictions do not affect reports.

**Criterion.** For $C\ge1$, let $v$ be the smallest worst-case expected regret on inputs with $UB(S)\le C\sqrt T$. This cap concerns the full physical graph, not the route.[2]
Let $\nu$ range over laws supported on those inputs and $r$ over deterministic legal routers. Write $V_t^r$ for the selected copy's view before prediction, and $d_t=\ell_{t1}-\ell_{t2}$. Then

$$
 2v=\max_\nu\left\{\mathbb E_\nu\Big|\sum_t d_t\Big|
 -\max_r\sum_t\mathbb E_\nu\big|\mathbb E_\nu[d_t\mid V_t^r]\big|\right\}.
$$

**Proof.** Li and Li already optimize over fixed observation sets (Proposition 4 and (3)–(5), pp. 5–6; Appendix A (10), p. 15).[9]
Here the delivery table is part of the input and a complete causal router is part of a pure policy. Name copies by creation order. Fixing the seed fixes a route function on public histories and a prediction table on local views: each copy can replay all its earlier decisions from the same view and seed. Replace fractional predictions by presampling an expert per table entry. This preserves expected loss on every input since no prediction alters any view. Conversely a seed can select the entire policy before play. Finite minimax therefore gives the largest, over input laws, of the minimum expected regret of a pure policy.

For a given router, twice the regret is $|\sum_t d_t|+\sum_t u_t d_t$, with $u_t=1$ for expert one and $-1$ for two. In each positive-mass cell choose the opposite sign to the conditional mean, breaking ties arbitrarily. This minimizes all prediction terms simultaneously. Optimizing the router subtracts the **largest** such advantage. One router must act consistently on identical public histories, even across different tables. $\square$

Fix constants $c>0,C\ge1$. At $T=m^2$, every randomized learner has a capped input forcing expected regret at least $cT^{3/4}$ if and only if one law makes the difference in braces at least $2cT^{3/4}$. We ask whether some such constants work for every sufficiently large integer $m$. The law can correlate delays with losses, but must respect the cap on every input. We have not found such a law. See the [full proof and direct regret checks](../../proofs/oblivious-routing-dual.md).

## What is inherited from packing and coloring?

There is a close precedent for the adversary. In Figure 2 of Mellou, Molinaro and Zhou, $k^2$ jobs of size $1/k$ arrive together, filling $k$ bins in the illustration. One job per bin stays for a long time, whereas the offline packing groups those jobs together.[7]
In our setting there is no capacity limit on a chain's **total** use. The rule can also open more than $m$ chains. Choosing an earlier label to keep after observing the whole assignment could change the very decisions that filled its chain. Choosing only the label that completes a chain of size $m$ avoids both problems.

The randomized construction in their Appendix D, Lemma 9, uses independent long jobs; Appendix A, (5), conditions on the assignment made before any departures.[7]
That conditioning fails after sequential release: reusing a chain tells us its previous label was not held. But the idea still gives the **order** of our bound. Independently mark each label before play with probability $1/m$, holding it to $T$ if marked and delivering it immediately otherwise. Write $X_t$ for the mark and $H_t$ for the rank of label $t$ within its chain. Only $H_t$'s independence of its own $X_t$ is needed. Each mark ends a distinct chain, so

$$
 \sum_t X_t H_t\le T,\qquad
 \mathbb E\sum_{D\in P}|D|^2=2\mathbb E\sum_t H_t-T\le(2m-1)T.
$$

The part of an independent uniform label has expected size at most $2m-1$. Charging each label the inverse square root of its part size and using Jensen's inequality gives $\mathbb E F\ge T/\sqrt{2m-1}$. Meanwhile $\mathbb E I\le 2m$ by the same offline partition as before. Thus some table has ratio at least $T^{1/4}/(2\sqrt2)$. This adaptation uses a different cost from total bin usage time, also the objective in Ren et al., Theorem 1, and Azar and Vainstein, Theorem 4.3.[4][5]
With one unit of demand per label, total busy time is independent of how the labels are partitioned.

Nor does the number of colors in online interval coloring (Epstein and Levy, Theorem 5) specify the cost.[3]
For example, deliver only the multiples of $m$ at $T$, all other labels immediately. Reusing the current chain until it is blocked produces $m$ equal parts. The $m$ multiples conflict at $T$, so this is color-optimal. But the same number of colors suffices to put the first $m-1$ multiples alone and everything else together, cutting the cost from $m\sqrt m$ to less than $2m$. The preference for uneven sizes resembles minimum entropy coloring (Cardinal, Fiorini and Joret, Lemmas 1–2), but that objective uses Shannon entropy of color masses.[6]

[Comparison proofs and the limit of the random argument](../../proofs/hidden-departure-priority.md) · [Proof audit and boundary cases](../../proofs/chain-retirement.md) · [What aggregate delay measures miss](equal-delay.md)

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[3] https://math.haifa.ac.il/lea/cibbsr.pdf
[4] https://nbjl.nankai.edu.cn/_upload/article/files/b8/df/788a01c9442a8597ae8379cb37f1/4e6e6970-d0e9-4a7e-bd5a-adb7440f5b00.pdf
[5] http://library.usc.edu.ph/ACM/SPAA%202017/pdfs/p77.pdf
[6] https://gjoret.be/papers/entropy-coloring.pdf
[7] https://arxiv.org/pdf/2408.13178v1
[8] https://arxiv.org/pdf/1306.0686v2
[9] https://arxiv.org/pdf/2612.33697v1
[10] https://proceedings.mlr.press/v28/joulani13.pdf
