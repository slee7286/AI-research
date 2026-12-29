# Group calibration with a fixed audit budget · UAI

## A finite-cohort baseline

Everyone has a known risk score, but whether an outcome was recorded may depend on the outcome itself. An audit can resolve some of the missing labels. For a prespecified group, which **signed** gap between its observed-and-hidden outcome average and its score average is consistent with the audit? We target the fixed cohort, not a new population, and do not infer the selection mechanism.

**Baseline, not a contribution.** Fix all scores in $[0,1]$, an arbitrary initial observation pattern and observed binary outcomes. Fix $K\ge1$ nonempty groups; individuals may belong to more than one. For every binary completion, every integer budget $0\le b\le M$ and every $0<\delta<1$, audit a uniformly random $b$-subset of the $M$ missing indices. The following intervals cover the gaps of **all** groups with probability at least $1-\delta$ over this one draw.

In a group of size $h$ with score sum $S$ and $k$ initially known positives, let $t$ of its $m$ initially missing labels be positive. If $r$ of the $m$ missing labels are audited and $x$ of those $r$ are positive, use the hypergeometric count $X$ in a draw of size $r$ among $m$ with $j$ positives. Keep the candidate $j\in\{0,\ldots,m\}$ exactly when

$$
\Pr_j(X\le x)>\delta/(2K)\quad\text{and}\quad \Pr_j(X\ge x)>\delta/(2K).
$$

With $L,U$ the smallest and largest retained totals, report

$$
\left[\frac{k+L-S}{h},\frac{k+U-S}{h}\right].
$$

**Reason.** Given this group's audit count, each possible inside sample extends to exactly $\binom{M-m}{b-r}$ audits. The scalar inversion is Scholz §6, pp. 51–55, including the strict tail convention and a coupling proving the limits do not cross.[7]
Each exclusion tail costs at most $\delta/(2K)$ conditionally. Average separately over each group's own count and add the errors. No independence across groups is needed. Conditioning first on all counts can change the law. With no group audit the interval is the full identification hull of width $m/h$; a group census gives a point, including when $m=0$.

## What “sharp” would have to mean

Fix the design and pre-audit information. Among nondecreasing functions of $x$ alone at fixed $r$, no valid lower endpoint can exceed $L$ in count units under the same separate conditional tail budget. Otherwise at truth $L$, that count and every larger count would exclude the truth with probability strictly above budget. Reflect labels for $U$. The argument uses rejection **at** equality: compare the weak acceptance displays and monotone ordering discussion of Lv and Krishnamoorthy, §3.2, p. 4184.[3]
We supply the argument directly and do not claim priority for it.

An audit record can carry more than the count. Suppose a group has four missing labels, there are two outsiders with missing labels, and we audit two labels, one inside and one outside. At tail budget $1/6$ the lower total at one audited positive inside is 1. Raise it to 2 only if a specified outsider was sampled. At truth 1 the conditional error is $1/8$, and no other truth suffers added error. Thus a deterministic rule using identities can shrink the interval even while remaining monotone within each outsider choice. This is **not** an advantage due to overlap.

The finite-population translation in Angelopoulos et al., v4, Corollary B.1, pp. 23–24, starts from a valid interval for mean prediction minus outcome.[33]
That translation fits after restricting to the missing members; it does not supply the endpoint ordering. A two-sample asymptotic expansion such as van der Laan and van der Laan, v2, Theorem 1, p. 13, is a different guarantee.[24]

**Remaining question.** What joint width guarantee, if any, can use group overlap beyond this baseline when both procedures see the same record? Fix a loss, comparison class and quantifiers first. An improvement due only to recycling unused tail budget or using the audit as a coin would not settle that question. No shortest-interval or simultaneous optimality claim is made.

[Proof, tie example, identical records and exact reproduction](../../proofs/audit-coverage.md) · [comparison and limitations](../../experiments/uai-audit-coverage-implication.md).

## Sources

[3] https://userweb.ucs.louisiana.edu/~kxk4695/2022-LV-CS-2.pdf
[7] https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf
[24] https://arxiv.org/pdf/2604.21260v2
[33] https://arxiv.org/pdf/2301.09633v4
