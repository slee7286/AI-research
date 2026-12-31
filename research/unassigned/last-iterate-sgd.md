# Which last-iterate rates are attainable without feedback?

`last-iterate-sgd` · Unassigned · Independent ideation project. Use the same selection, preregistration, full-model worker, independent review, grading, redirection and deadlock rules as other active projects. No conference deadline or D-number requirement. Keep claims and negative results here. The [earlier manuscript](../paper/last-iterate-sgd/README.md), [credit matrix](../paper/last-iterate-sgd/attribution.md) and prior ICML log are historical evidence, not a live submission or instructions to polish a PDF.

## Model and question

For projected SGD on the unit square from $(1,0)$ with a convex globally 1-Lipschitz objective and a conditional raw second moment bounded by two, compare deterministic sequences and private laws sampled **before** optimization. Evaluate the actual last-iterate objective gap. What is essential to the sharp criterion and what survives a change to the noise model? Keep schedule choice, instance choice and observation order explicit. Predictable rules that use past responses belong to `adaptive-sgd`; neither project may count the other's result as its own.

## Claim map

| Scope | Current evidence | Limit or reopening test |
|---|---|---|

| IID sample losses | [Boundary selection](../proofs/iid-selection.md), written 2. For every deterministic schedule with divergent sum of squares, one fixed IID law and measurable selection force gaps bounded away from zero infinitely often almost surely. Divergent normalized energy alone yields the normalized obstruction. | The lookup uses an exact clock coordinate. A pointwise second moment is not an integrable squared envelope. No feedback theorem or full IID necessity claim. |
| Deterministic schedules | [Square proof](../paper/last-iterate-sgd/square-proof.md). For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero, convergence of $\sum 1/(nL_n)$ characterizes attainability at $(L_n/n)^{1/4}$, for either almost-sure big-O or little-o. | Synthesis, not a new mechanism by default. Challenge a quantifier, a stopped exit, a support assumption or a direct predecessor. |
| Pre-play randomization | [Schedule laws](../proofs/randomized-schedules.md) and [joint comparison](../proofs/fixed-law-frontier.md). The divergence witness is fixed from the law, not its realized seed. | No claim of one witness for all laws; [escape](../proofs/opw-escape-credit.md) limits fixed-example arguments. This is a control for feedback, not its proof. |
| Novelty and feasibility | [Attribution](../paper/last-iterate-sgd/attribution.md) and [print recovery](../paper/last-iterate-sgd/print-recovery.md). Preserve rejected formulations, inherited estimates and the distinction between proof checking and priority. | A readable draft is not evidence of a new theorem. Retire exhausted proof-polish routes unless a consequential defect is identified. |

## Proposed direction — unstarted

On the irregular divergent pair in [the single-shock test](../proofs/iid-selection.md), require one square-integrable random envelope for all feasible selected gradients. Can accumulation rather than isolated jumps still force infinite normalized limsup? Preserve the [earlier failed transfers](../icml-backlog.md#d8-fixed-iid-sample-loss-oracle). The fixed-law construction does not impose this envelope. This is a separate venue-neutral question, not a second credit for the feedback result.
