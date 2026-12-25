# Why total delay is not an instance benchmark

*Related-work example, not a proposed contribution.*

In prediction with two experts, a few late reports can cost much less than many short waits. The difference already follows from Gatmiry and Schneider's bounds for temporal feedback graphs (COLT 2024, Corollary 8 and Theorem 15; preprint Corollary 1 and Theorem 7).[1][2]

Fix an even $m\ge2$ and $T=m^2$. For each schedule known in advance, consider minimax expected regret against the best fixed expert on oblivious loss vectors in $[0,1]^2$. Round $s$'s entire vector becomes available only after the prediction at $s+d_s$. Thus $s$ is visible at $t$ exactly when $s+d_s<t$. Visibility is transitive.

- Delay the first $m/2$ reports by $m(m-1)$ rounds each, with all other reports immediate. A learner can discard the late reports, pay at most $m/2$ regret for that prefix and use an ordinary experts algorithm on the suffix. Regret is of order $m$.
- Instead, divide play into $m$ blocks of $m$ rounds each, revealing all reports from each block at its end. Regret is of order $m^{3/2}$. A learner cannot tell which expert is better within a block before making all its predictions there.

Both schedules deliver every report by $T$ and incur the same total delay $m^2(m-1)/2$. The ratio of their minimax regrets grows as $T^{1/4}$. To see this from the graph bounds, the suffix in the first schedule forms one fully visible chain. In the second, any chain meets each block at most once, making the constant dual weight $1/\sqrt m$ feasible. Chains by within-block position attain the matching upper bound. This uses the batch example in the proof of Theorem 17, not the ratio of optimization programs in that theorem as a regret ratio.[2]

The example distinguishes equal totals, not equal delay histograms. A worst case over a class of schedules need not describe any particular member. The analysis here permits a different learner for each schedule; it says nothing about simultaneously attaining those rates without advance notice.

[Derivation, rate conventions and independent checks](../../proofs/equal-delay.md)

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
