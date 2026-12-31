# How many missing labels must we audit, and whose?

UAI 2027 · Research agenda, not a registration or a result.

A risk score is available for everyone, but outcomes may have been recorded selectively. An auditor wants to know how far each group's average outcome is from its average score. With one budget shared across overlapping groups, how precisely can the auditor answer **all** of those questions? When should the next label come from a small group rather than from an intersection serving several groups?

## One benchmark for all three objectives

Fix the cohort, scores in $[0,1]$, known binary labels, missing set $V$ of size $M$, and $K$ prespecified, nonempty groups. No assumption on how labels went missing. For group $g$ let $h_g$ be its full size, $m_g$ its number missing, $k_g$ its known positives and $S_g$ its score sum. A completion $y\in\{0,1\}^V$ fixes the signed gap

$$
 a_g(y)=\frac{k_g-S_g+\sum_{i\in g\cap V}y_i}{h_g}.
$$

The auditor knows the incidence matrix and the other public inputs, not $y$. Choose a policy and reporting rule before nature fixes a completion; nature cannot see the random draws. Pay once per distinct missing label, at most $b$ on every run. All reports may use the full transcript, including identities, and private randomness. Compare three audit classes:

- **U:** a uniform subset of size $b$ from $V$.
- **N:** any randomized subset chosen before observing new labels.
- **A:** any sequential choice using only public information, randomness and labels already bought.

For each class $C$, require nonempty intervals with $\Pr_y\{a_g(y)\in I_g\ \text{for all }g\}\ge 1-\delta$ **for every fixed completion**. Probability and expectation include audit and report randomness. Define

$$
 R_C(b,\delta)=\inf_{(\pi,I)\ \mathrm{valid},\ \pi\in C}\ \sup_y\ \mathbb E_y\max_g |I_g|,
 \qquad B_C(\epsilon,\delta)=\min\{b:R_C(b,\delta)\le\epsilon\},
$$

where $|I_g|$ is endpoint distance and $b$ ranges from zero to $M$. The widest interval determines whether **every** group gets an informative answer. Include failed reports in the expectation. Do not substitute separate marginal coverage, maximum of expected widths, expected sum, or width conditioned on success. The old summed-width results keep their original meaning.

## Three open objectives

**Report count and allocation, 31 December.** The [polynomial inventory result](../../proofs/polynomial-audits.md) rules out a growing adaptive gain for every common nonempty set of at most $n^2$ retained suffixes per prefix in the unpadded Walsh family ($d=r^2$, $n=2^r-1$). At $T=1$ (expected maximum signed width at most one half, including failures, with 90% simultaneous coverage), the minimax hard budgets obey

$$\max\{1,r-2\}\le B_A\le B_N\le2048(3r+6).$$

The lower bound charges binary replies required to locate one hidden prefix. The upper bound uses a single uniform sample of the shared core, not a uniform sample of the entire population. This contrasts with the full exponential inventory below. The [clustered](../../proofs/clustered-audits.md) and [single-view](../../proofs/one-view-audits.md) comparisons now rule out a universal constant for arbitrary half-core overlaps even with one report per private block. The [triple construction](../../proofs/triple-allocation.md) removes the vanishing-margin limitation. It gives an unbounded price ratio even when precommitment is allowed width 1 and the adaptive rule must achieve 0.99. The [linear-size design](../../proofs/small-core.md) settles the maximum at Θ(r/log r). But [random complementary halves](../../proofs/typical-halves.md) typically cost Θ(r) in both classes, even at width 1. A large separated packing forces a depth-weighted identification list. The scale of the packing matters. [Review and AI credit](../../experiments/paid-endpoint-first-print-audit.md#review-uai).

[Small packings](../../proofs/small-packing.md) do not give the missing uniform logarithmic criterion: at 25/256 even bounded packing permits linear adaptive and precommitted prices at .99 and 1. By contrast a representative cover pays up to twice its radius in width, in addition to representative error and the private unit. Keep the question of the transition near .05 separate from the failed universal assertion.

[Fractional cover and list theorem](../../proofs/fractional-cover.md): the logarithmic upper does hold strictly between .05 and .0525 under the polynomial packing bound. A single public sample prices the two lists of exceptional directions at once; in the matching design the lower bound still allows adaptive purchases of private labels. This changes the worst-order allocation comparison, not the estimand. Resolve equality before calling the constant a transition. [Review and AI credit](../../experiments/paid-square-structural-preflight.md#review-uai). Proposed, unstarted: At d=.0525 does packing number at most r squared force sublinear adaptive price at .99 on every balanced separated half-core design?

**Precision now changes the optimal allocation.** [Matched budget theorem](../../proofs/audit-precision.md), written 2, 31 December. In the shared-core family (no padding, $d=r^2$, $n=2^r-1$), measure target width in block units $T=2\epsilon$. With 90% simultaneous coverage, $1/r\le T\le17/16$, set $g=T-0.9$. For $g\ge0$ the adaptive and optimized precommitted prices have orders $\min(n,r/g^2)$ and $\min(n,r^2/g^2)$, respectively, taking the common cap term at zero. Below that boundary both cost order $nr/[T^2\min\{r,\log(e/(-g))\}]$. Uniform purchases cost order $n\min\{r^2,r/(T-0.45)^2\}$ above 0.45 and $nr^2/T^2$ at or below it. The thresholds reflect expected maximum width including failure. They need not persist under another risk. For the report-count limitation and remaining incidence question see above.

### 1. Minimax optimality — what is unavoidable?

Seek matching bounds on $R_C$ or $B_C$ in terms of the missing-label incidence matrix, group sizes, budget and confidence. Start with a lower bound against **all adaptive policies and all valid reports**; pair it with a constructive guarantee on the same family. Give the dependence on growing $K$ and state any logarithmic gap. Distinguish a rate result from exact optimality. A worst completion for one interval rule is not a minimax lower bound.

### 2. Phase transitions — when does the answer change?

Locate the budget at which width falls below a fixed fraction of the no-audit identification width $\max_g m_g/h_g$, when it tends to zero, and when near-census sampling matters. Compare growing systems with the same group sizes and missing fractions but different overlap. For example, move from disjoint missing sets to a shared core with shrinking group-specific parts to identical missing sets. Can one pay for the shared uncertainty once? When is a multiplicity cost unavoidable? A transition needs necessity and sufficiency on opposite sides of a stated scale, or a counterexample to that scale. A change in the rounding of an endpoint does not qualify.

### 3. Optimal audit allocation — where should the budget go?

Compare $B_U$, $B_N$ and $B_A$ at the same precision and coverage, optimizing the report in **each** class. Seek a rule implementable from known memberships and past responses, with an approximation guarantee or a family proving a separation. Compare the value of targeting rare groups versus shared members, and test whether adapting to labels buys more than a randomized design fixed in advance. Charge the whole budget, including exploration. A fractional allocation needs a legal sampling scheme; a design using true prevalences is an oracle, not a policy. Prove coverage under the actual design rather than importing uniform-sample tails.

## Private blocks · first decision reviewed

[Written lower bound and disjoint upper bound](../../proofs/private-audit-blocks.md), 31 December 2026. Keep the original test below for scope. [Unequal disjoint sets](../../proofs/unequal-audits.md) now admit matching orders at 90% coverage for $0<\epsilon h_i\le m_i/8$. Allocate error proportional to $\min\{m_i,(m_i/(\epsilon h_i))^2\}$ before rounding and census. At that stage a general overlap complexity and any adaptive advantage remained unresolved. Screened blocks below now establish an advantage; the general complexity remains open. The original follow-up was to allow every missing label to serve up to two groups. Does the disjoint formula still predict the order, even without any private labels?

Can a collection of groups with private missing labels force a simultaneous precision cost even against fully adaptive audits?

For any $k$ selected groups of sizes at most $H$, suppose each has a block of $m\ge1$ missing members in none of the other **selected** groups. Other memberships and all remaining labels are unrestricted. At $\delta=1/10$ and $0<\epsilon H\le m/8$, test the conjecture that a universal $c>0$ gives

$$
 B_A(\epsilon,1/10)\ \ge\ c k\min\{m,\ (m/(\epsilon H))^2\log(1+k)\}.
$$

- **Control:** Compare with the same expression without the logarithm. A one-group lower bound repeated $k$ times does not establish a simultaneous penalty. Disjoint equal groups test sharpness; identical missing sets test the limits of the hypothesis.
- **Test:** Check primary results on finite-population simultaneous inference and adaptive multiple estimation first. If not settled, try independent hidden alternatives in the blocks, with the rest fixed. Account for unequal, data-dependent sample sizes, correlated failures, integer counts and the passage from expected maximum width to simultaneous decisions. Check both sides of the census cutoff.
- **Pass:** A proof uniform over the stated systems and policies, with exact attribution. Next ask which allocations attain the bound and what complexity replaces private blocks when there are none.
- **Fail:** A legal family of designs and reports with uniform coverage and risk at most $\epsilon$ using a vanishing fraction of the proposed scale. Identify which feature defeats the proposed cost.
- **Stop:** A gap in a proof, a result for a fixed sampling plan only, or a missing source is inconclusive. A prior theorem settling the question changes the contribution, not its truth. Do not run a replacement under the same registration.

## Allocation at different precisions

[Screened blocks](../../proofs/screened-blocks.md) give a matched adaptive advantage outside bounded recovery. The sharp question is now how long that advantage lasts as intervals tighten. Compare minimum hard budgets under adaptive, precommitted and uniform purchases at each common width, counting failures in risk. On the same incidence with no padding and $d=r^2$, locating an important block and estimating every block can have different prices. A transition would identify where adaptation helps; a matching no-transition result would rule out this explanation. Neither outcome by itself establishes practical relevance. Keep high-precision regimes open pending a separate decision.

## What stays in the paper

Retain the [uniform audit](README.md#a-finite-cohort-baseline) as a coverage control and the [information restriction](../../proofs/audit-coverage.md) as a warning about false optimality claims. The [projection examples](README.md#a-strict-width-comparison-at-equal-information), [half-overlap bounds](README.md#half-overlap-with-a-growing-audit) and [lattice refinements](../../proofs/half-share-lattice.md) are supporting evidence about particular rules. Preserve their proofs and negative results. Do not extend them unless a named general bound, regime boundary or allocation decision turns on that step.

At each eligible handoff choose **one** such dependency and state what both outcomes change. Honor existing registrations and frozen decisions first. For the [scope gate](../../publication.md), identify the closest prior theorem and one defensible central claim; the other objectives can remain open. An agenda change supplies neither evidence nor a claim of novelty.
