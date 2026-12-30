# One adversary law for every isolated router

30 December 2026 · [Decision](../experiments/colt-oblivious-routing-dual.md) · [Paper](../paper/colt/chain-retirement.md)

The distributional criterion is exact. It does **not** supply a hard distribution. The order matters: a prediction rule can be optimized separately at every view, but the routing rule must be a single causal policy across all inputs of the law. Choosing a bad input separately for each realization of a private tape would prove less.

## 1. Inputs and comparisons

Fix a positive integer horizon $T$ known to the learner. A state $z=(b,\ell)$ specifies a table of integers $s\le b_s\le T$ and both losses $\ell_t=(\ell_{t1},\ell_{t2})\in\{0,1\}^2$ at every round. The vector for $s$ arrives with its label at the **end** of $b_s$. There are no advance signals. The full graph is $S_t(b)=\{s:b_s<t\}$. It is transitive: if $r\in S_s$ and $s\in S_t$ then $b_r<s\le b_s<t$. Delaying anything beyond $T$ would be equivalent to delivery at its end for this game: no preprediction history or edge changes. This uses the absence of advance signals and the fact that losses count even if not yet observed.

Use the full-graph program of Gatmiry and Schneider, §2.2 p. 5 and §3.2 (3) p. 6: one nonnegative row per maximal order, supported on that order; column sums one; minimize the sum of row Euclidean norms.[2]
An order sees all earlier members at every later member. Define the finite state set

$$
 \Omega_{T,C}=\{z: UB(S(b))\le C\sqrt T\}.
$$

The cap is **pointwise**, on the input, not on the copies' graph. The triangle inequality applied to the sum of rows gives $UB\ge\sqrt T$; equality holds for immediate feedback by the one full order. Hence take $C\ge1$ (a smaller cap allows no input). The law may correlate delays and losses arbitrarily.

**Scope of the controls.** Gatmiry and Schneider give the learner the graph (p. 1, Algorithm 1 p. 7). Corollary 8 p. 10 gives a graph-specific upper guarantee of order $UB(S)\sqrt{\log K}$ for $K$ experts, and Theorem 15 p. 17 gives a worst-case lower bound $UB(S)/50$ for transitive graphs.[2]
This justifies the comparison, not a transfer to a learner choosing what it can observe. In particular the latter theorem applied to the physical graph does not produce the desired separation, and a different local graph and loss sequence for each tape would not fix it.

Joulani, György and Szepesvári's BOLD (Algorithm 1 and text around (1), p. 4) picks a free instance, creating one only when necessary; feedback goes to its issuer. The proof of Theorem 1, footnote 2 p. 5, uses delay-determined lists.[10]
Here an extra opening is always allowed. We specify isolation and full-vector feedback as hypotheses, not as consequences of every implementation of that wrapper.

The proposed search lead is Curbelo's *Online coloring of short interval graphs and two-count interval graphs*.[11]
In v1 §1 pp. 1–2, the online rule uses the presented subgraph and earlier colors; competitiveness compares color count to the chromatic number.[12]
It supplies neither a loss experiment nor a best-expert comparator. Discard it for the reduction. A direct prior theorem for the randomized delayed problem remains unverified.

**Closest prior implication.** Li and Li v1 matches the live PDF byte for byte.[9][14]
Their graph is known, and the visible gain set for each round is specified before choosing a policy (pp. 1–2, (1)).[9]
Their Proposition 4 and (3) on p. 5 optimize over cells, (4)–(5) on p. 6 already give the conditional-mean formula for two experts and signs, and Appendix A (10) p. 15 uses one prior over binary arrays against deterministic decision tables.[9]
For one fixed table and route, the timing is constant and the visible sets are the earlier labels on each copy. With gains $1-\ell$, the gain difference is the negative loss difference. Thus the fixed-view calculation is inherited; one need not round to signs here. The first added step is to put **all** legal causal routers in a single game before taking the prior. The state includes the unknown table, and the partition into views depends on the router. We can average predictions at a fixed view but cannot replace a mixture of different routers by the average action of a single fixed graph. The result below is a short adaptation, not a priority claim.

## 2. The learner and its pure policies

At round $t$, the public record consists of time, previous assignments, and each past batch of returned labels through $t-1$ (including empty batches). It carries no returned values or predictions. The router, using this record and possibly a private tape, irrevocably selects a free copy or creates a new one. A copy is free precisely when its last label has returned. Name copies in creation order, so at most $T$ are needed. Renaming does not remove information: a rule's internal names can be reconstructed from the tape and this history. The names cannot convey another copy's losses.

For a deterministic router $r$, let $V_t^r(z)$ include that public record, the selected copy and the earlier labeled loss **pairs** of that copy. All those pairs are available by legality of reuse. The prediction may depend only on this view and an input-independent private tape, possibly shared by the router and all copies. No action, observed loss of the learner, mutable state, or tape position influenced by a different copy's losses is communicated. This is a functional information restriction. Public delivery timing itself can be informative under a joint law.

A prediction is a distribution on the two experts, charged its linear loss, or a sampled expert with the corresponding expected loss. Feedback is independent of actions. Regret $R$ subtracts $\min_i\sum_t\ell_{ti}$ **once**. A pure policy consists of a deterministic legal router and a deterministic expert choice at every time and reachable view. Complete missing histories legally, for example by opening a new copy and predicting expert one. Both history spaces are finite. Let $\mathcal P$ be the finite set of such policies.

**Equality of achievable expected regret vectors.** Fix the entire tape before the input is revealed. At the first decision there is no history. Inductively, agreement of two public prefixes forces the same routing choice, with the next public batch supplied by the table alone. For the same local view, all earlier local views of that copy are recoverable by restricting timestamps and assignments. Thus its earlier private actions and state can be replayed with the fixed tape. It cannot respond differently to losses hidden outside the view. Null exceptions to legality over the finite input set can be discarded simultaneously.

For fixed tape the resulting predictions may still be continuous weights. Store the weights as a table on views. Independently preselect a pure expert at each entry using those weights. The sampled choices do not alter any view or route. Even if the original learner tracked past weights internally, the table was computed by replaying its original choices, not the replacements. Each fixed input therefore retains every marginal expected loss, and its comparator is untouched. Averaging over the original tape gives one mixture on $\mathcal P$ with the same expectation vector on **all** inputs. Conversely, sample a pure policy once from any mixture before play. A shared input-independent seed selects the policy; each component reads only its permitted arguments. This implements the mixture without a loss channel. Independent compulsory seeds or public action histories would require another argument.

## 3. Exchange the quantifiers

Write $M_{pz}=R(p,z)$ and $v=\min_{x\in\Delta(\mathcal P)}\max_{z\in\Omega_{T,C}}\sum_p x_p M_{pz}$. For every real $a$,

$$
 v\ge a\quad\Longleftrightarrow\quad
 \exists\nu\in\Delta(\Omega_{T,C})\quad\forall p\in\mathcal P:\quad \mathbb E_\nu M_{pz}\ge a.
$$

The reverse implication follows by averaging over $x$, then taking one input at least as bad as its average. That input may depend on the mixture but not on the sampled policy.

For the other direction take the compact convex hull $K$ of the rows, the set of randomized regret vectors by §2. If $v\ge a$, for $\epsilon>0$ choose $y\in K$ minimizing $\sum_z (y_z-a+\epsilon)_+^2$, where $u_+=\max(u,0)$. Its value is positive since some coordinate of every vector is at least $a$. Set $w_z=(y_z-a+\epsilon)_+$. The right derivative on the segment from $y$ to any row $M_p$ is nonnegative, so $w\cdot M_p\ge w\cdot y\ge(a-\epsilon)\sum_z w_z$. Normalizing gives a probability vector working for all rows at $a-\epsilon$. Along $\epsilon\downarrow0$ take one convergent subsequence in the finite simplex. The limit works at $a$ for every row. This proves finite minimax here including equality at the threshold; no graph or tape is resampled during play.

## 4. Solve the prediction problem, not the routing problem

Fix a law $\nu$ on this state set and **one** deterministic router $r$ chosen knowing the law. Define

$$
 d_t=\ell_{t1}-\ell_{t2},\qquad
 A_r(\nu)=\sum_{t=1}^T\mathbb E_\nu\big|\mathbb E_\nu[d_t\mid V_t^r]\big|,
 \qquad B(\nu)=\mathbb E_\nu\Big|\sum_t d_t\Big|.
$$

Encode choosing expert one as $u_t=+1$ and two as $-1$. Twice the incurred loss is $\ell_{t1}+\ell_{t2}+u_t d_t$. Twice the hindsight minimum is $\sum_t(\ell_{t1}+\ell_{t2})-|\sum_t d_t|$. Thus the learner minimizes expected regret by choosing the **opposite** sign to the conditional loss difference at each view. Either expert works for a zero mean; null cells do not matter. The choices can be made simultaneously since no prediction changes any future view, route or reporting law. The fixed-router minimum is $(B-A_r)/2$. Then §3 gives the exact value

$$
 2v=\max_{\nu\in\Delta(\Omega_{T,C})}\left[B(\nu)-\max_{r\ \mathrm{legal,\ deterministic}}A_r(\nu)\right].
$$

There is one maximum over entire routers, not separate choices per state, time or realized delivery table. For example, a router that knows the law still cannot choose different actions on two identical public prefixes. Each contribution to $A_r$ is the sum over view cells $D$ of $|\sum_{z\in D}\nu_z d_t(z)|$, continuous even at disappearing cells. All extrema are attained. No computational efficiency is asserted.

**Exact remaining question.** Do there exist $c>0$, $C\ge1$ and $m_0$ such that for every integer $m\ge m_0$, $T=m^2$, there is a law $\nu_m$ on the capped states with

$$ B(\nu_m)-\max_r A_r(\nu_m)\ \ge\ 2cT^{3/4}? $$

By §§2–4 this is equivalent, with the same constants, to: at every such horizon, for every allowed randomized learner there exists a single capped input fixed before its coins forcing expected regret at least $cT^{3/4}$. The law may change with the horizon, not the response. A high chain cost, a small **average** graph bound or one router with small prediction advantage is insufficient. A successful response against a particular law only rules out that law at the tested threshold.

## 5. Direct checks independent of the sign rule

For a prescribed legal router, group positive-mass inputs by the actual view at each round. For cell $D$ write $L_i(D)=\sum_{z\in D}\nu_z\ell_{ti}(z)$. A constant mixture on that cell cannot improve on $\min(L_1(D),L_2(D))$. Taking a minimizing expert there realizes that minimum. Add these **unnormalized** minima and subtract $\sum_z\nu_z\min_i\sum_t\ell_{ti}(z)$. This is direct optimization, with no signed action or minimax interchange. Expanding $2\min(x,y)=x+y-|x-y|$ in the two places cancels the sums of both losses, recovering $(B-A_r)/2$ with the same conditioning as above.

**The two-round control.** Repeat the same fair pair, either $(1,0)$ or $(0,1)$, on both rounds. Both reports are immediate, so the graph has one full order, $UB=\sqrt{2}$. One expert loses zero throughout either state. In round one there is one cell with loss masses $(1/2,1/2)$. In round two reuse splits this into $(1/2,0)$ and $(0,1/2)$, costing zero; a fresh copy sees just the first-round timing and its own assignment, leaving one cell with cost $1/2$. Optimized regrets are therefore $1/2$ and $1$. The signed calculation has $B=2$, with $A_r=1$ under reuse and zero for fresh. Restricting the learner to the second routing choice would double the certified value for this law. The check is at $T=2$, not an asymptotic example; appending immediate all-zero pairs embeds the comparison at square horizons with $UB=\sqrt T$ and unchanged regret.

**Checks on the information set.** If the first label arrives at the end of round two it cannot be used or routed back to at the second prediction. Observing another copy's first vector would instead let the fresh copy match reuse on the repeated pair. Even replacing visible pairs by differences can be wrong. Give equal probability to the paths $((0,0),(0,1))$ and $((1,1),(1,0))$ with immediate reuse. The first difference is always zero but the pair identifies the winner in round two. The first-round expected loss and expected comparator loss both equal $1/2$. The true optimized regret is zero, versus $1/2$ if only the difference is retained. Neither change of oracle is a counterexample.

**Exact reproduction.** Run the following Python 3 standard-library block. The last loop independently enumerates deterministic entry and continuation decisions without using the grouping routine. The columns are router, total cells, pure prediction tables, expected comparator loss, $B$, $A_r$, minimum expected regret. Enumeration checks this control only.

```python
from fractions import Fraction as F
from itertools import product

# The same fair loss pair is repeated. Delivery at the end of each round.
law = [((v, v), F(1, 2)) for v in ((0, 1), (1, 0))]
for mode, route in [('reuse', (0, 0)), ('fresh', (0, 1))]:
    cells = {}
    best = spread = 0
    for losses, mass in law:
        totals = tuple(map(sum, zip(*losses)))
        best += mass * min(totals)
        x, y = totals
        spread += mass * abs(x-y)
        for t, (ident, pair) in enumerate(zip(route, losses)):
            # Timing is constant. t is zero-based, so exclude the current label.
            local = tuple((s, losses[s]) for s in range(t) if route[s] == ident)
            view = (route[:t+1], local)
            cells.setdefault(view, []).append((mass, pair))
    by_cell = advantage = 0
    for group in cells.values():
        by_cell += min(sum(w * pair[a] for w, pair in group) for a in range(2))
        advantage += abs(sum(w * (u-v) for w, (u,v) in group))
    # Independently list the actions: one at entry and one per possible second view.
    regrets = []
    for table in product(range(2), repeat=(3 if mode == 'reuse' else 2)):
        first, *second = table
        total = 0
        for (v, w), mass in law:
            index = int(mode == 'reuse' and v == (1, 0))
            total += mass * (v[first] + w[second[index]] - min(a+b for a,b in zip(v,w)))
        regrets.append(total)
    assert min(regrets) == by_cell-best == (spread-advantage)/2
    print(mode, len(cells), len(regrets), best, spread, advantage, min(regrets))
```

```text
reuse 3 8 0 2 1 1/2
fresh 2 4 0 2 0 1
```

Written level 2. Analytical derivation and independent calculations by the same integrator, not a machine proof or external audit. See the [edition and control receipt](../experiments/colt-oblivious-routing-dual-sources.json).

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[9] https://arxiv.org/pdf/2612.33697v1
[10] https://proceedings.mlr.press/v28/joulani13.pdf
[11] https://arxiv.org/html/2412.17193v1
[12] https://arxiv.org/pdf/2412.17193v1
[14] https://arxiv.org/pdf/2612.33697
