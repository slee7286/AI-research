# Which copy restrictions does a delay reduction impose?

[Registered question](../experiments/colt-reduction-interface-audit.md) · [Edition and search record](../experiments/colt-reduction-interface-audit-sources.json) · [Manuscript](../paper/colt/chain-retirement.md#regret-of-isolated-copies) · 29 December 2026. Page references count PDF pages from one.

**Decision.** Keep a concrete implementation, not a claim about every implementation. The crucial distinction is between choosing independently of previous predictions and choosing the same copy on every run with the same arrivals. The first condition alone does not imply the second. A proof footnote uses the stronger property. This leaves universal attribution unresolved, not refuted. The other audited specifications change the problem or the use of feedback.

## 1. What has to transfer

At each $T=m^2$, integer $m\ge2$, fix the learner first. A label $s$ brings a binary loss pair at the **end** of $b_s\in\{s,\ldots,T\}$. The public history before $t$ consists of time, earlier assignments and the sets of labels delivered at each end through $t-1$, including empty sets. It excludes values, advance notice and prediction messages. Number copies by creation. The two tests are:

1. The next assignment is an irreversible deterministic function of this history, with reuse only after the last report. Compare runs even with **different** losses and tapes.
2. Given this history, the copy's own earlier vectors and the same input-independent tape, its prediction agrees across runs. Sharing an exogenous tape is not sharing the results of other calls.

Only then invoke the [existing isolated-copy proof, §§1–5](shared-depth-regret.md): one table and one binary array per learner and horizon, both fixed before the tape, give expected regret at least $T^{3/4}/(2\sqrt 3)$ against one best fixed expert, with full-graph $UB\le2\sqrt T$. This audit imports that statement; it does not infer a lower bound by summing regrets against different winners.

## 2. BOLD: a matching implementation and a stronger proof invariant

Joulani, György and Szepesvári, ICML 2013, PMLR 28(3):1453–1461, §2 Fig. 1 (p. 2), §3.1 Algorithm 1 (p. 4) and Theorem 1 (p. 5), align with the corresponding passages of arXiv:1306.0686v2, including footnote 2.[20][5][4]

**Protocol.** Fig. 1 presents side information, calls for a prediction, schedules feedback and only then exposes the set of time-stamped values. Section 2 allows zero lag, out-of-order returns, a singleton side-information space, full reward-function feedback and a hindsight static comparator.[5]
Take $n=T$, constant context, predictions in the two-action simplex, rewards $1-\langle a,\ell_s\rangle$ and the two constant vertex policies. The full reward function and pair determine each other by evaluation at the two vertices. Subtracting actual reward from the best fixed reward gives exactly learner loss minus the smaller cumulative expert loss. Set $\tau_s=b_s-s$. Every fixed table qualifies, including simultaneous returns at $T$. No current or future lag is supplied to the learner.

Theorem 1 assumes a non-delayed Base regret bound and independence of each lag from the corresponding prediction; the nondecreasing concave bound vanishing at zero is defined on p. 4, while the IID delay hypothesis of Lemma 2 is separate.[5]
Fixed delays are independent of predictions. The class is nonempty even under the bound requirement: a Base predicting the first vertex always has the valid, if loose, certificate $f(x)=x$ for losses in the unit interval. The interface argument does not use that choice or require a linear rate.

**Calls.** Under the free/busy definition, Algorithm 1 selects before seeing the current batch, reuses a free instance if possible and creates one only if all are busy. The selected Base receives the context and supplies the prediction. Each pair $(s,h_s)$ in the batch updates the instance used at $s$.[5]
Thus the wrapper handles values for dispatch; it is not literally blind at that point. Each busy copy has only one outstanding report. Even in a batch the destinations are distinct. With private states and fixed per-copy random streams the order of those updates cannot change a prediction.

**Positive induction.** Fix least creation index among free copies, a fresh local Base state on creation and only the indicated calls. Initially no instance exists. Equal public histories give the same pending labels and destinations, hence the same busy set, least free index or next new index. Adding the new pending label and then deleting the end batch preserves agreement, including when the new label returns immediately. That batch cannot change the assignment just made. For prediction, fix the tape and compare two calls with the same public history and earlier local pairs. From initialization the sequences of context calls and own updates coincide. Induction through these calls gives equal local states and outputs. No invocation on another copy can change this state. The retirement recursion is therefore independent of predictions and randomness; changing the binary array does not reroute it. The fixed-array averaging step in the imported proof is over prediction randomness, not a new input for each seed.

## 3. Why the scope matters

**Selection line alone.** Algorithm 1 says to pick a free instance “independently of past predictions”.[5]
Test only that predicate on a legal table: $T=4$, $b=(1,3,3,4)$, all losses zero. Copy A is created at 1 and reused at 2. At 3 it is still busy, so B is created. Both labels 2 and 3 arrive after prediction 3. At 4 both copies are free. Use least index except at this final tie, where an independent fair bit chooses A or B. The bit has not been used before. With the constant Base even statistical independence from earlier predictions is automatic. The history before 4 is identical, but A's list is either $(1,2,4)$ or $(1,2)$. This refutes determinism **from the selection predicate alone**. It does not show that the bit is permitted by the whole specification. It is not evidence of smaller regret.

**Separate reading from prose and theorem.** The prose above Algorithm 1 forces reuse before creation. Equation (1) fixes the number of copies from peak pending load. Theorem 1's proof additionally says in footnote 2 that $L_j$ “is a function of the delay sequence” and excludes dependence on predictions, in justifying oblivious subsequences.[5]
The count does not fix the lists: in the example it is two in either case. The literal list assertion does fix them, excluding that bit. It is presented as a consequence, not as an extra tie instruction in the algorithm or a separately enumerated assumption of the theorem.[5]

In fact, for this protocol the literal assertion **uniform over losses and tapes** suffices for the routing test. Compare two histories with the same arrival labels and times so far. Keep their respective losses and tapes, but complete the delays identically: preserve delivered labels, move pending labels to $T$, and use immediate delivery on future labels. These are legal completions even at $t=T$. By causality neither execution changes through the choice at $t$; Fig. 1 gives no advance signal. On the common completed table, equality of every list forces equality of the index containing $t$. Conversely, deterministic arrival-only routing fixes the lists by induction. Conditioning on a routing seed before declaring the lists fixed would not prove this equivalence across seeds.

The ordinary black-box interpretation gives the second test via the call induction above. There is no affirmative license here for extra loss messages, shared writable learner state or advance delays. Nor did the two readings identify an express randomized tie exception to the list assertion. A random tie satisfies the weaker line but violates the stronger invariant. We cannot certify either universal compliance or an expressly compliant exception under both readings. Stop at the documented implementation. A specification resolving the tie rule across tapes and the complete Base interface would permit reassessment.

**Boundary check: the tie example is not the hard table.** In the table holding precisely multiples of $m$ until $T$ and delivering all others immediately, just before $t=qm+j$ ($1\le j\le m$) the $q$ earlier multiples are still pending. At $j=1$ all $q$ earlier copies are busy and the next must be created. At each subsequent $j$ just that newest copy is free. Induct on blocks: its $m$-th assignment keeps it busy until the end, even in the final block where the last lag is zero. Equivalently the current pending count is $q$, also the peak so far, and (1) gives $q+1$ copies including the assignment at $t$.[5]
Thus the least-index implementation's retirement recursion produces this fixed table for every square horizon. Tie freedom on other inputs does not demonstrate an escape on this one. Forced choices here do not certify the all-histories requirement or exclude a separate prediction channel. No named universal corollary is inferred.

## 4. Other specifications

**Bernasconi et al. — incompatible delays.** The supplied arXiv:2510.02820v1, §§2.1 and 4.1, pp. 4–5 and 8–9, Corollary 4.4 p. 11, corresponds to ICML 2025, PMLR 267:3899–3919, pp. 3, 5 (Algorithm 2) and 6. The delayed-feedback discussion cites Joulani et al. on p. 2; the proceedings reference is on p. 11.[2][25][33]
Equation (1) allows two actions and the best fixed action at horizon $T$, but the adversary's loss multiset is uniformly permuted and the specified lag $d$ is known and fixed.[33]
The algorithm trains on draws from pooled earlier observations, samples test actions according to training frequencies and buffers blocks by $d$ steps; the prose discards buffer observations. These are not assignments to waiting copies.[33]
The remark about extensions to random or unknown delays is not such a protocol.[2][33]
Even allowing clipping at $T$, an immediate first label forces zero fixed lag, inconsistent with holding label $m<T$ to $T$. Random-order expectation is also not the target fixed-array expectation.

**Shibukawa et al. — incompatible delays or reuse.** NeurIPS 2025, §2.1 p. 4, §§4–4.2 pp. 9–10, compares decoded target loss with a fixed linear predictor's surrogate loss. Assumption 4.1 relates those losses. Two labels alone do not identify that comparator with our better expert.[38][39]
The fixed-delay variant uses $D+1$ independent deterministic Base instances (OGD here), selecting by remainder modulo $D+1$; decoding can be randomized. The proof of Theorem E.4, p. 25, partitions by those residues.[39]
Algorithm 3 lines 2–6 predict from and then update index $r_t$, whereas p. 4 names the returned label $y_{t-D}$ for $t>D$.[39]
For $D>0$ those residues differ. Do not silently repair dispatch: even the intended separate-residue interpretation fails the fixed-lag test above. For **variable** delays Appendix G, Algorithm 4 and Theorem G.2 (p. 30) instead use SOLID: one state predicts, consumes the arriving batch in observation order and generates the next prediction.[39]
It reuses the same instance at $m+1$ with label $m$ still pending. No tie choice is needed. These algorithm checks correspond to arXiv:2502.18709v3 pp. 10, 25 and 30; use the proceedings for theorem hypotheses.[36][39]

**Nomula et al. — different feedback and loss.** The author-hosted IEEE INFOCOM 2026 paper, DOI 10.1109/INFOCOM59046.2026.11571740, uses a first-come, first-served offload queue (p. 3). Definition 12, (10)–(12) and Remarks 6–8 (p. 5) compare thresholds on a learner-generated queue history. Locally accepted tasks lack the mismatch observation.[32]
Section IV.B and Algorithms 1–2 (pp. 6–7) choose a free instance or create one, pass queue length and task data, and use random thresholds, exploration and pseudo-loss updates. The prose describes waiting on offload; Algorithm 2 lines 10–19 place the wait in the exploration branch and the proof of Lemma 3 (p. 8) allows immediate reuse when the threshold offload cost is known.[32]
Neither reading supplies arbitrary exogenous loss pairs on fixed labeled schedules. Even forcing one task per round and offloading all for observation cannot return remote result $m+1$ immediately ahead of result $m$ held to $T>m+1$ under that queue. The fixed-horizon Theorem 2 (p. 8) concerns queue regret, not our input class.[32]

These are interface checks, not audits of the other papers' upper bounds. Comparing prose and pseudocode was a second derivation by the same integrator, not an outside review. The conditional inductions are written arguments only. No priority conclusion follows from this bounded search.

## Sources

[2] https://arxiv.org/pdf/2510.02820v1
[4] https://arxiv.org/pdf/1306.0686v2
[5] https://proceedings.mlr.press/v28/joulani13.pdf
[20] https://proceedings.mlr.press/v28/joulani13.html
[25] https://proceedings.mlr.press/v267/bernasconi25b.html
[32] https://parimal.ece.iisc.ac.in/papers/2026/infocom.pdf
[33] https://raw.githubusercontent.com/mlresearch/v267/main/assets/bernasconi25b/bernasconi25b.pdf
[36] https://arxiv.org/pdf/2502.18709v3
[38] https://proceedings.neurips.cc/paper_files/paper/2025/hash/2567c95fd41459a98a73ba893775d22a-Abstract-Conference.html
[39] https://proceedings.neurips.cc/paper_files/paper/2025/file/2567c95fd41459a98a73ba893775d22a-Paper-Conference.pdf
