# From hidden durations to short local histories

**Question.** Can the two cited proofs simply be applied in sequence? Fix any integer $m\ge16$, $T=m^2$. We want **one** oblivious law on feedback times and complementary binary losses, supported on physical graphs of cost $UB(S)\le2\sqrt T$, that forces expected regret at least $T^{3/4}/320$ for **every** randomized isolated learner against the best fixed expert. This is a comparison of proof steps, not a priority search. See the [edition checks](../experiments/colt-serial-implication-audit-sources.json).

## What the proofs give

**Packing.** In Mellou, Molinaro and Zhou, *The Power of Migrations in Dynamic Bin Packing*, v1, PDF p. 2 (printed 1), Figure 2 chooses a long job per bin **after** placement.[7] The randomized construction is different. Appendix D, Lemma 9, PDF p. 26 (printed 25), specializes Appendix A, Theorem 3, PDF p. 22 (printed 21), to $k=1/s$ and no migrations: $k^2$ simultaneous jobs of size $s$, independently long with probability $s$.[7]

Equation (4) bounds expected offline active time. Before (5), the set $J_i$ assigned to bin $i$ at arrival is independent of the durations. Thus the chance of no long job given $J_i$ is $(1-s)^{|J_i|}\le 1-s|J_i|/2$, using capacity $s|J_i|\le1$.[7] Summing gives at least $k/2$ affected bins in expectation in (6), not the number of decisions made with little information.[7]

**Prediction.** In Li and Li, *The Direction of Feedback Can Determine Online Learnability*, v1, PDF pp. 1–2, (1), the graph is fixed and known. A decision uses its prescribed gains and private randomness; $g=1-\ell$ preserves regret.[9] The view cells and their optimization (pp. 5–6, (3)–(5); p. 15, (10)) are for fixed observation sets.[9] But Appendix D.1, p. 22, (19) and the following two-expert calculation operate on **one decision**, even allowing up to $d$ adaptive queries to other rounds. A new query consumes a fresh draw conditional on the hidden expert, and repeats reuse it.[9]

**Interfaces.** Gatmiry and Schneider, COLT 2024, §3.2, PDF p. 6, (3), define the maximal-order program used for the cap.[2] The discovery lead, Quanrud and Khashabi, pp. 2–3, Theorem 2.1, updates one projected point with delivered gradients. It does not require isolated copies.[11]

Here E means explicit in the indicated proof, D an immediate deduction under the stated substitution and M a missing target premise or conclusion. The last column names the obligation, not an assumption that the transfer works.

| Requirement | Packing [7] | Prediction [9] | What must still be checked |
|---|---|---|---|
| Order of choices | E: Lemma 9 law independent of algorithm; not Figure 2 | E: common prior at query cap $d$ | One joint law before any router or tape |
| Exactly $m$ held labels | D: condition on total $m$ at $k=m$; M: preserving (6) | M: signs, not delays | Reprove with sampling without replacement |
| Decision then return | E: all assigned at zero; M: serial reports | E: prescribed neighbors; M: assignment process | End-of-round releases; no current mark at assignment |
| Routing information | E: no duration information at placement; M: adaptive reuse | M: no causal router in (1) | Selected rank predictable from past arrivals and tape |
| Access to losses | M: no losses | E: bounded observations in (19); M: many such views | Count decisions, not bins; exclude relay |
| Comparator | E: offline repacking; M: expert | E: one hidden expert then hindsight | Same comparator across selected and other times |
| Incurred regret | M: active time | E: conditional experiment gives expected cost per bounded decision | Justify selection and control all omitted terms |
| Pointwise physical cost | M: (4) is an expectation | M: (19) has no such guarantee | Give feasible weights for (3) on every table |

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[7] https://arxiv.org/pdf/2408.13178v1
[9] https://arxiv.org/pdf/2612.33697v1
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
