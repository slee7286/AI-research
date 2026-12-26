# Almost-sure last-iterate SGD · ICML 2027 research backlog

**One manuscript:** `last-iterate-sgd`. D1–D9 are questions for this manuscript, not papers, trials or authorization to replace the [frozen decision](next.md). This record survives the submission. The goal is a sharp boundary between possible and impossible rates, not a longer list of lemmas.

Next ICML: D2: Does the regularized iterated-log scale pass the uniform weighted-tail test and both energy branches, forcing an infinite limsup relative to (log(n)/n)^(1/4) almost surely on one fixed instance per deterministic schedule?

## What to work on

1. **D1 and D2 first.** The D1 reconstruction is complete. At the next eligible ICML turn start D2 without asking: test its weighted estimate, then both branches. Do not wait for exhaustive priority clearance to test D2, or confuse a successful extension with clearance. If a fatal gap appears, isolate it before relying on the affected proof. One bounded decision per key; split large tasks across cycles.
2. **D3 next.** Extract the weakest reusable hypotheses and test the converse. Separate the scope of a proof method from the scope of the algorithmic problem.
3. **Then rank unresolved questions** by mathematical significance, tractability, evidence for originality and chance of a definitive theorem in the time left. Compare the upper and lower routes directly; prefer a result that rules out one side. Record the strongest alternative, expected manuscript change and cost. A consequential formal gap can be a prerequisite, not a reason to delay testing a conjecture. Record skips and return conditions. Keep deferred questions even if they miss this submission.

The [calendar](publication.md) and [lab rules](agent-lab.md) take precedence. Protect the Dec 28 comparison, Dec 31 closest-proof and human checks, Jan 5 proof or sharp negative, Jan 10 dependency chain and Jan 12 draft. ICML title, abstract and authors lock **Jan 14, 23:59 AoE**; audit Jan 17, anonymous handoff Jan 20, full paper Jan 22, 23:59 AoE. Do not pivot a locked claim. Defer incompatible work explicitly, never move it to a fifth paper. Compare all four tracks at every handoff. Deferral is not stagnation; a manuscript deadlock cannot be reset by changing D numbers.

## Baseline and evidence boundary

The [written theorem and proof](paper/last-iterate-sgd/lower-bound.md) and [combined grade](experiments/recurrent-projected-shock-certificate-result.json) are the baseline, not the outcome of an independent audit. Put $\ell_n=\log(e+n)$, $b_n=(\ell_n/n)^{1/4}$, $S_n=\sum_{1\le k<n}a_k$ and $E(B)=\sum_{k\ge1}(a_k/B_k)^2$. All indices are positive. The [ledger](experiments/README.md) records earlier decisions; later work supersedes historical open-step labels, never historical receipts.

- **Order of choices:** for every infinite deterministic schedule of finite $a_k\ge0$, there exists one fixed objective and one fixed oracle protocol, selected before iteration, such that $\Pr(\limsup_n\Delta_n/b_n\ge 1/2)=1$. No dependence on a stopping horizon or realized noise. Here $\Delta_n=f(x_n)-\min_D f$ is the actual last-iterate gap. A positive limsup excludes little-o, not big-O at that same scale.
- **Model:** Euclidean projection $x_{k+1}=\Pi_D(x_k-a_k g_k)$, $D=[0,1]^2$, $x_1=(1,0)$. Globally convex, nonsmooth, 1-Lipschitz objective. The pre-response history $\mathcal F_k$ includes the step; $\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k)$ and $\mathbb E[\|g_k\|^2\mid\mathcal F_k]\le2$. A fixed protocol need not be stationary. Do not silently strengthen this oracle, randomize the schedule, interchange quantifiers, average iterates or substitute expectation, finite-horizon or high-probability statements.
- **Branches:** finite $E(b)$ uses arbitrarily late small $b_nS_n$ to choose all times before a single staircase. Divergent $E(b)$ uses independent designated shocks for deterministic steps, yielding a gap at least $b_{k+1}$ infinitely often. These are distinct instances; the choice of branch is made once. Overall [maturity](proofs/README.md) **2**, not 5. No full human audit or novelty claim. All proposed extensions below are unverified.

## D1 Independent proof and novelty audit

**Status / significance.** [2026-12-26 comparison](experiments/deterministic-staircase-implication-audit.md) passed. Baseline quantifiers and constant above survived a second derivation, level 2. Retain as an attributed result, not a standalone novelty claim. The remaining choice is elementary: set all times after seeing the deterministic schedule but before fixing plateau heights. Priority and human verification remain open.

**Evidence.** [Movement and Hardy comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result), [staircase comparison](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply), [shock rescaling](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof), [initial search](experiments/select-icml-question-review.md) and [last source record](experiments/recurrent-projected-shock-certificate-sources.json). These are prior integrator checks, not independent clearance.

**Failures / obstacle.** The basic tail Cauchy–Schwarz estimate loses a log factor; low movement at some late times does not prove it at prescribed times. The inherited movement and shock methods are not standalone novelty. A different exponent alone ignores the weaker policy quantifier.

**What changed.** [Reconstruction §§1–5](proofs/fixed-instance-audit.md): a finite-energy block schedule has unbounded movement relative to the prescribed clocks. That shortcut fails, not the theorem. Hardy gives arbitrarily late low movement. Choosing times first lets the prior continuous interpolation and clock work; a centered kink and symmetric shocks suffice on the unit box. The separate audit of the written staircase and one-sided law found no broken step. The [source log](experiments/deterministic-staircase-implication-audit-sources.json) records the version, matching Hardy endpoint and limited search, including inaccessible OpenReview metadata. Next mathematical question: D2, still untested. Recheck the following controls for priority before publication.

**Priority test.** Retrieve Ou, Paudice and Wang, arXiv:2611.24151v1 and subsequent versions. Recheck pp. 3–4, (2.1), §3.1 p. 7, Theorems 4.1–4.2 p. 10, Lemmas B.9–B.10 and (B.15)–(B.18) pp. 21–22, Appendix E pp. 35–38, especially (E.4)–(E.13). Try composing them with the discrete two-weight Hardy criterion in Okpoti, Persson and Wedestig, printed pp. 237–238, (1.3), (1.5), (1.9); check original attributions. Follow the [literature protocol](literature.md) for contemporaneous and later work, citations, errata and alternate terminology. Record exact versions, pages, equations, hypotheses, search limits and exclusions. Classify each step as inherited, routine adaptation, potentially original or unresolved. Is choosing times before the profile after knowing the schedule already implicit? Identify the smallest surviving argument, including the possibility of none.

**Reopen.** A concrete failed implication, valid witness, new version, closer theorem or unexamined reduction triggers re-audit. A citation gap alone is not a counterexample; an empty search is not priority evidence.

## D2 Iterated-logarithm lower bound

**Status / significance.** Immediate extension, conjecture (0). Target an unbounded normalized limsup on **one** fixed instance per deterministic schedule, not merely a stronger constant or a family indexed by that constant.

**Evidence.** [Base coefficient proof](proofs/CriticalMovement/README.md#2-finite-cutoff-proof), [joint selection](proofs/StaircaseBarrier/README.md#2-joint-selection-before-constructing-the-function) and [shock clock](proofs/ProjectedShock/README.md#1-independent-checks) are controls only. No certificate here for the changed scale.

**Failures / obstacle.** No registered attempt on this scale. The unregularized double logarithm is unsuitable at small indices. The base movement certificate names a specific scale; reusing its conclusion by renaming it is invalid.

**Next test.** Freeze a positive regularization, for example $L(n)=\ell_n\log(e+\ell_n)$, $B_n=(L(n)/n)^{1/4}$, $w_n=1/(nL(n))$. Check asymptotic equivalence to the requested log–log expressions, $B_n\to0$, eventual clock comparison and $W_N=\sum_{n\le N}w_n\to\infty$. Prove or refute the uniform estimate

$$ B_k\sum_{n>k} w_n B_n \le C\sqrt{w_k}. $$

Check finite cutoffs first, strict lower index, coefficient powers and constants independent of $k,N$. Does Cauchy–Schwarz give $\sum_{n\le N} w_n B_n S_n\le C\sqrt{E(B)W_N}$ when $E(B)<\infty$? Independently try Hardy or a dyadic check. Re-split by **new** energy, not $E(b)$.

- Finite: verify bounded steps, one witness for both smallness conditions, decreasing heights, all bands of one convex function, oracle, crossing, projection and a gap at least a fixed positive multiple of $B_{n_j}$ at infinitely many selected times.
- Infinite: recheck the step-aware law including zeros and rare spikes, conditional moments, nonsummable shock mass, clipping and the post-update $B_{k+1}$ comparison. Prove the almost-sure statement on the same fixed instance within each branch.
- Finish only after justifying the passage from a positive limsup at $B_n$ to $\limsup_n \Delta_n/(\log(n)/n)^{1/4}=+\infty$ almost surely. Do not intersect events from different objectives. Recheck novelty separately.

**Reopen.** If a coefficient or clock fails, record the exact sequence and test an alternative weight or clock. A failed estimate blocks that proof, not the target. Revisit a claimed conclusion on an admissible contrary upper bound or a gap in either branch.

## D3 General summability characterization

**Status / significance.** Third priority, conjecture (0). Seek a theorem for a class of scales rather than a separate paper per logarithm.

**Evidence.** [Base movement](proofs/CriticalMovement/README.md), [scale-parametric barrier](proofs/StaircaseBarrier/Statement.lean), [shock assumptions](proofs/ProjectedShock/Statement.lean). No necessity theorem recorded.

**Failures / obstacle.** No general attempt recorded. Failure of the divergent-test argument when the weights have finite sum is not an SGD upper bound. Irregular scales may break tail comparisons or the shift from $k$ to $k+1$.

**Next test.** For positive $L$ and $B_n=(L(n)/n)^{1/4}$, is divergence of $\sum_n 1/(nL(n))$ sufficient for the deterministic-schedule lower bound? List what requires decay, monotonicity, local comparability or slow variation. Test finite iterated-log products, borderline powers and oscillatory, spiky or sparse sequences. Separately ask whether divergence is necessary (i) for the movement lemma, (ii) for the two constructions, (iii) for the actual lower bound. For convergent sums seek a separating schedule or an all-instance upper guarantee; specify which conclusion it negates. Keep positive limsup, infinite limsup, little-o and big-O in separate columns.

**Reopen.** A violating scale, weaker sufficient hypothesis, sharp weighted inequality or aligned upper/lower theorem changes the boundary. Restrict the class explicitly rather than discarding irregular counterexamples.

## D4 Matching upper bound

**Status / significance.** Queued, conjecture (0). Decide whether the infimum logarithmic exponent is $1/4$, whether it is attained, and which iterated factors are needed at the endpoint.

**Evidence.** [Closest upper comparison](experiments/select-icml-question-review.md#a-what-the-closest-results-do-and-do-not-imply); recheck Ou et al. Theorem 4.2 and its full proof, including its shifted index and the $1/2+\eta$ control. No improved upper bound recorded.

**Failures / obstacle.** No matching attempt recorded. A lower bound excluding little-o is not a refutation of big-O. A schedule tuned to the final horizon, a bound on an average, or a fixed-time tail probability is insufficient.

**Next test.** For every $\epsilon>0$, does there exist a deterministic horizon-free schedule (possibly depending on $\epsilon$) valid for every admissible instance with $\Delta_n=O(n^{-1/4}(\log n)^{1/4+\epsilon})$ almost surely? Specify permitted parameters, any random constant and burn-in. Trace each logarithm to its proof line. Compare alternative step schedules, martingale maximal inequalities, localization and blocking, with explicit summable exceptional events and control between block endpoints. Test the endpoint separately against D2 and the lower side of D3/D5.

**Reopen.** A sharper maximal estimate, schedule with controlled within-block movement, or a matched lower obstruction reopens the exact loss that blocked the proof.

## D5 Stronger logarithmic lower bounds toward 1/2

**Status / significance.** Queued, conjecture (0). A sharp limit of the current strategy would distinguish a technical barrier from an algorithmic one.

**Evidence.** [Energy split](paper/last-iterate-sgd/lower-bound.md#proof), [weight comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) and [variance inversion](proofs/ProjectedShock/README.md#1-independent-checks) describe this strategy only.

**Failures / obstacle.** No such lower theorem recorded. Convergence of the proposed test sum or failure of one shock law cannot exclude every hard instance.

**Next test.** For $B_n=n^{-1/4}\ell_n^p$, $1/4<p\le1/2$, seek a deterministic schedule with finite $E(B)$ but $B_nS_n$ eventually bounded away from zero. Check series and prefix on all large indices; specify exactly which implication breaks. If this route has a ceiling, try a different objective, multiscale geometry, correlated disturbances or another recurrence mechanism, verifying conditional means, moments and nonanticipation. Compare the quantifiers and exponent against D4 before promoting either claim.

**Reopen.** New geometry, an admissible dependence argument, or a schedule defeating a proposed obstruction. A method-specific counterexample retires only that method.

## D6 Adaptive and randomized learning rates

**Status / significance.** Queued, conjecture (0). Recover policy scope without sacrificing the scale by silently changing the game.

**Evidence.** [Conditional recurrence comparison](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof) and [schedule-dependent selection](proofs/StaircaseBarrier/README.md#2-joint-selection-before-constructing-the-function). Neither proves an adaptive result.

**Failures / obstacle.** Choosing the branch, staircase or test times from realized random steps is inadmissible. Independent innovations do not make events with random thresholds independent. No general extension recorded.

**Next test.** Start with randomized choices at time zero, then predictable history-dependent steps. Specify the filtration, learner coins, allowed policy inputs, visible step and order of policy, instance and draws. Can an instance fixed from the policy law alone handle both finite and infinite random energy events, including when both have positive probability? Test conditional Borel–Cantelli on the divergent event without conditioning on future information; separately seek nonretrospective finite-energy barriers. State the exact subclass and whether the conclusion is almost sure or only positive probability.

**Reopen.** A precommitted barrier or mixture with a proof of the required probability, a conditional recurrence lemma, or a separating admissible policy. Never select the hard instance after seeing a trajectory.

## D7 Universal hard instance

**Status / significance.** Queued, conjecture (0). Decide whether schedule dependence is essential, separately from allowing random policies.

**Evidence.** [Quantifier comparison](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply); compare Ou et al. Theorem 4.1, §3.1 and Appendix E at their exact normalization before upgrading it.

**Failures / obstacle.** Reversing $\forall a\,\exists I$ is not licensed. Predetermined sparse times need not coincide with the movement witnesses. A common instance is not automatically a common probability-one event.

**Next test.** Fix one objective, initial state and oracle protocol before **all deterministic schedules**, then consider predictable policies. Can one geometry handle all finite-energy schedules while the same protocol handles the divergent case? Try schedules designed against that geometry. Distinguish $\exists I\,\forall\pi:\Pr_I(E_\pi)=1$ from $\exists I:\Pr_I(\forall\pi\ E_\pi)=1$; the latter needs a common coupling and measurable statement, not an uncountable intersection argument. A policy defeating a proposed instance refutes that witness only.

**Reopen.** A uniform selection argument, a valid simultaneous-event construction or a theorem giving an escaping policy for every proposed instance.

## D8 Fixed IID sample-loss oracle

**Status / significance.** Queued, conjecture (0). Identify which oracle freedoms create the obstruction and whether it applies to conventional stochastic optimization.

**Evidence.** [Sample-loss representation](paper/last-iterate-sgd/lower-bound.md#infinite-energy-a-single-adverse-response-suffices) and [fixed deterministic branch](proofs/StaircaseBarrier/README.md#3-a-fixed-objective-and-admissible-oracle). The latter permits a degenerate distribution; the former changes its law with time and step.

**Failures / obstacle.** Fresh IID uniforms used to implement a changing law are not IID sample losses. Uniform second moments do not supply bounded gradients or sub-Gaussian tails. No stationary replacement recorded.

**Next test.** For a given deterministic schedule can one choose a **single** distribution of convex losses and one fixed subgradient rule depending only on query and fresh IID sample, with the required population objective and conditional moments? Audit tail mass across scales, integrability, measurability and recurrence without hidden time or step access. Separately vary stationarity, step visibility, almost-sure bounded gradients and conditional sub-Gaussian noise, specifying constants and whether the assumption is on raw gradients or centered errors. Seek a contrary upper guarantee in each stronger model.

**Reopen.** A time-independent sample construction, a tail obstruction or a matching upper theorem in a precisely identified subclass. Failure of the current two-point law does not rule out other IID models.

## D9 Complete formal verification

**Status / significance.** Partial coverage. Three supporting propositions have level-5 records; the combined theorem remains level 2. Prioritize bridges that could change the theorem's validity. Formal correctness does not decide priority.

**Evidence.** The frozen types, not informal names, define coverage:

|Proposition|What the caller must still supply|
|---|---|
|[CriticalMovement](proofs/CriticalMovement/Statement.lean) · [audit](proofs/CriticalMovement/audit.json)|Specific base scale, positive indices and strict prefix. Prove decay, simultaneous witnesses and a global step bound for the finite branch. New scales require new proofs.|
|[StaircaseBarrier](proofs/StaircaseBarrier/Statement.lean) · [audit](proofs/StaircaseBarrier/audit.json)|Bounded steps, positive scale and joint late smallness. Translate scalar supports, kink, minimum and clipping into a convex Lipschitz Euclidean instance, admissible oracle and last gap.|
|[ProjectedShock](proofs/ProjectedShock/Statement.lean) · [audit](proofs/ProjectedShock/audit.json)|Event measurability, masses, independence, empty zero-step events and late scale conditions. Construct uniforms and the pre-response filtration, adapted iterates, conditional moments, subgradients and projection. Match event index $i$ to step $i+1$ and post-event time $i+2$.|

**Failures / obstacle.** Separate replays do not compose the implications. No frozen end-to-end type yet. The installation control is not scientific evidence. Do not change a frozen proposition to get a pass.

**Next test.** Audit every input and output against the written quantifiers. Start with the finite movement-to-barrier interface or the first higher-risk gap exposed by D1. Then formalize the stochastic realization and combine the mutually exclusive energy cases into a single fixed-instance, almost-sure limsup statement. Follow the [freeze and replay rules](proofs/README.md); record exact imported types, open dependencies, axioms and manuscript correspondence. Do not report full verification until the composed implication replays and its meaning has been checked.

**Reopen.** A type mismatch, changed scale, failed replay, uncovered assumption or a stable new bridge. Use new names and receipts for changed targets.

## Cycle log

Append one dated row per new graded study using the [closeout format](agent-lab.md#icml-backlog-at-closeout). Preserve failures and evidence links. On other tracks record deferral, not progress. The row and the affected direction together are the record; retain older results in the trials and grades.

Baseline · 2026-12-25: [combined proof](experiments/recurrent-projected-shock-certificate.md) written; previous [COLT decision](experiments/colt-equal-delay-graph-implication.md) did not change it. Agenda setup only. No new trial, grade or independent audit.

- [colt-arrival-only-adaptation-audit](experiments/colt-arrival-only-adaptation-audit.md) — deferred: 2026-12-26 · Frozen COLT-only comparison ruled out direct transfers of the tested bounds, not the existence of an arrival-only learner. ICML evidence unchanged: combined deterministic proof at level 2, originality unresolved. D1 next for Dec 28: does the fixed staircase follow from prior work plus discrete Hardy? Reconstruct before comparing; Dec 31 closest-proof and human checks remain due.
- [deterministic-staircase-implication-audit](experiments/deterministic-staircase-implication-audit.md) — D1: 2026-12-26 · [Second proof](proofs/fixed-instance-audit.md), level 2: one fixed instance per deterministic schedule, limsup of last gap / b_n at least 1/2 almost surely. Prescribed times can fail; elementary height selection lets Hardy and prior methods suffice. Priority unresolved; retain as baseline. Can D2 rule out big-O on one instance?
