# Almost-sure last-iterate SGD · ICML 2027 research backlog

**One manuscript:** `last-iterate-sgd`. D1–D9 are questions for this manuscript, not papers, trials or authorization to replace the [frozen decision](next.md). This record survives the submission. The goal is a sharp boundary between possible and impossible rates, not a longer list of lemmas.

Next ICML: D4: When sum 1/(n L(n)) converges under the D3 scale assumptions, can a deterministic horizon-free schedule guarantee an almost-sure last gap O(B_n) on every admissible instance for B_n=(L(n)/n)^(1/4), in particular at log power 1/4 plus any positive epsilon?

## What to work on

1. **D1 and D2 first.** The D1 reconstruction and D2 transfer have written proofs; neither has priority clearance. If a fatal gap appears, isolate it before relying on the affected proof. One bounded decision per key; split large tasks across cycles.
2. **D3 gives a boundary for movement. D4 next.** Test whether convergent mass permits an upper guarantee. This could settle the logarithmic infimum in the original model; D5 would need a different obstruction and D6–D8 change the quantifiers or oracle.
3. **Then rank unresolved questions** by mathematical significance, tractability, evidence for originality and chance of a definitive theorem in the time left. Compare the upper and lower routes directly; prefer a result that rules out one side. Record the strongest alternative, expected manuscript change and cost. A consequential formal gap can be a prerequisite, not a reason to delay testing a conjecture. Record skips and return conditions. Keep deferred questions even if they miss this submission.

The [calendar](publication.md) and [lab rules](agent-lab.md) take precedence. Protect the Dec 28 comparison, Dec 31 closest-proof and human checks, Jan 5 proof or sharp negative, Jan 10 dependency chain and Jan 12 draft. ICML title, abstract and authors lock **Jan 14, 23:59 AoE**; audit Jan 17, anonymous handoff Jan 20, full paper Jan 22, 23:59 AoE. Do not pivot a locked claim. Defer incompatible work explicitly, never move it to a fifth paper. Compare all four tracks at every handoff. Deferral is not stagnation; a manuscript deadlock cannot be reset by changing D numbers.

## Baseline and evidence boundary

The [single-log reconstruction](proofs/fixed-instance-audit.md) and [combined grade](experiments/recurrent-projected-shock-certificate-result.json) are the baseline below. The [current theorem](paper/last-iterate-sgd/lower-bound.md) uses D3's summability test, with D2 as a corollary. Put $\ell_n=\log(e+n)$, $b_n=(\ell_n/n)^{1/4}$, $S_n=\sum_{1\le k<n}a_k$ and $E(B)=\sum_{k\ge1}(a_k/B_k)^2$. All indices are positive. The [ledger](experiments/README.md) records earlier decisions; later work supersedes historical open-step labels, never historical receipts.

- **Order of choices:** for every infinite deterministic schedule of finite $a_k\ge0$, there exists one fixed objective and one fixed oracle protocol, selected before iteration, such that $\Pr(\limsup_n\Delta_n/b_n\ge 1/2)=1$. No dependence on a stopping horizon or realized noise. Here $\Delta_n=f(x_n)-\min_D f$ is the actual last-iterate gap. A positive limsup excludes little-o, not big-O at that same scale.
- **Model:** Euclidean projection $x_{k+1}=\Pi_D(x_k-a_k g_k)$, $D=[0,1]^2$, $x_1=(1,0)$. Globally convex, nonsmooth, 1-Lipschitz objective. The pre-response history $\mathcal F_k$ includes the step; $\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k)$ and $\mathbb E[\|g_k\|^2\mid\mathcal F_k]\le2$. A fixed protocol need not be stationary. Do not silently strengthen this oracle, randomize the schedule, interchange quantifiers, average iterates or substitute expectation, finite-horizon or high-probability statements.
- **Branches:** finite $E(b)$ uses arbitrarily late small $b_nS_n$ to choose all times before a single staircase. Divergent $E(b)$ uses independent designated shocks for deterministic steps, yielding a gap at least $b_{k+1}$ infinitely often. These are distinct instances; the choice of branch is made once. Overall [maturity](proofs/README.md) **2**, not 5. No full human audit or novelty claim. Consult each direction for scope and status.

## D1 Independent proof and novelty audit

**Status / significance.** [2026-12-26 comparison](experiments/deterministic-staircase-implication-audit.md) passed. Baseline quantifiers and constant above survived a second derivation, level 2. Retain as an attributed result, not a standalone novelty claim. The remaining choice is elementary: set all times after seeing the deterministic schedule but before fixing plateau heights. Priority and human verification remain open.

**Evidence.** [Movement and Hardy comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result), [staircase comparison](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply), [shock rescaling](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof), [initial search](experiments/select-icml-question-review.md) and [last source record](experiments/recurrent-projected-shock-certificate-sources.json). These are prior integrator checks, not independent clearance.

**Failures / obstacle.** The basic tail Cauchy–Schwarz estimate loses a log factor; low movement at some late times does not prove it at prescribed times. The inherited movement and shock methods are not standalone novelty. A different exponent alone ignores the weaker policy quantifier.

**What changed.** [Reconstruction §§1–5](proofs/fixed-instance-audit.md): a finite-energy block schedule has unbounded movement relative to the prescribed clocks. That shortcut fails, not the theorem. Hardy gives arbitrarily late low movement. Choosing times first lets the prior continuous interpolation and clock work; a centered kink and symmetric shocks suffice on the unit box. The separate audit of the written staircase and one-sided law found no broken step. The [source log](experiments/deterministic-staircase-implication-audit-sources.json) records the version, matching Hardy endpoint and limited search, including inaccessible OpenReview metadata. Recheck the following controls for priority before publication.

**Priority test.** Retrieve Ou, Paudice and Wang, arXiv:2611.24151v1 and subsequent versions. Recheck pp. 3–4, (2.1), §3.1 p. 7, Theorems 4.1–4.2 p. 10, Lemmas B.9–B.10 and (B.15)–(B.18) pp. 21–22, Appendix E pp. 35–38, especially (E.4)–(E.13). Try composing them with the discrete two-weight Hardy criterion in Okpoti, Persson and Wedestig, printed pp. 237–238, (1.3), (1.5), (1.9); check original attributions. Follow the [literature protocol](literature.md) for contemporaneous and later work, citations, errata and alternate terminology. Record exact versions, pages, equations, hypotheses, search limits and exclusions. Classify each step as inherited, routine adaptation, potentially original or unresolved. Is choosing times before the profile after knowing the schedule already implicit? Identify the smallest surviving argument, including the possibility of none.

**Reopen.** A concrete failed implication, valid witness, new version, closer theorem or unexamined reduction triggers re-audit. A citation gap alone is not a counterexample; an empty search is not priority evidence.

## D2 Iterated-logarithm lower bound

**Status / significance.** [2026-12-26 trial](experiments/iterated-log-staircase-transfer.md) passed, written level 2. For each deterministic schedule in the baseline model, one fixed instance chosen before randomness yields $\Delta_n\ge B_n/2$ infinitely often almost surely. Thus $\limsup_n\Delta_n/(\log n/n)^{1/4}=+\infty$ almost surely on that instance. This excludes big-O at the single-log endpoint, not at $B_n$. No adaptive, universal, IID, optimality or priority claim.

**Evidence.** [Proof and independent checks](proofs/iterated-log-transfer.md) · [Source log](experiments/iterated-log-staircase-transfer-sources.json). For $q_n=\log(e+\ell_n)$, $L_n=\ell_n q_n$, $B_n=(L_n/n)^{1/4}$, $w_n=1/(nL_n)$, the weight mass diverges by comparison with the derivative of $\log q(t)$. The uniform strict-tail bound is

$$B_k\sum_{n>k}w_n B_n\le4\sqrt{w_k}.$$

Finite $E(B)$ gives $\sum_{n\le N}w_nB_n S_n\le4\sqrt{E(B)\sum_{n\le N}w_n}$. Joint late witnesses define every plateau before iteration. Divergent $E(B)$ gives a nonsummable shock probability and post-update gaps at least $B_{k+1}$ infinitely often. Dyadic shells, the inclusive Hardy test, discrete clock increments and a conditional miss product check the steps separately. The diverging ratio $B_n/b_n=q_n^{1/4}$ works along **every** unbounded subsequence.

**Failures / obstacle.** Dyadic spikes can have infinite old energy but finite new energy (§1). The prescribed-time shortcut still fails (§3); one must select times before setting heights. Unregularized logs are unsuitable at the origin. The base movement certificate cannot be renamed. The [joint selection](proofs/StaircaseBarrier/Statement.lean) and [shock clock](proofs/ProjectedShock/Statement.lean) are parametric controls, not a complete formal verification. The scale change may be routine given D1. No standalone originality established.

**Next test.** D3 makes the movement threshold exact. Can D4 attain rates just above this excluded single-log endpoint?

**Reopen.** Revisit on a failed coefficient, clock, oracle or selection step, an admissible contrary upper bound or a closer prior implication. Record any exact violating sequence. A failed estimate blocks that proof, not the target.

## D3 General summability characterization

**Status / significance.** [2026-12-26 trial](experiments/weighted-movement-threshold.md) passed in writing (2). For finite positive nondecreasing $L_n$, put $B_n=(L_n/n)^{1/4}$. Divergence of $\sum_n 1/(nL_n)$ is equivalent to $\liminf_n B_n S_n=0$ for **every** deterministic nonnegative schedule of finite $E(B)$. No slow variation or decay of $B$ is needed for this equivalence. It replaces separate movement proofs for individual logarithms.

**Evidence.** [Proof §§2–6](proofs/weighted-movement.md) and [primary comparisons](experiments/weighted-movement-threshold-sources.json). The strict tail estimate with constant 4, a dyadic proof and a classical inclusive Hardy test give the forward direction. If $B_n$ also eventually decreases weakly to zero, divergence gives one fixed instance per deterministic schedule **of either energy** with $\Delta_n\ge B_n/2$ infinitely often almost surely. The staircase needs decay; the shock uses eventual monotonicity at the post-update index. This rules out little-o there; the [D2 scale ratio](proofs/weighted-movement.md#7-consequences-and-limits) rules out big-O at the smaller single-log scale. Priority unresolved.

**Failures / obstacle.** For convergent mass, $a_k=1/(kB_k)$ gives energy equal to that mass yet $B_n S_n\ge2^{-5/4}$ for every $n\ge2$. Joint smallness fails, and these designated shocks have summable probabilities. This defeats those proof steps, not all hard instances. The Hardy operator bound holds on both sides and cannot decide attainability.

**Next test.** D4: can convergent mass yield an all-instance guarantee? A big-O bound alone need not contradict a positive limsup. Necessity for the SGD obstruction itself remains open. Defer oscillatory, spiky or sparse scales outside the hypotheses; test the strict tail comparison and shifted clock separately if weakening them. Check additional finite iterated-log products against the same mass test, not as independent discoveries.

**Reopen.** A violating scale, weaker sufficient hypothesis, sharp weighted inequality or aligned upper/lower theorem changes the boundary. Restrict the class explicitly rather than discarding irregular counterexamples.

## D4 Matching upper bound

**Status / significance.** Next, unstarted conjecture (0). A matching guarantee could settle whether the infimum logarithmic exponent is $1/4$ and clarify which iterated factors are needed at the endpoint.

**Evidence.** [Closest upper comparison](experiments/select-icml-question-review.md#a-what-the-closest-results-do-and-do-not-imply); recheck Ou et al. Theorem 4.2 and its full proof, including its shifted index and the $1/2+\eta$ control. No improved upper bound recorded.

**Failures / obstacle.** No matching attempt recorded. D2 excludes the exponent $1/4$ itself in the stated deterministic model; whether this is the infimum remains open. The [D3 counter-schedule](proofs/weighted-movement.md#4-convergence-gives-a-counter-schedule) is a candidate, not an upper bound. A schedule tuned to the final horizon, a bound on an average, or a fixed-time tail probability is insufficient.

**Next test.** For every $\epsilon>0$, does there exist a deterministic horizon-free schedule (possibly depending on $\epsilon$) valid for every admissible instance with $\Delta_n=O(n^{-1/4}(\log n)^{1/4+\epsilon})$ almost surely? Specify permitted parameters, any random constant and burn-in. Trace each logarithm to its proof line. Compare alternative step schedules, martingale maximal inequalities, localization and blocking, with explicit summable exceptional events and control between block endpoints. Test the endpoint separately against D2 and the lower side of D3/D5.

**Reopen.** A sharper maximal estimate, schedule with controlled within-block movement, or a matched lower obstruction reopens the exact loss that blocked the proof.

## D5 Stronger logarithmic lower bounds toward 1/2

**Status / significance.** The movement barrier follows from [D3 §§4, 7](proofs/weighted-movement.md), written (2), not a separate trial. A stronger algorithmic lower bound remains conjectural (0).

**Evidence.** [Energy split](paper/last-iterate-sgd/lower-bound.md#proof), [weight comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) and [variance inversion](proofs/ProjectedShock/README.md#1-independent-checks) describe this strategy only.

**Failures / obstacle.** For $B_n=n^{-1/4}\ell_n^p$, $1/4<p\le1/2$, the mass converges. The D3 steps above defeat universal low movement on **all** large indices and the specified shocks do not recur. Repeating that construction alone cannot establish the stronger theorem; alternative hard instances are not excluded.

**Next test.** Can a different objective, multiscale geometry, correlated disturbances or another recurrence mechanism handle even the separating schedule? Verify conditional means, moments and nonanticipation. Compare the quantifiers and exponent against D4 before promoting either claim.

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

**Failures / obstacle.** Separate replays do not compose the implications. [D2 §6](proofs/iterated-log-transfer.md#6-conclusion-and-audit-boundary) and [D3 §7](proofs/weighted-movement.md#7-consequences-and-limits) record the changed movement scale and remaining interfaces. The general equivalence and conditional oracle are not formally established. No frozen end-to-end type yet. The installation control is not scientific evidence. Do not change a frozen proposition to get a pass.

**Next test.** Audit every input and output against the written quantifiers. Start with the finite movement-to-barrier interface or the first higher-risk gap exposed by D1. Then formalize the stochastic realization and combine the mutually exclusive energy cases into a single fixed-instance, almost-sure limsup statement. Follow the [freeze and replay rules](proofs/README.md); record exact imported types, open dependencies, axioms and manuscript correspondence. Do not report full verification until the composed implication replays and its meaning has been checked.

**Reopen.** A type mismatch, changed scale, failed replay, uncovered assumption or a stable new bridge. Use new names and receipts for changed targets.

## Cycle log

Append one dated row per new graded study using the [closeout format](agent-lab.md#icml-backlog-at-closeout). Preserve failures and evidence links. On other tracks record deferral, not progress. The row and the affected direction together are the record; retain older results in the trials and grades.

Baseline · 2026-12-25: [combined proof](experiments/recurrent-projected-shock-certificate.md) written; previous [COLT decision](experiments/colt-equal-delay-graph-implication.md) did not change it. Agenda setup only. No new trial, grade or independent audit.

- [colt-arrival-only-adaptation-audit](experiments/colt-arrival-only-adaptation-audit.md) — deferred: 2026-12-26 · Frozen COLT-only comparison ruled out direct transfers of the tested bounds, not the existence of an arrival-only learner. ICML evidence unchanged: combined deterministic proof at level 2, originality unresolved. D1 next for Dec 28: does the fixed staircase follow from prior work plus discrete Hardy? Reconstruct before comparing; Dec 31 closest-proof and human checks remain due.
- [deterministic-staircase-implication-audit](experiments/deterministic-staircase-implication-audit.md) — D1: 2026-12-26 · [Second proof](proofs/fixed-instance-audit.md), level 2: one fixed instance per deterministic schedule, limsup of last gap / b_n at least 1/2 almost surely. Prescribed times can fail; elementary height selection lets Hardy and prior methods suffice. Priority unresolved; retain as baseline. Can D2 rule out big-O on one instance?
- [iterated-log-staircase-transfer](experiments/iterated-log-staircase-transfer.md) — D2: 2026-12-26 · [Written proof](proofs/iterated-log-transfer.md), level 2: constant 4 in the tail test, gap at least B_n/2 infinitely often almost surely on one instance per deterministic schedule. Infinite single-log limsup excludes endpoint big-O. Priority and larger powers unresolved. D3: is the divergent mass criterion exact for the movement step?
- [weighted-movement-threshold](experiments/weighted-movement-threshold.md) — D3: 2026-12-26 · [Written proof](proofs/weighted-movement.md), level 2: for positive nondecreasing L, divergent mass iff every finite-energy schedule has zero movement liminf. With eventual weak decrease of B to zero, divergence gives gap at least B_n/2 infinitely often almost surely on one instance per deterministic schedule. Convergence defeats the movement step, not all SGD lower bounds. D4: is a matching upper guarantee attainable?
