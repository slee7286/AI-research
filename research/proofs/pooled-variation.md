# Why pooling reports changes the regret guarantee

[Protocol](../experiments/colt-pooled-posterior-variation.md) · [Edition and search record](../experiments/colt-pooled-posterior-variation-sources.json) · 30 December 2026 UTC

**Claim (written proof, level 2).** For each horizon in the game below, there is one randomized pooled policy such that for every allowed table,

$$
 \mathbb E_{\mathrm{coins}}R_T\le 2\sqrt{T(1+4K)},\qquad K=\lceil (\log_2 T)/2\rceil .
$$

In particular the worst-case guarantee is $o(T^{3/4})$. It is an existence bound for the capped game, not a claim of efficiency or a sharp pooled rate.

## The finite game

Fix an integer $m\ge16$ and known $T=m^2$. One column of the game is a table $w$ specifying $\ell_t\in\{0,1\}^2$ and integer $t\le b_t\le T$ for each $t$. At the end of $k$ disclose precisely the labeled pairs with $b_t=k$. The record before action $t$ includes every batch through $t-1$, even empty ones. It contains no earlier scalar loss, announcement of delays or lookahead. Actions cannot change reports. A pure policy maps these records to an expert; past actions can be reconstructed recursively for a fixed tape. The payoff is the sum of incurred losses minus the smaller of the two total losses. Minimize its worst-case expectation over a private random tape drawn independently of the table.

Keep only columns with $UB(S)\le 2\sqrt T$, where $S_t=\{s:b_s<t\}$. A chain is a set whose earlier labels are all visible to its later ones. Over rows indexed by maximal chains $C$, take the minimum of $\sum_C\|\lambda_C\|_2$ subject to $\lambda_{Cs}\ge0$, zero off $C$, and $\sum_C\lambda_{Cs}=1$ for each $s$. The feasible set is compact and nonempty since every label extends to a maximal chain. This is Gatmiry and Schneider's (3), PDF p. 6. Their graph is given in advance (p. 1); Algorithm 1 (p. 7) takes it and a feasible solution as inputs. Neither is given here.[2]

The search lead also compares to one fixed action. But Bernasconi et al. take a uniform permutation of the loss multiset, with fixed known delay in the displayed model. Their note about unknown delay does not remove random ordering. The simulation uses block samples and delay buffers; Corollary 4.4 keeps the order assumption (v1 pp. 4–5, 9–11; ICML pp. 3, 6).[12][13] Even with immediate delivery a point mass on a nonconstant ordered sequence need not have that law. The cap does not impose exchangeability.

## One prior at a time

Take **any** law $\mu$ supported on the retained columns, with arbitrary dependence between losses and deliveries. Let $I=1$ if expert one wins or ties in hindsight and $I=0$ otherwise. Write $d_t=\ell_{t1}-\ell_{t2}$, $\mathcal F_t$ for the information in the report record, and $M_t=\mathbb E_\mu[I\mid\mathcal F_t]$. Thus $M_1=\mathbb E_\mu I$ and $M_{T+1}=I$ after the last batch. This is a $[0,1]$-valued martingale, including updates on absences.

For this law, play expert one with probability $M_t$ (arbitrary at null histories). This response is causal, not necessarily Bayes optimal. It can use the prior; the final policy must not require the adversary's law. Since the table alone determines the record, averaging private coins on a fixed table gives conditional regret $\sum_t d_t(M_t-I)$. Put $\tau_t=b_t+1$. It is a bounded stopping time: at index $k$ we know if label $t$ has returned. At $\tau_t$ we know both losses. Conditioning there gives

$$
 \mathbb E_{\mu,\mathrm{coins}} R_T
 =\mathbb E_\mu\sum_t d_t(M_t-M_{\tau_t})
 \le \mathbb E_\mu\sum_t |M_{\tau_t}-M_t|.
$$

Only the signed expectation admits the replacement. In particular one cannot first condition on the entire realized schedule and still use this posterior.

## The full certificate on a realized path

For any path $x_1,\ldots,x_{T+1}$ define $V(x)$ by

$$
 V(x)^2=\max\sum_i |x_{v_i}-x_{u_i}|^2,
 \qquad 1\le u_1<v_1\le u_2<v_2\le\cdots\le T+1
$$

where the maximum is over integer endpoints, allowing gaps, at most $T$ intervals and also the empty family. Use intervals $(u_i,v_i]$. If $s<t$ belong to a common chain, $b_s<t$, so $\tau_s\le t$, **not** necessarily $\tau_s<t$. The intervals $(s,\tau_s]$ in one row qualify, even when they touch. With $a_s=|M_{\tau_s}-M_s|$, for every feasible matrix on this table,

$$
 \sum_s a_s=\sum_C\sum_{s\in C}\lambda_{Cs}a_s
 \le\sum_C\|\lambda_C\|_2\Big(\sum_{s\in C}a_s^2\Big)^{1/2}
 \le V(M)\sum_C\|\lambda_C\|_2.
$$

Minimize on this path to get $\sum_s a_s\le UB(S)V(M)\le2\sqrt T V(M)$. No averaging over a chosen chain, no integrality assumption, and no independence between the optimizer and the posterior. In particular multiplying two separate expectation bounds in place of the pointwise cap would not justify this step.

## Paying once per scale

The idea of greedy stopping to control nonadapted partitions is standard; see Zorin-Kranich, Theorem 2.1 and its proof, PDF p. 13. That theorem has variation exponent strictly above two. We need a finite-length estimate at two, not its substitution at the endpoint.[14]

At radius $r>0$, start at index 1. From each anchor take the first later index at which displacement from its value is at least $r$ and reset the anchor there. Count these exits by $N_r$. The indices are stopping times. To write a fixed sum let $\sigma_0=1$ and pad with $T+1$ if a search fails or the horizon has been reached. A genuine exit at $T+1$ counts once. There are $T$ steps including any padding, so $\sigma_T=T+1$.

The stopped differences are orthogonal: each is a sum of ordinary martingale differences $M_{k+1}-M_k$ multiplied by indicators $1_{\{\sigma_{i-1}\le k<\sigma_i\}}$ known at $k$. Products from distinct times have zero expectation by conditioning at the later time, and at the same time two different segments have disjoint indicators. Hence

$$
 r^2\mathbb E N_r\le \mathbb E\sum_{i=1}^T(M_{\sigma_i}-M_{\sigma_{i-1}})^2
 =\mathbb E(I-M_1)^2\le 1/4.
$$

This includes any incomplete final displacement on the right. For **any** interval $(u,v]$ with $|M_v-M_u|>2r$, there is an exit in $(u,v]$: without one, both values are within distance strictly less than $r$ of the value at the last anchor at or before $u$. For a disjoint family, witnesses are distinct at that scale. The family may depend on the entire path.

For $j=0,\ldots,K-1$ group absolute increments in $(2^{-j-1},2^{-j}]$. Use $r_j=2^{-j-2}$. The rest have size at most $2^{-K}$. Taking the maximum **before** expectation gives

$$
 V(M)^2\le T4^{-K}+\sum_{j=0}^{K-1}4^{-j}N_{r_j},
 \qquad \mathbb E V(M)^2\le 1+4K.
$$

Indeed $T\le4^K$ and $4^{-j}/(4r_j^2)=4$. Thus the prior response has expected regret at most $B=2\sqrt{T(1+4K)}$ by Cauchy–Schwarz in probability.

## Removing the prior

List every deterministic map on all possible timed report histories, including off-path choices. This is finite, as is the set of retained columns. For a given prior we may sample an action independently for each history in advance using the response probabilities. The record on a fixed table does not depend on these choices, so the mixture of complete maps has exactly the expected payoff used above. With payoff matrix $A$ (policies by tables), finite minimax gives

$$
 \min_p\max_w (p^\top A)_w=\max_\mu\min_p p^\top A\mu\le B.
$$

Both optimizations use full probability simplices. A minimizing $p$ exists and can be fixed for the horizon before the adversary chooses a table. Implement it by a single private draw of a map. It uses neither the table law nor a future delivery label during play. As $K=O(\log T)$, dividing by $T^{3/4}$ gives a bound tending to zero.

## Reverse audit

These are alternate checks by the integrator, not an external review.

1. **Quantifiers without a minimax invocation.** Let $x$ minimize $\sum_w (x_w-B)_+^2$ on the compact convex hull of policy payoff rows. If $z=(x-B\mathbf 1)_+$ is nonzero, the one-sided derivative towards any row $y$ gives $z\cdot y\ge z\cdot x=B\sum_w z_w+\|z\|_2^2$. Normalizing $z$ to a prior contradicts the response bound, even for mixtures. Therefore one implementable vector has every coordinate at most $B$. A separate policy for each realized graph would not pass this test.
2. **Random time without optional sampling.** For each $k=t,\ldots,T$, define $Y_k=d_t1_{\{b_t=k\}}$. It is known after batch $k$, being zero if the label is absent. Thus $\mathbb E Y_k I=\mathbb E Y_k M_{k+1}$. Summing gives exactly $\mathbb E d_t I=\mathbb E d_t M_{\tau_t}$. No independence between the two components of a table is needed. For $b_t=t$ the first use is at $t+1$; a terminal batch has posterior $I$ and at most one label per chain.
3. **Energy without stopped sums.** Write $A_k$ for the anchor value after processing index $k$, $D_k=M_k-A_k$ and $Q_{k+1}=(M_{k+1}-A_k)^2$ on an exit and zero otherwise. Then $D_{k+1}^2+Q_{k+1}=(D_k+M_{k+1}-M_k)^2$. The cross term vanishes in expectation. Telescope from $D_1=0$ to see that expected exit energy is at most $\operatorname{Var}(I)$, with any remainder in $D_{T+1}^2$. A jump overshooting many radii is counted once per scale, never twice in one family at a given scale. A reset at $u$ is not a witness for $(u,v]$. Equality at a dyadic boundary goes to the smaller bin or the remainder. When $V>0$, $a/V$ also has Euclidean norm at most one on every chain, the dual test for the same certificate; when $V=0$ all charges vanish.
4. **Timing stress case.** Label 1 has losses $(1,0)$ and returns at 1 or $T$ with equal probability. Let $q$ be $3/4$ in the early case and $1/4$ otherwise. Given this timing, label 2 has losses $(0,1)$ with probability $q$, $(0,0)$ otherwise. Return it and all remaining zero pairs immediately. These draws are made before play. A singleton and one chain cost $1+\sqrt{T-1}\le2\sqrt T$. The tie is precisely the event $I=1$. The posterior runs $1/2,q,I,I,\ldots$; even a missing first report is informative. On early return with no tie the adjacent intervals $(1,2],(2,3]$ give jumps of $1/4$ and $3/4$, with distinct exits even at radius $1/16$. On that column the coin-averaged regret is $1/2$ whereas the signed delivery expression is $-1/4$. In expectation the first label contributes zero in either formula and the second contributes $q(1-q)=3/16$ conditionally on either timing. Thus a pathwise substitution would be false.

## What this separates

The [isolated lower bound](../paper/colt/chain-retirement.md#a-lower-bound-for-randomized-routing) supplies $T^{3/4}/320$ on these same horizons and inputs **for the restricted class**: loss-blind assignment, reuse only after delivery, and no cross-copy loss communication even via actions or shared state. The [matching upper bound](../paper/colt/chain-retirement.md#matching-the-lower-bound) supplies the other direction for that class. Neither enters the pooled proof. A pooled learner can reproduce any isolated policy by simulating its tape and internal histories, not conversely in general. The asymptotic comparison is between worst-case guarantees, not a strict inequality for each small horizon or table.

This is not a lower bound on pooled regret, a practical implementation, an attribution of the whole gap to one specific restriction, or [constant-factor adaptation on all graphs](arrival-only.md). The source checks do not exclude a prior implication combining online minimax and martingale estimates. No priority claim.

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[12] https://arxiv.org/pdf/2510.02820v1
[13] https://raw.githubusercontent.com/mlresearch/v267/main/assets/bernasconi25b/bernasconi25b.pdf
[14] https://arxiv.org/pdf/2404.17197
