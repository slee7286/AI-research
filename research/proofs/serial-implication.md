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

## Where direct application fails

**1. Fix the law, not the route.** Let $M$ be a uniform $m$-subset of the $T$ labels, $X_t=1_{t\in M}$. Report both losses at the end of round $b_t=T$ for $t\in M$ and $b_t=t$ otherwise. Independently choose a fair sign $H$, then independent signs $d_t$ given $H$, independent of $M$, with mean $H\delta$, $\delta=1/(16\sqrt m)$. Losses are $((1+d_t)/2,(1-d_t)/2)$. Everything is drawn before play. No choice involves an algorithm.

At $k=m$, conditioning the Lemma 9 indicators on total $m$ gives this subset by equal weights. An expectation in (6) does not survive conditioning by fiat. Without conditioning, even the all-long event has positive mass. There the full graph has no edges, so only singleton orders exist and $UB=T>2\sqrt T$. For the fixed-size law the physical graph has $S_t=\{s:b_s<t\}$. Its unmarked labels form one order, and the $m$ marked singletons cover the rest. Extend each order to a maximal one; use its original indicator with zeros elsewhere and add indicators sharing a row. The columns sum to one and triangle inequality bounds the objective in (3) by $\sqrt{T-m}+m\le2\sqrt T$.[2] This works even when $T\in M$: the last report is then indistinguishable from an immediate one. We use the graph **before** imposing the learner's information restriction.

**2. A legal violation of the last bound in (5).** Use the first copy until its first missing return or its $m$-th use, whichever comes first, then open a fresh copy at every round. Always play expert one. Let $J$ be the set of labels assigned to the first copy. In the event $J=\{1,\ldots,m\}$, precisely the first $m-1$ returns are required to have been immediate; the $m$-th is unrestricted. This event has positive mass since $T-m\ge m-1$. Consequently

$$
 \Pr(M\cap J=\varnothing\mid J=\{1,\ldots,m\})
 =1-\frac{m}{T-m+1}>\frac12=1-\frac{|J|}{2m}
 \quad\text{on this event}.
$$

At $m=16$ this is $225/241$. Even with independent marks the conditional probability would be $1-1/m$, not $(1-1/m)^m$. Thus the assignment step fails **even at the packing capacity**, not merely because serial copies may run longer. Every fixed-size table here satisfies the cap from step 1. This refutes the conditioning argument, not a regret theorem.

## The short deduction

**3. Count marked short decisions first.** Take any legal learner and fix its input-independent tape. Assignments are functions only of time, earlier assignments, the tape and arrival labels through the preceding round. No advance information, cross-copy loss signals (including actions or tape position), or action-dependent reports are allowed. A copy may resume only after its last report. Thus for $t\le n=\lfloor T/2\rfloor$ the number $K_t$ of prior local pairs on the selected copy is fixed by $X_{<t}$; even saving a free copy or opening a new one while others are free is allowed. Write $A_t=1_{K_t\le16m}$.

The added estimate is serial: a mark on a long history retires that copy through round $T$, consuming more than $16m$ distinct earlier uses. Because each round belongs to just one copy, the charges cannot overlap. Pathwise $\sum_{t\le n} X_t(1-A_t)\le n/(16m)$. By symmetry the expected total marks there are $n/m$. Hence

$$
 \frac{15n}{16m}\le \mathbb E\sum_{t\le n} X_t A_t
 =\sum_{t\le n}\mathbb E\left[A_t\frac{m-\sum_{i<t}X_i}{T-t+1}\right]
 \le\frac{2}{m}\,\mathbb E\sum_{t\le n} A_t.
$$

Only the **upper** bound on the conditional probability is needed. With all first $m$ labels marked (a possible table) the next probability is zero; using $1/m$ conditionally would be false. Even there the argument holds in aggregate. We obtain at least $15n/32\ge T/5$ short decisions in expectation, since $15(T-1)/64-T/5=(11T-75)/320\ge0$. This does not bound the final ranks or require every table to have that many short decisions.

**4. Transfer the test, not the degree condition.** Only now condition on the full mark set as well as the tape. This fixes selected indices independently of $H$ and all signs, not the values seen. The selected copy can replay its own history from those indices' signs and the fixed loss-independent data. One pair is exactly one sign. Therefore, at each short time the decision is a test based on $j=K_t\le d=16m$ other signs. Appendix D.1 uses $1/(4\sqrt{\max(1,d)})$, exactly our $\delta$.[9] Do not assume all degrees are bounded or condition on favorable loss values.

For a mixture, sample an expert using an independent coin. Expert two guesses $H=+1$ and expert one guesses $H=-1$. Under the fair product reference $Q$, the two likelihoods $\Lambda_h=\prod_{i=1}^j(1+h\delta z_i)$ on the observed signs $z_i$ satisfy $\mathbb E_Q\Lambda_h^2=(1+\delta^2)^j$. The equal prior remains fair. By (19), bounding a maximum by the Euclidean norm and using Jensen,[9]

$$
 \Pr(\widehat H=H\mid M,\text{tape})\le\tfrac12\mathbb E_Q\max_h\Lambda_h
 \le\sqrt{(1+\delta^2)^j/2}\le\sqrt{e^{1/16}/2}
 \le\sqrt{8/15}<3/4,
$$

using $e^x\le1/(1-x)$ for $0\le x<1$. This includes zero observations. Given $H$, the current sign remains fresh, so excess over the **one fixed expert matching** $H$ is in expectation $\delta$ on an error and zero on a match. Thus every short decision costs at least $\delta/4$ in expectation, and every other decision, including the second half, costs at least zero in expectation. Hindsight has no greater total loss than that expert on every realization. Sum and average over the table and tape to get $(T/5)\delta/4=T^{3/4}/320$. This is incurred regret, not a sum of upper bounds.

## Independent backward check and decision

Start with a learner's expected regret over its tape on each fixed input. To force at least one such value above or equal to the target, it suffices to bound the average under the same finite input law. It need not be the same input for different learners. To check that average, replace hindsight by the hidden expert, then condition on timing and tape only. Two separate calculations check the needed factors:

- **Error.** For the two conditional $j$-sign laws $P_+,P_-$, the affinity $a=\sum_z\sqrt{P_+(z)P_-(z)}=(1-\delta^2)^{j/2}$ by multiplication. Factoring the difference of masses as a product of the sum and difference of square roots and applying Cauchy–Schwarz gives total variation at most $\sqrt{1-a^2}\le\sqrt{j\delta^2}\le1/4$. Under equal priors even choosing the larger mass at every outcome errs with probability $(1-\mathrm{TV})/2\ge3/8$. So $1/4$ suffices without a degree assertion.
- **Frequency.** Fix the tape. Count pairs $(M,t)$ with $t\le n$ short and marked. Move that mark to any later unmarked slot; there are at least $T-n-m+1$ choices. The decision is still short because its preceding public history did not change. Each unmarked-short pair has at most $m$ preimages with swaps (pick the moved mark). Including the original marked pairs, the number of short pairs is at least $(T-n+1)/m$ times the marked-short count. Uniform set weights and the disjoint charge give at least $(T-n+1)15n/(16m^2)\ge15n/32$ in expectation. No positive lower hazard or simultaneous placement enters this count.

**Decision: short synthesis, not direct coverage.** The packing precedent supplies the random-duration idea; the serial rank count replaces its conditional bin estimate. The decision test and comparator conversion are inherited. The cap uses the existing program. This simplifies the [earlier depletion argument](selected-view-hazard.md) without changing the [theorem](../paper/colt/chain-retirement.md#a-lower-bound-for-randomized-routing). The two checks are alternate derivations by the same integrator, not peer review or formal verification. No novelty conclusion follows. An earlier serial count or a direct isolated-regret theorem could remove the remaining credit; pooling would break the view reduction and is outside the claim.

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[7] https://arxiv.org/pdf/2408.13178v1
[9] https://arxiv.org/pdf/2612.33697v1
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
