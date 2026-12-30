# Why pooling reports changes the regret guarantee

[Protocol](../experiments/colt-pooled-posterior-variation.md) · [Edition and search record](../experiments/colt-pooled-posterior-variation-sources.json) · 30 December 2026 UTC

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

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[12] https://arxiv.org/pdf/2510.02820v1
[13] https://raw.githubusercontent.com/mlresearch/v267/main/assets/bernasconi25b/bernasconi25b.pdf
