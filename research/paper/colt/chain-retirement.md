# When a feedback chain becomes unavailable

Suppose a learner assigns each round to a copy of an immediate-feedback algorithm. A copy can be reused only after its most recent report arrives. If each copy has a regret guarantee proportional to the square root of its number of rounds, adding the guarantees against the same expert gives a bound proportional to

$$ F(P)=\sum_{D\in P}\sqrt{|D|}, $$

where $P$ partitions rounds into the copies' histories. Can a clever rule for reusing copies keep this sum small whenever a good partition exists? With no advance notice of delays the answer is negative, even if the rule knows the horizon and sees exactly which reports are missing.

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

The loss is in committing without knowing which reports will be late: even an **integral** offline partition suffices. This rules out a constant-factor comparison based solely on summing these square-root bounds. It does not show any learner suffers large regret. On the witness, regret is zero for every learner. Nor does the replay argument give one schedule independent of a randomized rule's private coins.

[Proof audit and boundary cases](../../proofs/chain-retirement.md) · [What aggregate delay measures miss](equal-delay.md)

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
