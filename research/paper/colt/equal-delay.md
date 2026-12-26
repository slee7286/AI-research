# Why total delay is not an instance benchmark

*Related-work example, not a proposed contribution.*

In prediction with two experts, a few late reports can cost much less than many short waits. The difference already follows from Gatmiry and Schneider's bounds for temporal feedback graphs (COLT 2024, Corollary 8 and Theorem 15; preprint Corollary 1 and Theorem 7).[1][2]

Fix an even $m\ge2$ and $T=m^2$. For each schedule known in advance, consider minimax expected regret against the best fixed expert on oblivious loss vectors in $[0,1]^2$. Round $s$'s entire vector becomes available only after the prediction at $s+d_s$. Thus $s$ is visible at $t$ exactly when $s+d_s<t$. Visibility is transitive.

- Delay the first $m/2$ reports by $m(m-1)$ rounds each, with all other reports immediate. A learner can discard the late reports, pay at most $m/2$ regret for that prefix and use an ordinary experts algorithm on the suffix. Regret is of order $m$.
- Instead, divide play into $m$ blocks of $m$ rounds each, revealing all reports from each block at its end. Regret is of order $m^{3/2}$. A learner cannot tell which expert is better within a block before making all its predictions there.

Both schedules deliver every report by $T$ and incur the same total delay $m^2(m-1)/2$. The ratio of their minimax regrets grows as $T^{1/4}$. To see this from the graph bounds, the suffix in the first schedule forms one fully visible chain. In the second, any chain meets each block at most once, making the constant dual weight $1/\sqrt m$ feasible. Chains by within-block position attain the matching upper bound. This uses the batch example in the proof of Theorem 17, not the ratio of optimization programs in that theorem as a regret ratio.[2]

The example distinguishes equal totals, not equal delay histograms. A worst case over a class of schedules need not describe any particular member. The analysis here permits a different learner for each schedule; it says nothing about simultaneously attaining those rates without advance notice.

[Derivation, rate conventions and independent checks](../../proofs/equal-delay.md)

## Even the delay histogram can lose information

Consider two schedules with exactly the same delays in a different order. Let $m\ge2$ be an integer, $q=m^2$ and $T=(m+1)q$. Delay $q$ reports by $q$ rounds each and deliver the rest immediately.

* Space the late reports at rounds $m,2m,\ldots,qm$. The immediate rounds form one chain. Split the late rounds cyclically among $m+1$ chains: consecutive reports in a chain are more than $q$ rounds apart. The fractional order bound of Gatmiry and Schneider [1][2] is at most $\sqrt{T-q}+\sqrt{(m+1)q}\le2\sqrt T$.
* Put the late reports first. A single hidden fair bit can make one expert lose one on each of the first $q$ rounds and the other lose nothing, with zero losses thereafter. Before seeing any report the learner incurs mean regret $q/2$, even with advance notice of the schedule. One of the two fixed sequences is at least this hard in expectation.

Any regret bound uniform over losses and based only on the delay histogram must therefore overestimate the graph benchmark on the spaced schedule by a factor growing at least as $T^{1/6}$. This is a limitation of that type of bound, **not** a lower bound on the cost of learning without advance notice. The learner observes the order of arrivals. See the [comparison with causal algorithms](../../proofs/arrival-only.md) for a separate test of an order-sensitive bound. Priority has not been established.

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
