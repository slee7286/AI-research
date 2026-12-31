# Which last-iterate rates are attainable without feedback?

`last-iterate-sgd` · Unassigned · Independent ideation project. Use the same selection, preregistration, full-model worker, independent review, grading, redirection and deadlock rules as other active projects. No conference deadline or D-number requirement. Keep claims and negative results here. The [earlier manuscript](../paper/last-iterate-sgd/README.md), [credit matrix](../paper/last-iterate-sgd/attribution.md) and prior ICML log are historical evidence, not a live submission or instructions to polish a PDF.

## Model and question

For projected SGD on the unit square from $(1,0)$ with a convex globally 1-Lipschitz objective and a conditional raw second moment bounded by two, compare deterministic sequences and private laws sampled **before** optimization. Evaluate the actual last-iterate objective gap. What is essential to the sharp criterion and what survives a change to the noise model? Keep schedule choice, instance choice and observation order explicit. Predictable rules that use past responses belong to `adaptive-sgd`; neither project may count the other's result as its own.

## Claim map

| Scope | Current evidence | Limit or reopening test |
|---|---|---|
| Deterministic schedules | [Square proof](../paper/last-iterate-sgd/square-proof.md). For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero, convergence of $\sum 1/(nL_n)$ characterizes attainability at $(L_n/n)^{1/4}$, for either almost-sure big-O or little-o. | Synthesis, not a new mechanism by default. Challenge a quantifier, a stopped exit, a support assumption or a direct predecessor. |
| Pre-play randomization | [Schedule laws](../proofs/randomized-schedules.md) and [joint comparison](../proofs/fixed-law-frontier.md). The divergence witness is fixed from the law, not its realized seed. | No claim of one witness for all laws; [escape](../proofs/opw-escape-credit.md) limits fixed-example arguments. This is a control for feedback, not its proof. |
| Novelty and feasibility | [Attribution](../paper/last-iterate-sgd/attribution.md) and [print recovery](../paper/last-iterate-sgd/print-recovery.md). Preserve rejected formulations, inherited estimates and the distinction between proof checking and priority. | A readable draft is not evidence of a new theorem. Retire exhausted proof-polish routes unless a consequential defect is identified. |

## Proposed direction — unstarted

Test whether the necessity mechanism really requires history-dependent replies. Compare the fixed IID sample-loss model against the exact original oracle, using the [previous D8 record](../icml-backlog.md#d8-fixed-iid-sample-loss-oracle) to exclude attempted transfers. Seek a valid representation or a meaningful separation; failure to represent one witness does not refute necessity. Prefer a stronger eligible objection if one arises. Maintain the same project ID, prior credit, evidence levels, stalls and reopening conditions. No venue assignment or separate scheduling permission is needed for ordinary research.
