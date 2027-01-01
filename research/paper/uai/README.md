# Group calibration with a fixed audit budget · UAI

**1 January 2027 · [Closed packing threshold](../../proofs/packing-endpoint.md), written 2.** With private and core halves of size P=1024r, separation .01, balanced degrees and packing at distance **at least** .0525 at most r², a precommitted core sample costs O(√r log²(er)) distinct labels. Whole-cohort uniform sampling suffices at n times this order. At joint coverage .9 the worst expected maximum width is at most .99 in block units, counting failures. The signed extreme lists can grow; their translated radius controls their logarithmic size. Accurate shared estimates and coarse sign estimates cost less together than estimating every row accurately. This includes equality without feedback. The cluster example gives only a logarithmic lower bound. Seek a genuinely superlogarithmic adaptive obstruction or close this gap; no sharp phase transition or practical finite-sample claim yet. [Review, sources and AI credit](../../experiments/closed-structural-trace-correspondence.md#review-uai).

**31 December · [Fractional covers](../../proofs/fractional-cover.md), written 2.** For .05 < d < .0525, separation .01 and packing number K, a designed nonadaptive audit pays O_d(1+log K) at .99. Only two short lists per fractional center need reliable signs, not every row. Coverage includes the whole private unit; failure paths count in the maximum-width risk. For K≤r² the worst orders on a matching sequence are log r for both designed protocols and n log r for whole-cohort uniform purchase. This refutes the proposed linear price throughout the interval, not the higher-scale example. The strict inequality is essential to that argument. [Review and AI credit](../../experiments/paid-square-structural-preflight.md#review-uai). [Subsequent decision](../../experiments/closed-structural-trace-correspondence.md#review-uai).

**31 December · [Packing counterexample](../../proofs/small-packing.md), written 2.** At d=25/256 for each even r≥8 there are balanced halves with every d-packing of size ≤50 that require more than ⌊r/10⌋ adaptive labels at width 1, hence also at .99. Census of the core costs 2048r. In contrast the designed logarithmic example also has bounded packing. Precision inside a cell matters: one reversal of untouched coordinates changes a surviving private row’s endpoints beyond the failure budget. This is a minimax obstruction, not a lower bound for one estimator or a characterization of all scales. [Review and AI credit](../../experiments/notice-safe-paid-proof-recovery.md#review-uai).

**31 December · [Typical balanced designs](../../proofs/typical-halves.md), written 2.** Take independent uniform halves and their complements except one predetermined mate, conditioned on separation, with P=1024r as below. With probability ≥1−(4/e²)^r/2, both the adaptive and precommitted prices at either 0.99 or 1 lie in [r,2048r] for r≥3. A hidden half and fair private blocks force a list; a path spending k on the core has only b−k purchases left for exceptions. Assigning binary extensions to its list avoids charging every path b+1 times. This separates a typical law from the designed extremum, not all balanced designs or actual demographic cohorts. [Review and AI credit](../../experiments/paid-endpoint-first-print-audit.md#review-uai).

**31 December · [Linear shared core](../../proofs/small-core.md), written 2.** For n=2^r−1 groups with P=1024r private bits each and P of 2P shared members, distance at least 2P/100 and degrees between n/4 and 3n/4, the maximum B_N(1)/B_A(0.99) remains Θ(r/log r). A bound on any eight families replaces global orthogonality. On the witness Θ(log r) adaptively purchased labels suffice and are necessary, against Θ(r) precommitted. The adaptive algorithm screens, then allocates to exceptional packets. Binary arbitrary completions, hard distinct-label cap, simultaneous 0.9 coverage, expected maximum width in block units including failures. Repeated profiles, large constants and a reporting coin limit interpretation. Not typical incidence or a guarantee on every realization. [Review and AI credit](../../experiments/anonymous-paid-destination-crosswalk.md#review-uai).

**31 December · [Balanced and separated incidences](../../proofs/balanced-audits.md), written 2.** For $n=2^r-1$ groups and $P=2^{r+r^2-1}$, even with every core degree in $[n/4,3n/4]$ and pairwise half-set distances at least one percent of the core, the maximum of $B_N(1)/B_A(0.99)$ is $\Theta(r/\log r)$. These are hard label budgets at simultaneous coverage 0.9 for worst-completion expected maximum width in block units. Pair a reduced family with its complements except for one missing mate. Degrees now differ by only one. Pay for two offsets with the same uniform draws; the negative rows reverse the correlation without a second energy screen. The positive rows still support the hidden-bit prior. This rules out universal columns as a necessary explanation, not repeated profiles or an unusually large population. [Review and AI credit](../../experiments/paid-endpoint-redundancy-audit.md#review-uai).

**31 December · [Separated memberships](../../proofs/separated-audits.md), written 2.** Even requiring every pair of public halves to differ on one percent of the whole core, the maximum one-view price ratio is $\Theta(r/\log r)$. Encode row names by orthogonal binary cuts of a small region. Pay for its entire possible contribution on every completion. The adaptive screen uses only $O(\log r)$ purchases, whereas one still-unvisited version of the signal forces linear nonadaptive cost under a single tape-independent prior. This rules out near equality in distance as a necessary condition. It does not rule out dependence on a large common region, extreme dimensions or an uninformative separating region. Test incidence structure, not another choice of distance threshold. [Review and AI credit](../../experiments/anonymous-paid-separation-reconstruction.md#review-uai).

**31 December · [Sharp adaptive advantage](../../proofs/binary-audit-extremum.md), written 2.** For every sufficiently large $r$ the worst ratio of nonadaptive price at width 1 to adaptive price at width 0.99 is $\Theta(r/\log r)$ in the binary one-view family below. Some incidences require $\Theta(r)$ precommitted purchases but only $\Theta(\log r)$ adaptive ones. A fixed sample can miss a hidden family. Adaptive energy tests select at most eight families for targeted estimation. The lower bound pairs fixed completions after freezing the tape while preserving each marginal, then prices both width thresholds even on failures. The example has huge constants and nearly identical memberships; it is neither a general instance-optimal rule nor an empirical recommendation. [Review and AI credit](../../experiments/paid-feedback-quantifier-bridge.md#review-uai).

**31 December · [Ceiling for adaptive allocation](../../proofs/binary-audit-ceiling.md), written 2.** A logarithmic-in-$n$ ratio is impossible. In the one-view family below, let $k=B_N(1)$, $b=B_A(0.99)$, $H=2048(r+6)$. On each random tape, buying every possible new request costs at most $2^b-1$ labels and preserves joint risk exactly. A shared sample of the core alone gives $k\le H$. Thus $k/b\le H/\log_2(1+H)$. The triple family still gives order at least $r^{1/3}/\log r$ along a sequence. This ceiling alone did not identify an extremal incidence. [Review and AI credit](../../experiments/square-oracle-multiplier-audit.md#review-uai).

**31 December · [Allocation at fixed slack](../../proofs/triple-allocation.md), written 2.** With one half-core view per private block and the same 90 percent joint coverage for every fixed completion, some incidences force $B_N(1)>g/64$ but allow $1\le B_A(0.99)=O(\log g)$ as $g$ grows. Prices use hard caps and the expected maximum width in block units, including failed reports. A small purchase set misses entire triples in most hidden partitions; adaptive screening identifies which labels to buy together. This rules out constant-factor simulation even with a fixed width concession, not for every incidence and not at a proved optimal ratio. [Review and AI credit](../../experiments/paid-destination-tail-transfer.md#review-uai).

**31 December · [Adaptive allocation with one view per private block](../../proofs/one-view-audits.md), written 2.** An optimal price gap persists with one report per private block and distinct halves of the same shared core. On the constructed sequence the precommitted price is $\Theta(m^3)$ and the adaptive price at most $O(m^2\log m)$, with joint 90 percent coverage and worst expected widest signed interval at most $1/2$. A shared screen identifies where to spend the second round. The lower bound prices hidden directions on the same transcript, including width paid on failures. The slack shrinks as $1/m$; neither practical relevance nor adaptive optimality is settled. [Review and AI credit](../../experiments/square-paid-prefix-certificate.md#review-uai).

**31 December · [When overlap defeats a report-count rule](../../proofs/clustered-audits.md), written 2.** At the same width threshold, even $n^2$ distinct reports can require $\Theta(r)$ labels in advance but only $\Theta(\log r)$ adaptively, with $n=2^r-1$. Among $n$ private blocks, only $r$ have many widely separated halves of the shared core; elsewhere a single estimate handles many nearly identical halves. Paired core samples reveal which private blocks merit follow-up. A precommitted design that misses such a block can instead face a many-way decoding problem. These are minimax prices over all rules with joint coverage and a hard purchase cap; the width limit holds in expectation including failures. Combined with the common-suffix result below, polynomial size alone cannot locate the transition. Test one report per private block before attributing the gain to overlap alone.

**31 December · [How many reports?](../../proofs/polynomial-audits.md), written 2.** Restrict the unpadded Walsh construction below to the same public nonempty set of at most $n^2$ suffixes for each prefix. At $T=1$ both adaptive and optimized nonadaptive hard budgets are $\Theta(r)$, uniformly over these sets. A hidden prefix costs order $r$ bits even adaptively; one precommitted sample of the core estimates every retained half. The common reporting coin spends some of the error allowance; this is not a pathwise width guarantee. A growing advantage fails in this family. The [general incidence question](agenda.md) remains open. Reopen on a failed decoder or honest-width calculation. AI-assisted analysis and checks, not human review.

**31 December · [Precision and allocation](../../proofs/audit-precision.md), written 2.** On the shared Walsh core with $n=2^r-1$ private blocks, $d=r^2$ and no padding, let $T$ be twice the target signed-gap width. Require 90% simultaneous coverage for every completion and charge expected maximum length including failures. For $1/r\le T\le17/16$, the optimal precommitted budget divided by the adaptive budget has order $\min\{r,\max\{1,n(T-0.9)_+^2/r\}\}$. At and below 0.9, estimating many blocks costs both the same order. Uniform allocation has a distinct threshold at 0.45. These are minimax comparisons, not claims for arbitrary incidences or pathwise width. Reopen if a lower test uses hidden labels or an upper exceeds the hard cap. [Next scope test](agenda.md): how many groups are needed for a separation?

**31 December · [Screened blocks](../../proofs/screened-blocks.md), written 2.**

Which group needs a second round? Label-dependent purchases can save an unbounded factor even against the best randomized design chosen in advance. Let n=2^r−1, P=2^(r+d−1), d≥0 an integer. Give each nonzero r-bit prefix j its own P-person block. For every d-bit suffix t add to that block the half of a shared 2P-person cube on which j·x+t·z is even, and include the same LP people in all groups, 0≤L≤⌊√r⌋. All labels are missing and scores zero. At 90% joint coverage for every completion and worst expected maximum width at most 17/[16(L+2)], including failures, the hard distinct-label budgets as r grows satisfy

    B_A ≍ r,      B_N ≍ min{n,r+d},      B_U ≍ n log n.

A paired sample on the cube estimates how much squared correlation belongs to each prefix, without learning its suffix. Only constantly many prefixes need a second-round block sample. A precommitted audit must instead prepare for the critical block or distinguish the hidden row among n·2^d possibilities. Thus a growing advantage starts when d grows faster than r. This is an existence result outside bounded recovery, not evidence of savings in a field audit.

The optimized nonadaptive cost saturates at order n. Credit the Fourier prefix idea separately from the budget theorem. [Source comparison](../../experiments/square-anonymous-print-equivalence.md#review-uai): Maiti, Xu and Jamieson, Theorem 7, also screen and refine, but for Gaussian arm identification. Reopen on a coverage, conditioning or hard-cap defect. Vary precision next, not the interval rule.

**31 December · [Recoverable restrictions](../../proofs/masked-odds.md), written 2.** Label multiplicity may grow without bound. Synthesize normalized group rows with bounded absolute coefficients from a read-two cover. If restrictions recover each priced row with constant marginal probability and bounded norm under the stated growth conditions, optimized precommitment matches adaptive purchases and omissions separately. Constant odds price uniform audits. Even equal label degrees and row sizes allow phase thresholds of order $\log n$ versus $n\log n$, against $n^2$ for uniform. Reopen on failed pooling, sliced coverage or hard budgeting. Test whether adaptation saves order outside the certificate; no necessary condition or field benefit claimed.

**31 December · [One allocation, two costs](../../proofs/audit-odds.md), written 2.** With read-two incidence, $\log K=o(\min a_g)$ and $a_g=\epsilon h_g=o(m_g)$ uniformly, a convex omission-odds program matches both purchases and savings separately, including the transition $a^2/m\asymp\log K$ at equal margins. Adaptive and precommitted orders agree; the constant-odds restriction prices uniform sampling. Few hard groups can make equal log charges too expensive by order log K. Reopen on a hard-mask, all-report or incidence defect. The next frontier is growing overlap, not tuning one procedure. No operational benefit claimed.

**31 December · [Which labels can be left unseen?](../../proofs/omission-packing.md), written 2.** Reject the common log K capacity, not the [minimax program](agenda.md). For growing read-two cohorts near census with log K negligible against every count tolerance and each squared tolerance negligible against missing degree times log K, optimize the shares of simultaneous error as well as the omitted edges. With the same hard budget and all honest reports, optimized nonadaptive and adaptive omissions match in order; uniform restricts to constant weights. A clustered layout saves order K³ versus K²/log K uniformly, but crossing the same degrees removes that gain. Compare labels saved, not a ratio of total budgets. Next test both purchases and omissions as groups leave this regime. No general incidence or submission claim.

**31 December · [The deficit near census](../../proofs/census-deficit.md), written 2.** It is possible to need nearly every missing label yet still have a growing number one can safely omit. For regular all-missing groups with every label shared twice, write $a=\epsilon m$, $\log K=o(a)$ and $a^2=o(m\log K)$. Uniform audits can leave $\Theta(Ma^2/(m\log K))$ labels unseen at minimax expected maximum width $\epsilon$ and 90% simultaneous coverage. This prices all honest reports, including failures, not one estimator. Next compare optimized nonadaptive and adaptive deficits under heterogeneous overlap on the [same benchmark](agenda.md); do not tune the constants as a substitute.

**31 December · [Minimax allocation for growing groups](../../proofs/uniform-fractions.md), written 2.** On the [common benchmark](agenda.md), require two memberships for each missing label and $0<a_i=\epsilon h_i\le m_i/8$ (here $a_i$ denotes count tolerance). For positive error shares totaling at most .1 set $f_i=\min(1,m_i\log(1/\alpha_i)/a_i^2)$. At 90% joint coverage, worst expected maximum width at most $\epsilon$ in the minimax sense costs, to universal factors,

$$B_U\asymp M\inf_\alpha\max_i f_i,\qquad B_A\asymp B_N\asymp\inf_\alpha\sum_i m_i f_i.$$

Uniform sampling must match the largest required sampling fraction. A targeted design buys local counts, with no order gain from adaptation under these hypotheses. Optimize shares separately. Uniform cost reaches census order as the root of $\sum_i\exp(-\lambda a_i^2/m_i)=.1$ reaches constant scale. This is not exact census. The next distinction is how many labels may remain unseen, not which special interval to use. The total-cost comparison is inherited; the maximum-fraction result uses coordinate tests before summing and covers all honest reports. The three-group example below illustrates the price, not the theorem's scope.

**31 December · [Sharp cost of uniform allocation](../../proofs/uniform-audit-penalty.md), written 2.** Optimize over all reports in both designs. For three groups, missing cell sizes $x<y<z$ on pairs 12,13,23 and full sizes $i m_i$, let $s=x+y$, $M=x+y+z$, $t=\epsilon^{-2}$ with $0<\epsilon\le1/24$. At simultaneous 90% coverage, paying for distinct people, the budgets for worst expected maximum width at most $\epsilon$ are

$$B_N\asymp\min(M,t),\qquad B_U\asymp M\min(1,t/s).$$

Uniform auditing reaches census order at the size of the smallest missing group; targeting does not until the full population scale. No private missing labels, rare-group no-hit premise or parametric missingness model is needed. A fixed-total comparison requires enough purchases locally even when a report uses the entire shared sample. This resolves the allocation separation, not a general adaptivity question. Reopen for an uncounted information channel or depletion error. Next test how simultaneous confidence costs interact with actual group counts as the number of groups grows.

## Which groups need the next label?

The main question is how small the **worst-completion expected maximum interval width** can be at fixed simultaneous coverage. Require coverage for every binary completion, include failed reports in the expectation and count each distinct audit once under a hard budget. Compare uniform sampling, the best randomized design chosen in advance and adaptive allocation under the same information. Seek matching minimax bounds, locate the transitions as private and shared missing counts vary, and determine when targeting the next label changes the order. Private missing members already force a simultaneous precision penalty even for adaptive policies. Historical summed-width results below use a different loss. The fixed-rule examples are controls, not solutions to this optimization problem.

## When targeting cannot save the simultaneous penalty

Fix any $k$ groups of sizes at most $H$, each with $m$ missing members outside the other selected groups. Set $a=\epsilon H\in(0,m/8]$. At 90% simultaneous coverage every adaptive policy attaining worst-completion expected maximum width at most $\epsilon$ needs hard budget at least

$$\frac{k}{40000}\min\{m,(m/a)^2\log(1+k)\}.$$

For exactly $k$ equal groups of size $H$ with disjoint missing sets of size $m$, this order is attained without adaptation. The transition at $a^2=m\log(1+k)$ separates census order from a sampling regime when the latter exists. At the opposite extreme, the same missing set in every equal-size group requires just one total estimate. It is the number of private uncertainties, not the number of reported intervals alone, that drives this example.

[Proof, attribution and matching allocation](../../proofs/private-audit-blocks.md). Decode all private block totals on a joint event. Flipping a hidden block forces the unchanged decoded vector to have its sole error exactly there. Censor just before depletion to keep the likelihood comparison finite. This applies the strong direct-sum principle of Blais and Brody (CCC 2019, Lemma 16). Their distributional result uses repeated copies of one problem. For unequal disjoint missing sets we keep a separate error charge for each coordinate.

### Allocating audits across unequal groups

Suppose the missing sets are disjoint, $0<\epsilon h_i\le m_i/8$ for every group, and simultaneous coverage is 90%. Put $w_i=(m_i/(\epsilon h_i))^2$, $v_i=\min(m_i,w_i)$ and $V_*=\sum_i v_i$. For worst-completion expected maximum signed-gap interval width at most $\epsilon$, including failures, the least hard distinct-label budgets satisfy

$$B_A\asymp B_N\asymp\inf_{\alpha_i>0,\ \sum_i\alpha_i\le1/10}\sum_i\min\{m_i,w_i\log(1/\alpha_i)\}\asymp\sum_i\min\{m_i,w_i\log(10V_*/v_i)\}.$$

All comparisons have universal constants. Give group $i$ error allowance $v_i/(10V_*)$. Take a census if $\lceil2w_i\log(20V_*/v_i)\rceil\ge m_i$; otherwise predraw that many uniform indices independently with replacement. Buy each distinct label once, retaining multiplicities in the mean. Report the corresponding signed estimate with radius $\epsilon/2$, or the exact gap at census. Clipping weights before allocating error avoids spending most of the allowance on groups already cheap to inspect in full.

Why can joint reporting not remove this cost? Hide two separated totals in each block. Narrow, simultaneously correct intervals recover the whole vector. For each lightly inspected block, flip just its hidden bit and stop the likelihood comparison before depletion. Reproducing the nominal vector now requires an error at that block and nowhere else. These error events are disjoint under one common full-run law, even if errors are strongly correlated. Their probabilities supply the reverse allocation. Heavily inspected blocks already pay census order. The crossover in the displayed sum is $(\epsilon h_i)^2=m_i\log(10V_*/v_i)$; this describes total cost up to constants, not a requirement to inspect every label of a particular group. General missing-label overlap remains open.

[Proof, constants and comparison](../../proofs/unequal-audits.md). The signed gap and risk follow the [agenda](agenda.md); do not substitute the historical summed-width criterion below.

### Overlap without private labels

The same two order comparisons and explicit design hold if **each missing label belongs to at most two groups**. Known labels can overlap freely. In particular the first infimum above, $F$, satisfies $F/2560000\le B_A\le B_N\le3F$. The proof uses two distributions on completions, not two audit rounds. Assign each doubly held label an edge between its groups and maximize the number of edges crossing a cut. Each group retains at least half its missing labels as singletons or crossing edges. On either side these blocks are disjoint. Test the same policy separately on each side with the original denominators, paying a factor two in total budget. Because a retained block can be smaller, one must change the testing separation and stop comparing before either hidden count is depleted.

[Full converse and construction](../../proofs/two-incidences.md). No private labels are required even in a dense graph. With unrestricted multiplicity, identical copies of a group can share a single estimate, so the sum cannot be universal. See the uniform penalty above for a strict separation under this same risk. Reopen on a shared-information or census-charge defect.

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

## A strict width comparison at equal information

Fix two groups, all labels missing, zero scores and one uniform audit. Both procedures see the complete labeled audit. Use the same strict tests above with $c=\delta/4$, intersected with each group's sample feasibility $[x,x+h-r]$. Compare these separate intervals with the coordinate ranges over all binary completions agreeing with the audit and passing **both** tests. If there are no such completions, return the separate intervals. Divide totals by group sizes in both procedures.

Projection never widens either interval. It preserves the simultaneous success event exactly: whenever both intervals cover, the true completion itself is feasible. For disjoint groups every retained pair can be realized by filling each unaudited part separately, so the rules agree. This argument does not generally preserve each conditional side error.

**Example.** Let $M=12$, $b=3$, $\delta=1/4$, $A=\{1,\ldots,6\}$ and $B=\{2,\ldots,7\}$. Maximize over fixed binary truths the audit expectation of the sum of the two signed-gap widths. The risks are $247/165$ separately and $329/220$ jointly, a decrease of $1/660$.

**Proof.** With at most two audited members every feasible observation has mass at least $1/15>c$. At three, mixed triples have mass at least $4/20$ under any feasible total. For three zeros, total three gives lower tail $1/20$ and total two gives $4/20$; reflect for three ones. Thus only a homogeneous triple inside a group removes one unit from its feasible width.

Without a cut, either group's extremes are individually attainable. For a cut wholly in the intersection both constraints coincide up to exchanging the two exclusive labels; set those labels equal. Otherwise the triple contains one exclusive member and two shared members. The remaining three members of that group are shared and at least one must have the sampled color. The other group's range loses exactly one unit too: its exclusive member is free and either one or all three remaining shared members can have the sampled color.

Sum count widths over all draws before dividing by $6\binom{12}3$. Sample feasibility contributes $12\binom{11}3=1980$. A group with $t$ positives causes $\binom t3+\binom{6-t}3$ scalar cuts, two at $t=3$ and at least four otherwise. At three, exactly one of the two homogeneous triples contains its exclusive member, so the group also causes one transferred cut. Both groups can have total three together. Hence the maxima are $1980-4$ and $1980-6$ before division. Changing only $B$ to $\{7,\ldots,12\}$ gives $247/165$ for both. $\square$

Even the projected endpoints meet the original conditional side budgets here. At three draws from a group, a given side can err only on one of twenty samples at truth three. At two, an erroneous raised lower endpoint requires both positives at the sampled shared pair and the other group's positive exclusive member as the outsider: at most one of ninety samples. Reflect for the other side; smaller samples incur no error.

At the maximizing truths every transferred cut occurs on an audit that already misses the causing group's truth. The improvement is unconditional, not a claim of narrower intervals on successful audits or optimality among all procedures. [Exact check by membership cells](../../experiments/square-stochastic-predecessor-audit-width.py) · [review](../../experiments/square-stochastic-predecessor-audit.md#review-uai).

### A gain on successful audits

The size-six example fails on its most interesting draws: each saving at a worst truth occurs on a miss. A larger group lets a homogeneous sample remove an extreme without removing the balanced truth. Take $M=16$, $b=3$, $\delta=1/10$, $A=\{1,\ldots,8\}$ and $B=\{2,\ldots,9\}$. Over fixed binary truths, the maximum expected sum of signed-gap widths falls from $227/140$ to $3629/2240$. Both maxima occur exactly when each group has four positives. At every such truth both rules always cover, yet on six of the 560 equally likely draws projection shortens one interval by $1/8$.

**Proof.** With $c=1/40$, every feasible observation at $r\le2$ has mass at least $1/28$, and every mixed triple has mass at least $6/56$ (for one positive the feasible numerators are $21,30,30,24,15,6$). For three zeros the lower tail at totals five and four is $1/56$ and $4/56$, respectively. Reflect for three ones. Thus only a homogeneous triple inside a group cuts its feasible range: at least one more member must have the sampled color.

Without a cut, either group's extremes extend to completions. For a homogeneous triple in the intersection, set the two exclusive labels equal to realize either group's retained extremes in both. Otherwise a cutting triple contains one exclusive member and two shared members. All five remaining members of that group are shared, and between one and five must have the sampled color. The other group's exclusive label is free. Its sampled-color range therefore contracts from $[2,8]$ to $[3,8]$, with both endpoints attainable. The causing range stays $[4,8]$. No record needs the empty-set fallback.

Sum count widths over all draws before dividing by $8\binom{16}3=4480$. Unsampled memberships contribute $16\binom{15}3=7280$. A group with $t$ positives subtracts $s(t)=\binom t3+\binom{8-t}3$ separately. Under projection it also causes a deduction of $\binom{k-1}2$ in the other coordinate, where $k$ counts its members matching its exclusive label. At $t=4$ the deductions are eight and three; at $t=3,5$ they are eleven and at least one. Elsewhere $s(t)\ge20$. Both groups can have four positives: the shared total is three with both exclusive labels positive, or four with both negative, and outside labels are arbitrary. Hence the maximum numerators are $7280-16$ and $7280-22$. At these truths four always passes, and either exclusive member with any two of its three matching shared members gives a distinct successful tightening. For disjoint $B=\{9,\ldots,16\}$ both maxima are $227/140$.

For either group, given three sampled members a lower error requires sampling exactly its three positives, at most one of 56 draws. Given two, a transferred lower error requires sampling its only two positives in the intersection and the other group's positive exclusive member, at most one of $\binom82\binom81=224$ draws. Smaller samples give no errors; complement labels for the upper side. These bounds condition only on that group's sample size and are below $1/40$. Averaging separately and adding the four side errors proves simultaneous coverage. $\square$

The expected gain is just $3/2240$ with seven of eight members shared. This does not prove general preservation of side budgets, practical savings or optimality among procedures using these data. [Exact reproduction](../../experiments/square-theorem-standalone-audit-width.py) · [review](../../experiments/square-theorem-standalone-audit.md#review-uai).

[Proof, tie example, identical records and exact reproduction](../../proofs/audit-coverage.md) · [comparison and limitations](../../experiments/uai-audit-coverage-implication.md).

## Half overlap: a finite exclusion at 95 percent

The savings above are sensitive to the design. Take two groups of even size $h\in\{8,10,\ldots,24\}$ sharing $h/2$ members, population $2h$, all labels missing, scores zero, and audit size $3\le b\le h$. Use the same labeled uniform subset for both procedures and require each inclusive tail to be strictly above $1/80$ (equality fails). Write $R_S,R_J$ for the separate and joint maxima, over fixed truths, of expected summed width. Then throughout this grid,

$$
 0\le (R_S-R_J)/R_S\le 115924/16859561301 < 7\cdot10^{-6}.
$$

Projection never enlarges a coordinate, even on fallback. The upper bound already rules out a one-percent reduction, even before requiring conditional tail protection or strict savings on successful audits. It does not rule out a smaller improvement, different intervals or other designs.

**Proof by exact finite sums.** Let $[l(r,x),u(r,x)]$ be the accepted range for the number of **remaining** positives, subtracting $x$ from each accepted total. Define $w=u-l$. For a single group with $t$ positives the unnormalized width sum is

$$
 S(t)=\sum_{r=0}^b\sum_{x=0}^r {t\choose x}{h-t\choose r-x}{h\choose b-r}w(r,x).
$$

Choose the smallest maximizing $t$. Put $\lfloor t/2\rfloor$ positives in the shared cell, $\lceil t/2\rceil$ in each exclusive cell, none outside. Both totals equal $t$, so this one truth attains $R_S=2S(t)/(h{2h\choose b})$. Its joint risk is a **lower** bound on $R_J$; no claim about the joint maximizer is needed.

Count draws by positives and negatives sampled in each of the three cells, multiplying their binomial multiplicities and choosing the remaining draws outside. For each record let $a,d,s$ be the numbers left unaudited in the two exclusive cells and the shared cell respectively. Given $j$ remaining shared positives, the feasible ranges are $[l_A,u_A]\cap[j,j+a]$ and $[l_B,u_B]\cap[j,j+d]$. Every integer pair in their product is attainable by independent fills of the exclusive cells. For integer $0\le j\le s$ retain only nonempty products. Take coordinate extremes over their union, or return the separate ranges if none survive. Summing count widths gives $J$. The [integer certificate](../../experiments/square-manuscript-source-concordance-width.py) checks the draw totals, $2S(t)$ and $100J>99\cdot2S(t)$ for all 126 designs. The largest certified fraction $1-J/(2S(t))$ occurs at $(h,b)=(22,12)$ and equals the displayed bound. $\square$

[Independent calculation and scope](../../experiments/square-manuscript-source-concordance.md#review-uai). The strict tests retain the usual simultaneous guarantee; that fact alone does not bound each projected side error conditionally.

### Half overlap with a growing audit

Now take $b=h$ in the same half-overlap design. For every even $h\ge46080$,
$$
 0\le (R_S-R_J)/R_S\le 20h\exp(-h/1152)\le\exp(-h/2304).
$$
The constants are sufficient, not a transition estimate. At a suitable worst truth for the separate procedure, the two groups have the same total. Their unaudited exclusive parts can then absorb almost every difference between retained counts.

**Proof.** Choose any maximizing one-group total $t$ and realize it in both groups by the floor/ceiling construction above. Each marginal expectation depends only on its own total, so this truth $y_*$ attains $R_S$. No balance assumption is necessary. Moreover $R_S\ge1/h$: at the all-zero truth each group has $r\le h/2$ with probability at least one half by complementing the audit, and then both zero and one pass at $x=0$ since $1-r/h\ge1/2$.

Put $e=1/48$. Except on a set of probability at most $10\exp(-2e^2h)$ at $y_*$, both groups obey
$$
 |r-h/2|\le eh,\qquad |x-t/2|\le eh,\qquad a,d\ge h/4-eh.
$$
Indeed, pair all $2h$ people uniformly, then choose one from each pair by independent fair coins. Symmetry gives the uniform audit. For any fixed marked set, the sampled count minus half its size is, conditional on the pairing, a sum of at most $h$ independent fair signs times $1/2$. Its exponential moment at $\lambda$ is at most $\exp(h\lambda^2/8)$ since $\cosh u\le\exp(u^2/2)$ by the power series. Apply Markov at $4e$ to either sign. Use both tails for each group and its positive set, and the upper tail for each sampled exclusive size. No independence across sets is needed.

Every retained total $T$ satisfies $|x-rT/h|<eh$. Otherwise the inclusive tail on the side of $x$ is at most $1/(4e^2 h)\le1/80$: under the candidate, the count variance is at most $r/4$ because distinct draws have covariance $-(T/h)(1-T/h)/(h-1)$. This is a deterministic consequence of test inversion [7], not a high-probability assumption that the true totals pass. Thus off the exceptional set each remaining count $p=T-x$ satisfies
$$
 |p-t/2|\le |x-t/2|+2|x-rT/h|+2(T/h)|r-h/2|<5eh.
$$
Any two such counts $p,q$ differ by less than $10eh$, and each exclusive capacity is at least $11eh$. Put $\min(s,p,q)$ positives in the remaining intersection. If this fills it, individual feasibility suffices for both remainders. Otherwise only the difference needs exclusive space. Hence the whole product of separate ranges extends jointly, even on a miss.

On the exceptional set at most two summed width units can be lost, with zero loss on fallback. Since $R_J$ dominates the joint expectation at $y_*$, $R_S-R_J\le20\exp(-h/1152)$. Divide by $R_S\ge1/h$. At $h=46080$ we have $20h<2^{20}<\exp(h/2304)$ and $h/2304-\log(20h)$ increases thereafter. $\square$

### When the worst-case improvement is strict

The upper bound uses one carefully chosen truth. To prove strictness in the other direction we use two particular audits that work **at every truth**. For every even $h\ge26$, in exactly the preceding design,
$$
 R_S-R_J\ \ge\ \frac{2}{h\binom{2h}{h}}>0.
$$
In particular, since $R_S\le2$, for even $h\ge46080$ the relative improvement is at least $1/(h\binom{2h}{h})$ but at most $\exp(-h/2304)$.

**Proof.** Put $n=h/2$ and take the audit equal to the complement of group $B$. Its separate total interval is $[0,2n]$: none of $B$ is observed. In $A$ we observe all $n$ exclusive members, say $x$ positives. The procedure still tests a candidate using the law at its **own** sample size, not conditional on avoiding $B$. Write $P$ for the retained numbers of positives among the $n$ unaudited members of $A$. We have $x\in P$: at total $2x$ complementing a half-sample within $A$ interchanges the counts $X$ and $2x-X$, so both inclusive tails at $x$ are at least half.

For $0\in P$ the upper tail at total $x$ must pass, requiring all $x$ positives to be sampled. For $n\in P$ the lower tail at total $x+n$ must pass, requiring all $n-x$ negatives to be sampled. The probability of including $j$ specified individuals is $\binom nj/\binom{2n}j\le 2^{-j}$ by the successive factors. Since at least one of $x,n-x$ is at least seven, one of those tails is at most $1/128$, below $1/80$. Thus $u-l\le n-1$ for $l=\min P$, $u=\max P$.

All unaudited members of $A$ are shared. The possible pairs of totals are precisely $(x+p,p+z)$, $p\in P$, $z\in\{0,\ldots,n\}$: place $p$ positives in the intersection and $z$ in the unaudited exclusive cell of $B$. The outside labels are already fixed. There is no fallback. The hull for $A$ is unchanged and the one for $B$ becomes $[l,u+n]$, losing at least one count.

The complement of $A$ gives the reverse shortening. These distinct labeled subsets each occur once among $\binom{2h}{h}$ draws. Other draws cannot increase width, including fallback. For each truth subtract the same two contributions, each worth at least $1/h$ times its probability, **before** maximizing the joint expectation. This proves the bound without identifying the maximizing truths. $\square$

The two audits need not retain the true totals. This proves neither a useful magnitude of improvement nor shortening on successful reports, a first strict size, or a result for other overlaps or budgets. [Earlier upper-bound audit](../../experiments/square-confidence-transfer-audit.md#review-uai) · [strictness and equal-maxima control](../../experiments/sparse-public-stopped-innovations.md#review-uai).

### A worst truth where shortening requires a miss

Strict improvement in unconditional risk need not mean narrower intervals when both intervals cover. In the same half-overlap design with $b=h$, for **every even $h\ge10^{44}$** there is a separate-risk maximizer at which **no** audit retaining both true totals shortens either interval. The cutoff is only sufficient. The truth may depend on $h$, but not on the draw.

**Choosing the truth.** Write $n=h/2$ and $W(t)=S(t)/\binom{2h}{h}$ for expected one-group width in counts. Complementing the labels interchanges the inclusive tails, so $W(t)=W(h-t)$. Take the smallest maximizer $t\le n$. Put $t$ positives in each exclusive cell and none in the intersection or outside. Separate risk is the sum of the two marginal expectations divided by $h$, regardless of their dependence. This truth realizes the maximum of each summand. We do not assume the center maximizes.

**There are many positives to spare.** We show $q=t/h>\eta=10^{-6}$. Conditional on a group's own audit size $r$, each inside subset is equally likely. For every fixed coloring the true total passes with probability at least $39/40$: for each inclusive tail the rejected counts have probability at most $1/80$ by taking the extreme rejected count toward the center [7, §6]. Now average this counting inequality over all $2^h$ colorings. Given the subset and observed colors, each possible remaining count accounts for at most a fraction
$$
 b_u=2^{-u}\binom{u}{\lfloor u/2\rfloor}\le (u+1)^{-1/2},\qquad u=h-r,
$$
of the completions. Indeed $b_0=1$, $b_{2j+1}=b_{2j+2}=b_{2j}(2j+1)/(2j+2)$ and $(2j+1)(2j+3)<(2j+2)^2$. An interval of width $w$ contains at most $w+1$ integers. Thus the conditional average width is at least $(39/40)\sqrt{u+1}-1$. Complementing the audit gives $r\le n$ with probability at least half. The maximum dominates the coloring average, so
$$
 W(t)\ge (39/80)\sqrt{n+1}-1/2>\sqrt h/5.
$$
This average is a device for bounding a maximum over fixed truths, not a label model.

For any retained total $T$ with observed count $x$, let $\mu=rT/h$. The sampling variance is at most $\min(\mu,h/4)$ by the without-replacement formula above. Chebyshev applied to the tail on the side of $x$ gives
$$
 |x-\mu|<D:=\sqrt{20h},\qquad |x-\mu|\le\sqrt{80\mu}\le\mu/2+40.
$$
Thus $\mu\le2t+80$ even on misses since $x\le t$. For $r\ge h/4$ the diameter of the retained totals is at most $8\sqrt{80(2t+80)}$. The audit size has mean $h/2$ and variance at most $h/4$, so the remaining event costs at most $h(4/h)=4$ expected counts. Consequently $\sqrt h/6<W(t)-4\le8\sqrt{80(2t+80)}$. If $q\le\eta$, squaring would give $1<36\cdot64\cdot80(2\eta+80/h)<1$.

**Success forces interior sample sizes.** Order the groups as $G,H$ either way. Write $r=r_G$ and $u=h-r$. The audit misses exactly $r$ people outside $G$ and samples $u$ there. All $t$ positives of $H$ are outside $G$. Hence $t-r\le x_H\le u$. At most $u$ shared members are missed and at most $r$ sampled, so $n-u\le r_H\le n+r$. If both totals pass, $|x_H-qr_H|<D$, whence
$$
 (1+q)\min(r,u)\ge t/2-D.
$$
Using $q\le1/2$ and $D\le\eta h/8$ gives $r_G,h-r_G\ge\beta h$ for both groups, where $\beta=\eta/4$. Every retained $G$ total differs from its truth by less than $2D/\beta$, applying the deviation bound twice. Yet the true remaining count $y_H=t-x_H$ satisfies
$$
 y_H\ge\eta\beta h-D>2D/\beta,
$$
since $D<5\sqrt h$ and $\eta\beta\sqrt h>5(1+2/\beta)$.

**Extending an endpoint.** Let $a,d,s$ be remaining capacities in the $G$ exclusive, $H$ exclusive and shared cells. The true residuals satisfy $y_G\le a$, $y_H\le d$. For any retained $G$ residual $p=T-x_G$ use $j=\max(0,p-a)$ shared positives. Individual feasibility gives $j\le s$, and $j\le\max(0,T-t)\le y_H$. Fill the exclusive cells with $p-j$ and $y_H-j$ positives. Both are feasible integers, and $H$ keeps its passing truth. Swapping groups realizes the other endpoints, not necessarily in the same filling. The truth itself precludes fallback. Thus both projections are unchanged on every success. $\square$

Success has probability at least $19/20$ by the four side bounds. The complement audits used above shorten on misses at this particular truth. We have neither located the joint maximizer nor attributed the difference of two maxima to misses under one common maximizer. [Counterexample and checks](../../experiments/square-abstract-bidirectional-equivalence.md#review-uai).

### Moving positives into the overlap

The obstruction above is not confined to an empty positive intersection. Keep exactly the same $t$, $q$, $\eta$, $\beta$, $D$, scalar test [7, §6] and even $h\ge10^{44}$. Put $\varepsilon=\eta\beta/2=1/(8\cdot10^{12})$. For **every** integer $0\le k\le\lfloor\varepsilon h\rfloor$, fix $k$ positives in the intersection, $t-k$ in each exclusive cell and none outside before drawing the audit. These counts are feasible since $\eta h<t\le h/2$. Each group still has total $t$, so the placement still maximizes the separate risk. On **every** simultaneous success the two projected intervals equal the two separate intervals.

**Proof.** Apply the strict inclusive-tail tests at each group's own sample size before any compatibility check. The deviation bound above applies to every passing total, including each truth on success. With $G,H$ in either order and $r=r_G$, $u=h-r$, we now have
$$
 t-k-r\le x_H\le u+k,\qquad h/2-u\le r_H\le h/2+r.
$$
Indeed, $t-k$ positives of $H$ lie outside $G$, where the audit misses $r$ people, and at most $k$ sampled positives of $H$ can be inside $G$. Comparing both extremes with $|x_H-qr_H|<D$ gives $(1+q)\min(r,u)>t/2-k-D$. Since $k+D\le\eta h/8$ and $q\le1/2$, both $r$ and $u$ exceed $\beta h$.

Write $M=2D/\beta$. As before, every passing total $T$ in $G$ has $|T-t|<M$. In both groups the true residual satisfies
$$
 y_G=t-x_G>\eta\beta h-D>k+M,
$$
because $(\eta\beta-\varepsilon)\sqrt h\ge1{,}250{,}000{,}000>5(1+2/\beta)$ and $D<5\sqrt h$.

Let $j_0$ be the actual number of unsampled shared positives and $a,d,s$ the same remaining capacities as above. It need not be true that $y_H\le d$ now. For any retained $p=T-x_G$, keep $H$ at its truth and use
$$
 j=\max(j_0,p-a).
$$
Indeed $p>k\ge j_0$, $p\le a+s$ and $p-a\le j_0+T-t<k+M<y_H$. Thus $j\le\min(s,p,y_H)$ and $0\le y_H-j\le y_H-j_0\le d$. Put $p-j$ positives in the first exclusive cell and $y_H-j$ in the second. All counts are integral; even a cell of capacity zero is respected. Swapping groups proves the other projection, without needing one completion for both extremes. The truth ensures that the fallback never applies. $\square$

This is a sufficient range, not a critical fraction. The placement describes the truth, not extra constraints on the completions. The argument neither conditions the scalar tests on success nor establishes a conditional risk comparison or a result for every maximizer.

### The first possible shortening on success

The small-fraction exclusion can be sharpened to a limit. Use the same uniform audit of $h$ among $2h$ people, two groups of size $h$ overlapping in $n=h/2$, all scores zero and labels initially missing. Fix the smallest maximizer $t$ of the separate expected count width above. For each $0\le k\le t$ put $k$ positives in the intersection, $t-k$ in **each** exclusive cell and none outside. Each placement still maximizes separate risk. Let $K_h$ be the first $k$ for which **some** labeled audit retains both true totals separately but the joint projection strictly shortens at least one interval. Use infinity if none exists.

**Theorem.** For every even $h\ge10^{44}$, with $q=t/h$ and $D=\sqrt{20h}$,
$$
 t/2-(1+16/q)D<K_h\le\lfloor t/2\rfloor .
$$
In particular $K_h/t\to1/2$ along even sizes. This concerns existence, not the probability of a shorter report given success.

**Proof.** The [coloring average and variance bounds](#a-worst-truth-where-shortening-requires-a-miss) depend only on the marginal design. Thus $10^{-6}<q\le1/2$, without assuming a unique or central maximizer. At own sample size $r$, observed count $x$, every separately retained total $T$ satisfies $|x-rT/h|<D$: both inclusive tails must exceed $1/80$ strictly [7, §§6.1–2]. This includes $r=0,h$.

Order the groups as $G,H$ with $G$ shortened. Let $a,d,s,b$ be the unsampled capacities in $G$ only, $H$ only, both and neither. Each is at most $n$ and their sum is $h$. For separately feasible residuals $p,z$ (totals minus observed counts), an integer shared residual exists precisely when
$$
 \max(0,p-a,z-d)\le\min(s,p,z),\qquad\text{equivalently}\qquad -d\le p-z\le a.
$$
Indeed take the right endpoint for the shared count and fill the two differences in the exclusives. Individual support gives $0\le p\le a+s$, $0\le z\le d+s$. The truth placement is not imposed on other completions. If $H$ retains residuals $[l_H,u_H]$, intersect the separate $G$ residual interval with $[l_H-d,u_H+a]$; no rounding is needed. On success the true residuals $y_G=t-x_G,y_H=t-x_H$ extend jointly, so fallback is impossible.

Write $r=h-a-s=d+b$, $e=a+d$, $g=t/2-k$. Success in $H$ gives $q(d+s)-D<y_H\le k+d$, hence
$$
 g<D+(1-q)d+q(n-s)\le D+\min(r,e).
$$
Both $d$ and $n-s$ are at most $r$ and $e$, using $a,b\le n$. This controls even a nearly empty own sample, where the scalar interval could be very wide.

Some retained $p=T-x_G$ was lost, so it cannot pair even with $y_H$. At the true pair the two slacks $a-y_G+y_H$ and $d-y_H+y_G$ exceed $qe-2D$: substitute $y_G=q(a+s)+E_G$, $y_H=q(d+s)+E_H$ with both errors below $D$ in absolute value and use $1-q\ge q$. Thus $|T-t|>qe-2D$. Yet applying the scalar bound twice in $G$ gives $r|T-t|<2Dh$. It follows that $qre<4Dh$, without dividing by either count. Since $r+e=h-s+d\ge n$, the larger is at least $h/4$ and the smaller is below $16D/q$. This proves the strict lower bracket, including zero capacities and either ordering of the groups.

For the upper bracket take $k=\lfloor t/2\rfloor$ and audit the complement of group $B$: all of $A$ only and all outsiders. This particular draw has probability $1/\binom{2h}{h}$. Group $B$ sees nobody and retains $[0,h]$. Group $A$ sees $x=\lceil t/2\rceil$ positives out of $n$. At truth $t$, complement symmetry within $A$ puts both inclusive tails at this upper middle integer at least at $1/2$, also for odd $t$. But at total $x$ the upper tail equals
$$
 \binom{n}{x}/\binom{h}{x}\le2^{-x}\le1/128<1/80,
$$
since $x\ge7$. Smaller totals are impossible. The remaining positives in $A$ therefore include at least one, and all are shared. Group $B$ loses zero while the truth still extends. This proves finiteness and the upper bound. Finally $(1+16/q)D/t\le(1+16\cdot10^6)10^6\sqrt{20/h}\to0$, giving both eventual brackets for every fixed tolerance. $\square$

No monotonicity in $k$, exact finite threshold, practically large gain or optimal conditional procedure follows. The [review](../../experiments/square-integrated-export-equivalence.md#review-uai) separates the inherited scalar inversion from this joint argument.

### How often does a successful audit shorten an interval?

Keep the preceding family, including the **smallest** maximizing total $t$, even $h\ge10^{44}$ and a placement fixed before sampling. Let $S$ denote separate acceptance of both true totals and $H$ strict shortening of either interval by joint projection. Set $p_h(k)=\Pr_k(H\mid S)$, $k_*=\lfloor t/2\rfloor$ and $N_h=\binom{2h}{h}$. Permutations within cells give bijections on labeled draws, so only $k$ matters here. The maximum below is over fixed truths, not a choice after observing the audit.

**Theorem.** With $D=\sqrt{20h}$ and $m=\lfloor16\cdot10^6 D\rfloor$,
$$
 \frac{2}{N_h}\le p_h(k_*)\le\max_{0\le k\le t} p_h(k)
 \le\frac{60}{19N_h}\sum_{i=0}^m\binom hi^2 .
$$
Consequently the natural logarithm divided by $h$ tends to $-\log 4$ both at $k_*$ and for the maximum. This is not a lower bound at every share: $p_h(0)=0$ here.

**Proof.** Each inside sample of size $r$ extends to $\binom{h}{h-r}$ labeled audits. Conditional on that group's own size alone, the true count therefore has the scalar hypergeometric law [7, §6]. Rejection in either inclusive tail at or below $1/80$ has probability at most $1/80$ on that side: take the last rejected point from the left or the first from the right, with zero cost for an empty tail. This includes empty samples and censuses. Average each bound over its own size and sum four error bounds. Thus $19N_h/20\le |S|\le N_h$, without independence. On $S$ the truth itself is a feasible joint completion, so fallback cannot contribute.

For any draw in $H\cap S$, take a shortened group $G$. In the preceding strip argument the product bound $qre<4Dh$ used only loss of an endpoint even when paired with the opposite **true** residual; it did not require a lower bound on $t/2-k$. Since $r+e\ge h/2$ and $q>10^{-6}$, we have $\min(r,e)\le m$, including $r=0$. The key point is that both counts measure exchanges from **fixed sets of size $h$**. For the audit $F$, $r$ counts elements of $F$ outside the complement of $G$. And $e$ counts elements of the symmetric difference $A\mathbin{\triangle} B$ missed by $F$. Thus $F$ differs by at most $m$ exchanges from one of just three centers: the two group complements and that symmetric difference.

At distance $i$ from one center, choose $i$ members to remove and $i$ nonmembers to insert. This gives exactly $\binom hi^2$ draws, with no additional choices of colors. A union bound over the three centers and division by $|S|$ gives the upper bound. Distance zero from the symmetric difference alone does not imply shortening: both residual sets then agree and can be filled entirely in the shared cell.

At $k_*$ the preceding complement witness works in **both** orientations. Each leaves one group unsampled, while the other sees $\lceil t/2\rceil$ positives at half size, retains the truth by symmetry and forces a positive shared residual. The two distinct draws give the lower bound after dividing by at most $N_h$. Finally $4^h/(2h+1)\le N_h\le4^h$ by the largest binomial coefficient, and $m<h/2$ here. The sum is at most $(m+1)h^{2m}$, whose logarithm is $O(\sqrt h\log h)=o(h)$. Squeezing gives both limits. $\square$

This separates possibility from frequency on the specified worst separate truths. [Leading exponent and attribution checks](../../experiments/square-italic-embedding-invariance.md#review-uai).

### The subexponential count at half share

**First lower bound.** At $k_*$ let $M_h=|S\cap H|$. Along even $h$,
$$
 \liminf\frac{\log M_h}{\sqrt h\log h}\ge\frac34\sqrt{\frac{10^{-6}}{1-10^{-6}}}>\frac3{4000},\qquad \log M_h=\Theta(\sqrt h\log h).
$$
The upper order is the three-center count above. For the lower bound, omit $i=\lfloor(3/4)\sqrt{hq/(1-q)}\rfloor$ positives from one exclusive cell of $A\triangle B$ and insert $i$ outsiders, where $q=t/h$. Both truths pass eventually. The untouched group requires all its remaining positives in the shared cell. The changed group separately accepts one fewer remaining positive than that minimum. The [proof](../../proofs/shortening-shell.md) pays for this full lattice step by summing exact changes in an inclusive tail; moving a normal quantile alone would not suffice. Thus at least $2\binom{\lceil t/2\rceil}{i}\binom{h/2}{i}$ labeled draws work. This does not give the limiting coefficient, an effective onset at $10^{44}$, a result for all shares or a practical width gain.

**Exact coefficient at the fixed half share.** Write $z=\Phi^{-1}(79/80)$ for the standard normal quantile. Along all even sizes in the same design,
$$
 \log M_h=(z+o(1))\sqrt h\log h,\qquad
 \log p_h(k_*)=-h\log4+(z+o(1))\sqrt h\log h.
$$
The [proof](../../proofs/half-share-coefficient.md) first shows $t/h\to1/2$ by comparing unconditional expected widths, not by assuming exact centrality. Near either complement only boundedly many exchanges can matter. Around $A\triangle B$, retention and a cut of a same-side endpoint permit at most $(z+o(1))\sqrt h$ exchanges. For any fixed $1<\lambda<z$ omit $2\lfloor\lambda\sqrt h/2\rfloor$ positives of one exclusive and replace them equally by shared positives and outsiders. This moves the two observations in opposite directions within the passing region. A discrete tail comparison then excludes a full integer from one projection while the truth still extends. The earlier outsider-only construction cannot reach this radius. These are labeled counts, not a useful frequency of improvement; neither a finite onset nor a coefficient for other shares follows.

**There is no second constant.** For this same truth write $R=\sqrt h$ and $D_h=(\log M_h-zR\log h)/R$. Through even sizes,
$$-\infty<\liminf D_h<\limsup D_h=z[2-\log(2z^2)].$$
The [lattice proof](../../proofs/half-share-lattice.md) shows why a continuous approximation alone misses the gap. Maximizing the number of labeled choices requires balancing the exclusive removals and splitting the insertions evenly between intersection and outside. When the fractional part of $zR/2$ tends to $1/4$, comparison of unconditional mean widths keeps $t$ within $O(R)$ of $h/2$. Near that balanced split the two integer offsets agree, precluding either cut. At even sizes with $zR/2$ approaching an integer from below at a suitable rate, a vanishing relative imbalance forces a whole integer cut while retaining both truths. This is a refinement of an exponentially rare count, not a practical gain or a formula for the exact lower limit.

**Why the center beats divergent drift on the quarter sequence.** For even $h$ nearest $4(j+1/4)^2/z^2$ (ties down), take any candidate $t'$ with $\beta=(n-t')/R\to+\infty$ and $\beta=O(\sqrt R)$. Let $W$ be unconditional mean separate count width. For independent centered normals $Y_0,V_0$ of variances $1/8,1/4$,
$$ W(n)-W(t')=2z\beta^2/R+\Pr\{\operatorname{dist}((z+2V_0)Y_0,\mathbb Z)<1/4\}-1/2+o(1). $$
The probability strictly exceeds one half. The [direct count](../../proofs/quarter-indicators.md) sums accepted candidate totals before taking limits, retaining the half-unit corrections for both strict tests. Together with the coarse bound on maximizing drift this excludes unbounded drift by subsequences. It does not establish that the center itself maximizes width, an effective onset or a useful size of joint improvement.

**Two witnesses near balance.** In the retained quarter-phase neighborhood the lower endpoints can be attained together, and likewise the uppers. Use the same audit for both completions. In each missed exclusive cell use as many ones as there were missed zeros under the generating truth; adjust just the shared fill for the sign. An [equivalent construction using only the record](../../proofs/quarter-completions.md) fills the intersection up to the smaller residual or its capacity. This explains the absence of shortening there without assuming the cut test. It does not imply compatibility of opposite endpoints, minimax optimality or a practically important gain.

## Sources

[3] https://userweb.ucs.louisiana.edu/~kxk4695/2022-LV-CS-2.pdf
[7] https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf
[24] https://arxiv.org/pdf/2604.21260v2
[33] https://arxiv.org/pdf/2301.09633v4
