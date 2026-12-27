# Almost-sure last-iterate SGD · ICML 2027 research backlog

**One manuscript:** `last-iterate-sgd`. D1–D9 are questions for this manuscript, not papers, trials or authorization to replace the [frozen decision](next.md). This record survives the submission. The goal is a sharp boundary between possible and impossible rates, not a longer list of lemmas.

Next ICML: D1: Does the closest primary work state or immediately imply the full summability criterion for almost-sure last gaps of projected SGD, including one fixed infinite-limsup instance per deterministic schedule, or what is the first missing inference?

## What to work on

1. **Read the [cycle log](#cycle-log) before choosing.** The [D1 reconstruction](experiments/deterministic-staircase-implication-audit-result.json), [D2 endpoint exclusion](experiments/iterated-log-staircase-transfer-result.json) and [D3 movement test](experiments/weighted-movement-threshold-result.json) passed in that order at written level 2. Do not restart them because priority is open. Isolate any concrete proof defect before relying on the affected result.
2. **Central result:** [Theorem 1](paper/last-iterate-sgd/README.md) now characterizes almost-sure big-O and little-o for deterministic projected SGD on the stated class. [D3 enlargement](proofs/tail-capped-enlargement.md) passed in writing; [D1](proofs/upper-attribution.md) shows why the D4 upper bound needs modest attribution. **Next: D1, the combined implication.** An improved exponent alone is not a novelty argument.
3. **At every handoff**, answer in the trial: what is established, what is demonstrably original, what is the strongest reviewer objection, what next test most improves the paper, and does further research beat consolidation and audit? Give evidence, tractability, cost and the next gate. Use the [decision rules](#deciding-what-the-evidence-settles); update the summary, affected directions and [matrix](paper/last-iterate-sgd/attribution.md) together when warranted. One bounded decision per key; deferred questions survive submission.

### Priorities within ICML · 27 December 2026

Resolve threats to **correctness** first, then defensible originality, completeness, meaningful generality, clarity and elegance, and only then extensions. A concrete defect interrupts promotion. This is a research order, not permission to delay writing or override a frozen decision.

1. **Complete the characterization — written, level 2.** For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero and $B_n=(L_n/n)^{1/4}$, finite mass is equivalent to attainability of either almost-sure guarantee. Divergence forces infinite limsup almost surely on one fixed instance per schedule. See D3 for the proof, failed shortcut and reopening conditions; the log threshold is a corollary.
2. **Audit novelty and prior implication — largest publication risk.** Start with one attempt to derive the full criterion from the closest primary work. Then close the [matrix search queue](paper/last-iterate-sgd/attribution.md#open-primary-source-audit-in-order-of-risk) in bounded decisions: exact stochastic optimization series criteria and necessary/sufficient almost-sure rates, earlier retained descent, variable smoothing and normalized supermartingales, the sources behind OPW's envelope inequalities, Abel–Dini–Pringsheim comparisons, weighted Hardy and arbitrarily slow convergence, second-moment last-iterate lower bounds, abstract-only and concurrent leads. Record explicit versus immediate versus nontrivial extension versus genuinely new, with assumptions, order, proof lines and unresolved risks. A check of two papers is not an exhaustive audit.
3. **Try to break the whole theorem independently.** Give a stochastic optimization specialist the [self-contained proof package](paper/last-iterate-sgd/README.md), not grades as premises. First reconstruct from the statement alone. Try to falsify schedule–instance–draw order, oracle measurability and conditional moments, fixed versus horizon-dependent data, strict prefixes and shifted indices, irregular plateaus and both caps. Separate positive from infinite limsup, little-o from big-O, and per-instance events from simultaneous ones. Check retained descent with the same proximal point, normalized convergence, countable intersections and random eventual constants. Cross-check with [dyadic localization](proofs/dyadic-shadow.md) including stopping, overlap and all-index coverage. Log discrepancies by line; keep the shortest sound derivation in the paper and alternatives as checks. Independent audit not yet done.
4. **Test inexpensive same-model generality.** Map which step needs the box, dimension, compactness, unit constants or starting point. Try arbitrary finite-dimensional Euclidean spaces, nonempty compact convex sets, general Lipschitz and conditional raw second-moment bounds and arbitrary feasible starts for sufficiency. Then test closed convex sets with an attained minimum, especially measurability and integrability without bounded diameter. Necessity over a class containing the hard box is not hardness on every set or at every constant. In D3/D4 isolate the weakest separate regularity assumptions. The identity $\sum 1/(nL_n)=\sum 1/(n^2B_n^4)$ is already in Theorem 1; weakening monotonicity of $nB_n^4$ or eventual decrease of $B_n$ requires proof. Drop generality without a material gain.
5. **Consolidate and formalize selectively.** The [draft](paper/last-iterate-sgd/README.md) leads with the question and the gap between prior statements, then model, criterion, schedule, impossibility proof, unattained log infimum and limits. Refine the precise residual gap after D1. Freeze stable D9 interfaces for movement, enlargement, deterministic-to-stochastic bridges and consequential upper steps; do not let full Lean coverage displace drafting, attribution or independent review.
6. **Selective extensions, active but conditional:** D6 predictable or randomized schedules, then D8 fixed IID losses, then D7 a universal instance. Re-rank on a concrete lead, tractability and originality. If D1 materially erodes the contribution, consider advancing the strongest separation earlier. Otherwise require slack before freeze and draft; a rigorous explanation of a changed threshold beats unrelated extra breadth. D5 stays retired absent a defect in the established upper guarantee or a genuinely different model.

The [calendar](publication.md) and [lab rules](agent-lab.md) take precedence. Protect the Dec 28 comparison, Dec 31 closest-proof and human eligibility checks, Jan 5 evidence freeze, Jan 10 complete theorem and dependency chain and Jan 12 full draft readiness. ICML title, abstract and authors lock **Jan 14, 23:59 AoE**; independent audit Jan 17, anonymous handoff Jan 20, full paper Jan 22, 23:59 AoE. Do not pivot a locked claim. Defer incompatible work explicitly, never move it to a fifth paper. Compare all four tracks at every handoff. Deferral is not stagnation; a manuscript deadlock cannot be reset by changing D numbers.

## Deciding what the evidence settles

For each target $B$, distinguish two different claims in the **same** model:

- **Attainable big-O:** one deterministic schedule for the target, chosen before the instance, such that for every instance, almost surely there are finite $C,N$ with $\Delta_n\le C B_n$ for all $n\ge N$. The event, constant and burn-in may depend on the instance. The schedule cannot depend on the horizon.
- **Failure of that guarantee:** for every such schedule, one fixed instance on which $\limsup_n\Delta_n/B_n=+\infty$ with **positive probability**. The requested almost-sure obstruction is stronger. A positive finite limsup can coexist with big-O. Do not use an instance that changes with $C$ or $N$.

|Evidence at closeout|What it changes in the paper|Next decisive question, not an extra arm|
|---|---|---|
|D4 gives little-o at finite mass; D3 enlargement excludes big-O at divergent mass (written)|An exact criterion for both guarantees in the stated class. Unattained log-power infimum $1/4$, not a fastest rate.|D1: what remains after combining earlier estimates, classical comparisons and the changed order of choices?|
|D4 proves only a restricted case, or the proof stops|Retain the exact subclass or the first unproved inequality. Pointwise bounds at block endpoints leave intermediate last iterates open.|Does a different estimate remove the identified loss? If a hypothesis changed, label the new model rather than claiming a match.|
|An admissible instance defeats the D4 schedule|Reject that schedule at that scale, not the existence of a schedule.|Can D5 cover **every** deterministic schedule at that scale, or does a different D4 schedule avoid the witness?|
|A prior proof supplies the conclusion, or a dependency fails|Change attribution or narrow the claim. Do not upgrade a proof because it passed a structural check.|Which implication survives a line-by-line comparison (D1), and which exact Lean interface would decide the dispute (D9)?|

Use these rules to plan the successor, not to add an unregistered arm. Resolve an apparent contradiction by checking the scale, schedule class, instance order, oracle and event first. A candidate characterization calls for attribution and independent audit before D6–D8. Prioritize a D9 check sooner if a missing implication threatens the result.

## Baseline and evidence boundary

The [single-log reconstruction](proofs/fixed-instance-audit.md) and [combined grade](experiments/recurrent-projected-shock-certificate-result.json) are the historical baseline below. The [current theorem](paper/last-iterate-sgd/README.md) pairs D4 with [D3's lower bound](paper/last-iterate-sgd/lower-bound.md#theorem) **at an enlarged scale**; it does not require D2 separately. Put $\ell_n=\log(e+n)$, $b_n=(\ell_n/n)^{1/4}$, $S_n=\sum_{1\le k<n}a_k$ and $E(B)=\sum_{k\ge1}(a_k/B_k)^2$. All indices are positive. The [ledger](experiments/README.md) records earlier decisions; later work supersedes historical open-step labels, never historical receipts.

- **Order of choices:** for every infinite deterministic schedule of finite $a_k\ge0$, there exists one fixed objective and one fixed oracle protocol, selected before iteration, such that $\Pr(\limsup_n\Delta_n/b_n\ge 1/2)=1$. No dependence on a stopping horizon or realized noise. Here $\Delta_n=f(x_n)-\min_D f$ is the actual last-iterate gap. A positive limsup excludes little-o, not big-O at that same scale.
- **Model:** Euclidean projection $x_{k+1}=\Pi_D(x_k-a_k g_k)$, $D=[0,1]^2$, $x_1=(1,0)$. Globally convex, nonsmooth, 1-Lipschitz objective. The pre-response history $\mathcal F_k$ includes the step; $\mathbb E[g_k\mid\mathcal F_k]\in\partial f(x_k)$ and $\mathbb E[\|g_k\|^2\mid\mathcal F_k]\le2$. A fixed protocol need not be stationary. Do not silently strengthen this oracle, randomize the schedule, interchange quantifiers, average iterates or substitute expectation, finite-horizon or high-probability statements.
- **Branches:** finite $E(b)$ uses arbitrarily late small $b_nS_n$ to choose all times before a single staircase. Divergent $E(b)$ uses independent designated shocks for deterministic steps, yielding a gap at least $b_{k+1}$ infinitely often. These are distinct instances; the choice of branch is made once. Overall [maturity](proofs/README.md) **2**, not 5. No full human audit or novelty claim. Consult each direction for scope and status.

## D1 Independent proof and novelty audit

**Current focus.** [Combined attribution matrix](paper/last-iterate-sgd/attribution.md), 2026-12-27. The synthesis is the candidate contribution, not a claim of priority. Try to erase it by an explicit prior theorem or an immediate deduction. Identify the first indispensable extra step or concede none. Test the enlarged scale and one-instance obstruction as well as the upper result. Separate this literature question from the independent proof audit in priority 3.

**Status / significance.** [2026-12-26 comparison](experiments/deterministic-staircase-implication-audit.md) passed. Baseline quantifiers and constant above survived a second derivation, level 2. Retain as an attributed result, not a standalone novelty claim. The remaining choice is elementary: set all times after seeing the deterministic schedule but before fixing plateau heights. Priority and human verification remain open.

**Evidence.** [Movement and Hardy comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result), [staircase comparison](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply), [shock rescaling](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof), [initial search](experiments/select-icml-question-review.md) and [original combined sources](experiments/recurrent-projected-shock-certificate-sources.json). These are alternate derivations and checks by the integrator, not an independent referee report.

**Failures / obstacle.** The basic tail Cauchy–Schwarz estimate loses a log factor; low movement at some late times does not prove it at prescribed times. The inherited movement and shock methods are not standalone novelty. A different exponent alone ignores the weaker policy quantifier.

**What changed.** [Reconstruction §§1–5](proofs/fixed-instance-audit.md): a finite-energy block schedule has unbounded movement relative to the prescribed clocks. That shortcut fails, not the theorem. Hardy gives arbitrarily late low movement. Choosing times first lets the prior continuous interpolation and clock work; a centered kink and symmetric shocks suffice on the unit box. The separate audit of the written staircase and one-sided law found no broken step. The [source log](experiments/deterministic-staircase-implication-audit-sources.json) records the version, matching Hardy endpoint and limited search, including inaccessible OpenReview metadata. Recheck the following controls for priority before publication.

**Priority test.** Retrieve Ou, Paudice and Wang, arXiv:2611.24151v1 and subsequent versions. Recheck pp. 3–4, (2.1), §3.1 p. 7, Theorems 4.1–4.2 p. 10, Lemmas B.9–B.10 and (B.15)–(B.18) pp. 21–22, Appendix E pp. 35–38, especially (E.4)–(E.13). Try composing them with the discrete two-weight Hardy criterion in Okpoti, Persson and Wedestig, printed pp. 237–238, (1.3), (1.5), (1.9); check original attributions. Follow the [literature protocol](literature.md) for contemporaneous and later work, citations, errata and alternate terminology. Record exact versions, pages, equations, hypotheses, search limits and exclusions. Classify each step as inherited, routine adaptation, potentially original or unresolved. Is choosing times before the profile after knowing the schedule already implicit? Identify the smallest surviving argument, including the possibility of none.

**Upper attribution, 2026-12-26.** [Trial](experiments/finite-mass-upper-attribution.md) passed, [written ledger §§1–6](proofs/upper-attribution.md), level 2. OPW v1 Theorem 4.2 gives schedule existence above log power $1/2$, not our exact steps by statement. With $a_k=1/(kB_k)$ and normalization $1/B_k$, their coarse deterministic (B.22) test with bounded normalized smoothing works exactly for finite $\sum 1/(k\sqrt{L_k})$. It fails at power $3/8$ despite finite mass; that is not a failure of SGD. The intermediate support line in the proof of (B.9) and descent in (B.10), p. 20, **together** give D4 under its full hypotheses: keep the same proximal norm and intersect countably many bias tolerances. The [manuscript](paper/last-iterate-sgd/upper-bound.md#sufficiency-by-retaining-descent) credits a short corollary, not a new localization requirement.

**Open priority check.** [Bounded search](experiments/finite-mass-upper-attribution-sources.json) found related decreasing smoothing in Condat and Richtárik, Lemma 3.5 p. 13, but for a different update. One citation graph was rate-limited. Before claiming originality, check whether prior work behind OPW pp. 19–20, revisions or contemporaries already combine these lines for nonsmooth explicit steps and the same all-iterate event. Check the combined criterion, not just its exponent. Reopen on a version, aligned implication or faulty cancellation; identical estimates alone neither clear priority nor establish the sharper statement unchanged.

**Lower attribution still pending.** Try to derive the strict-prefix criterion, the separating schedule and the fixed-instance transfer from the cited proofs. For each step distinguish direct implication, a change of weights or clock, and a genuinely missing argument. Compare [D3 §§1, 3–4](proofs/weighted-movement.md) with the [versioned locators](experiments/weighted-movement-threshold-sources.json), including the inclusive Hardy endpoint, printed pp. 239–241, (2.1), Theorem 1(i), Remark 1(i)*. The three studies checked the same two core texts; do not count these as independent searches for priority. Revisit inaccessible records, newer versions and forward citations before promotion. If no step survives, change the contribution statement.

**Reopen.** A concrete failed implication, valid witness, new version, closer theorem or unexamined reduction triggers re-audit. A citation gap alone is not a counterexample; an empty search is not priority evidence.

## D2 Iterated-logarithm lower bound

**Status / significance.** [2026-12-26 trial](experiments/iterated-log-staircase-transfer.md) passed, written level 2. For each deterministic schedule in the baseline model, one fixed instance chosen before randomness yields $\Delta_n\ge B_n/2$ infinitely often almost surely. Thus $\limsup_n\Delta_n/(\log n/n)^{1/4}=+\infty$ almost surely on that instance. This excludes big-O at the single-log endpoint, not at $B_n$. No adaptive, universal, IID, optimality or priority claim.

**Evidence.** [Proof and independent checks](proofs/iterated-log-transfer.md) · [Source log](experiments/iterated-log-staircase-transfer-sources.json). For $q_n=\log(e+\ell_n)$, $L_n=\ell_n q_n$, $B_n=(L_n/n)^{1/4}$, $w_n=1/(nL_n)$, the weight mass diverges by comparison with the derivative of $\log q(t)$. The uniform strict-tail bound is

$$B_k\sum_{n>k}w_n B_n\le4\sqrt{w_k}.$$

Finite $E(B)$ gives $\sum_{n\le N}w_nB_n S_n\le4\sqrt{E(B)\sum_{n\le N}w_n}$. Joint late witnesses define every plateau before iteration. Divergent $E(B)$ gives a nonsummable shock probability and post-update gaps at least $B_{k+1}$ infinitely often. Dyadic shells, the inclusive Hardy test, discrete clock increments and a conditional miss product check the steps separately. The diverging ratio $B_n/b_n=q_n^{1/4}$ works along **every** unbounded subsequence.

**Failures / obstacle.** Dyadic spikes can have infinite old energy but finite new energy (§1). The prescribed-time shortcut still fails (§3); one must select times before setting heights. Unregularized logs are unsuitable at the origin. The base movement certificate cannot be renamed. The [joint selection](proofs/StaircaseBarrier/Statement.lean) and [shock clock](proofs/ProjectedShock/Statement.lean) are parametric controls, not a complete formal verification. The scale change may be routine given D1. No standalone originality established.

**Next test.** Keep the [single-log corollary](paper/last-iterate-sgd/lower-bound.md#passing-to-the-endpoint) as a check. D3 now also excludes big-O at this iterated-log scale by a further enlargement. Do not repeat D2 for an extra logarithm unless the proposed scale separates a new upper and lower claim or challenges a D3 assumption.

**Reopen.** Revisit on a failed coefficient, clock, oracle or selection step, an admissible contrary upper bound or a closer prior implication. Record any exact violating sequence. A failed estimate blocks that proof, not the target.

## D3 General summability characterization

**Status / significance.** [2026-12-26 trial](experiments/weighted-movement-threshold.md) passed in writing (2). For finite positive nondecreasing $L_n$, put $B_n=(L_n/n)^{1/4}$. Divergence of $\sum_n 1/(nL_n)$ is equivalent to $\liminf_n B_n S_n=0$ for **every** deterministic nonnegative schedule of finite $E(B)$. No slow variation or decay of $B$ is needed for this equivalence. It replaces separate movement proofs for individual logarithms.

**Evidence.** [Proof §§2–6](proofs/weighted-movement.md) and [primary comparisons](experiments/weighted-movement-threshold-sources.json). The strict tail estimate with constant 4, a dyadic proof and a classical inclusive Hardy test give the forward direction. If $B_n$ also eventually decreases weakly to zero, divergence gives one fixed instance per deterministic schedule **of either energy** with $\Delta_n\ge B_n/2$ infinitely often almost surely. The staircase needs decay; the shock uses eventual monotonicity at the post-update index. This rules out little-o there; the [D2 scale ratio](proofs/weighted-movement.md#7-consequences-and-limits) rules out big-O at the smaller single-log scale. Priority unresolved.

**Failures / obstacle.** For convergent mass, $a_k=1/(kB_k)$ gives energy equal to that mass yet $B_n S_n\ge2^{-5/4}$ for every $n\ge2$. Joint smallness fails, and these designated shocks have summable probabilities. This defeats those proof steps, not all hard instances. The Hardy operator bound holds on both sides and cannot decide attainability.

**Update from [D4](proofs/dyadic-shadow.md#5-transfer-to-the-actual-last-iterate).** Under the additional decay and monotonicity of $B$, finite mass is now necessary and sufficient for a deterministic schedule guaranteeing little-o almost surely for every instance. This uses a separate all-iterate proof, not a converse inferred from the movement test.

**Big-O resolved in writing (2), 2026-12-27.** [Trial](experiments/tail-capped-mass-enlargement.md) · [proof §§1–4](proofs/tail-capped-enlargement.md) · [sources](experiments/tail-capped-mass-enlargement-sources.json). On a nondecreasing tail $t_n=n/L_n\ge1$ cap the multiplier by one plus accumulated mass, $\sqrt{t_n}$ and its preceding value times $t_n/t_{n-1}$. It never decreases, freezes on clock plateaus and tends to infinity on the whole tail. Thus $M_n=L_n h_n$ is nondecreasing with $M_n/n$ eventually nonincreasing to zero. Inclusive-sum comparison preserves divergence. Apply the lower proof once at $T_n=(M_n/n)^{1/4}$, splitting on $E(T)$, not $E(B)$. On one fixed instance per deterministic schedule, $\limsup\Delta_n/B_n=+\infty$ almost surely; no random eventual constant survives. Together with D4 this proves the three-way equivalence.

**Failure and reserve.** Partial sums alone break monotonicity at infinitely many ties (§1). This is not a counterexample to enlargement. The suggested alternative $M_n=L_n h(t_n)$ with increasing unbounded concave $h$, $h(0)=0$, is **untested**. Only if the cap proof breaks, consider a separate decision on piecewise-linear interpolation over increasingly separated thresholds carrying sufficient divergent mass. Shrinking a convergent scale by an unbounded factor is likewise untested and unnecessary.

**Next test.** D1: is the constrained enlargement, or the entire criterion, immediate from prior work? Then test robustness of the regularity conditions under priority 4, not another log variant.

Stress-test each proposed reduction on finite iterated-log products, slowly varying functions near the series boundary and long plateaus. For oscillatory, spiky or sparse scales outside the class, isolate whether the tail estimate, half-block comparison or shifted clock fails. Defer those extensions rather than asserting a theorem for arbitrary positive sequences.

**Reopen.** A violating scale, weaker sufficient hypothesis, sharp weighted inequality or aligned upper/lower theorem changes the boundary. Restrict the class explicitly rather than discarding irregular counterexamples.

## D4 Matching upper bound

**Status / significance.** [2026-12-26 trial](experiments/dyadic-noiseless-shadow-transfer.md) passed, written level 2. For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero and $\sum_n1/(nL_n)<\infty$, fix $a_k=1/(kB_k)$ for $B_k=(L_k/k)^{1/4}$ before the instance. On every baseline instance separately, $\Delta_n/B_n\to0$ almost surely. D2 excludes even big-O at log power $1/4$; D4 achieves little-o at every strictly larger power, with a schedule per target. The infimum is not attained. [Manuscript](paper/last-iterate-sgd/upper-bound.md).

**Evidence.** [Proof §§3–5, 7](proofs/dyadic-shadow.md) and [sources](experiments/dyadic-noiseless-shadow-transfer-sources.json). Stop squared separation from a noiseless comparison restarted at each dyadic $m$. The normalized cost sums with overlap two. Weighted suffix regret against its first point leaves a negligible harmonic term, adapting Shamir and Zhang, Theorem 2 (5)–(6), PDF pp. 4–5. Transfer covers every $2m\le n<4m$, giving multiplier $6\sqrt2$ after a finite random burn-in. The vanishing tail of the actual step-weighted gaps improves this to little-o. A second derivation (§6) uses only projected distance and a stopped fixed-smoothing envelope. Same integrator, not a referee.

**Failures / obstacle.** [Proof §2](proofs/dyadic-shadow.md#2-where-the-earlier-log-enters): Ou et al. v1, Theorem 4.2 p. 10, (4.1)–(4.4) pp. 11–12 and (B.19)–(B.22) p. 22 incur two normalized majorants of order $1/[t(\log t)^{2p}]$. Substitution at $p\le1/2$ fails for that argument only. Equations (4.3), (B.8) and (B.10) pp. 11–12, 19–20 suffice **with block localization**. A different presentation is not evidence for originality. No formal or external proof audit yet.

**Attribution update.** [D1 §§3–5](proofs/upper-attribution.md) isolates the relaxation that produces those costs. With $\lambda_k=dB_k$, variation divided by twice the step is at most $dB_k^2/8$ eventually. Descent absorbs it, leaving summable normalized noise. Fixed $d$ does not by itself eliminate bias; use $d=1/q$ on the same path. The two block arguments remain alternatives. D3 now supplies the big-O converse. No higher proof maturity. Audit the combined implication, then request an independent check of the common distance bound and the two smoothing indices before promotion.

**Reopen.** A failed predictability, stopping, suffix or coverage step, a conflicting admissible example or an earlier implication. Reconsider other schedules or maximal estimates only for a specific defect or changed hypothesis.

## D5 Stronger logarithmic lower bounds toward 1/2

**Status / significance.** Ruled out in the baseline model by the [D4 written upper bound](proofs/dyadic-shadow.md#7-adversarial-checks-and-scope), level 2, not a separate trial. An all-schedule positive-limsup lower bound at any log power strictly above $1/4$ contradicts an explicit schedule with limit zero for every instance at that power.

**Evidence.** [Energy split](paper/last-iterate-sgd/lower-bound.md#proof), [weight comparison](proofs/CriticalMovement/README.md#5-attribution-and-limit-of-the-result) and [variance inversion](proofs/ProjectedShock/README.md#1-independent-checks) describe this strategy only.

**Failures / obstacle.** For $B_n=n^{-1/4}\ell_n^p$, $1/4<p\le1/2$, the mass converges. The D3 steps above defeat universal low movement on **all** large indices and the specified shocks do not recur. That method barrier alone would not exclude other hard instances. D4 does so for this schedule at this scale, including correlated responses satisfying the conditional assumptions.

**Next test.** For any proposed multiscale or correlated witness, identify exactly which D4 inequality it violates for the indicated schedule, and check the conditional moments, objective and information pattern first. Do not search for such a witness absent a conflict.

**Reopen.** A concrete gap in both upper routes or a genuinely different, explicitly justified model. Different geometry within the same class is not sufficient.

## D6 Adaptive and randomized learning rates

**Status / significance.** Queued, conjecture (0). Recover policy scope without sacrificing the scale by silently changing the game.

**Evidence.** [Conditional recurrence comparison](proofs/ProjectedShock/README.md#2-comparison-with-the-primary-proof) and [schedule-dependent selection](proofs/StaircaseBarrier/README.md#2-joint-selection-before-constructing-the-function). Neither proves an adaptive result.

**Failures / obstacle.** Choosing the branch, staircase or test times from realized random steps is inadmissible. Independent innovations do not make events with random thresholds independent. No general extension recorded.

**Next test.** Start with randomized choices at time zero, then predictable history-dependent steps. Specify the filtration, learner coins, allowed policy inputs, visible step and order of policy, instance and draws. Can an instance fixed from the policy law alone handle both finite and infinite random energy events, including when both have positive probability? Test conditional Borel–Cantelli on the divergent event without conditioning on future information; separately seek nonretrospective finite-energy barriers. State the exact subclass and whether the conclusion is almost sure or only positive probability.

**First distinction.** Even for a random choice between two deterministic schedules, two different hard instances need not give one instance hard almost surely over the choice. Test a common instance on both branches before claiming this subclass. Separate learner randomness from oracle randomness, and distinguish an almost-sure obstruction from failure with positive probability.

**Reopen.** A precommitted barrier or mixture with a proof of the required probability, a conditional recurrence lemma, or a separating admissible policy. Never select the hard instance after seeing a trajectory.

## D7 Universal hard instance

**Status / significance.** Queued, conjecture (0). Decide whether schedule dependence is essential, separately from allowing random policies.

**Evidence.** [Quantifier comparison](proofs/StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply); compare Ou et al. Theorem 4.1, §3.1 and Appendix E at their exact normalization before upgrading it.

**Failures / obstacle.** Reversing $\forall a\,\exists I$ is not licensed. Predetermined sparse times need not coincide with the movement witnesses. A common instance is not automatically a common probability-one event.

**Next test.** Fix one objective, initial state and oracle protocol before **all deterministic schedules**, then consider predictable policies. Can one geometry handle all finite-energy schedules while the same protocol handles the divergent case? Try schedules designed against that geometry. Distinguish $\exists I\,\forall\pi:\Pr_I(E_\pi)=1$ from $\exists I:\Pr_I(\forall\pi\ E_\pi)=1$; the latter needs a common coupling and measurable statement, not an uncountable intersection argument. A policy defeating a proposed instance refutes that witness only.

**Comparison to record.** Place the candidate beside [D1's comparison](proofs/fixed-instance-audit.md#target-and-controls): hold the rate fixed when testing a quantifier change. Record whether the common protocol reads time, current step or history. Solving D6 separately for each policy law does not put the instance before all policies.

**Reopen.** A uniform selection argument, a valid simultaneous-event construction or a theorem giving an escaping policy for every proposed instance.

## D8 Fixed IID sample-loss oracle

**Status / significance.** Queued, conjecture (0). Identify which oracle freedoms create the obstruction and whether it applies to conventional stochastic optimization.

**Evidence.** [Sample-loss representation](paper/last-iterate-sgd/lower-bound.md#infinite-energy-a-single-adverse-response-suffices) and [fixed deterministic branch](proofs/StaircaseBarrier/README.md#3-a-fixed-objective-and-admissible-oracle). The latter permits a degenerate distribution; the former changes its law with time and step.

**Failures / obstacle.** Fresh IID uniforms used to implement a changing law are not IID sample losses. Uniform second moments do not supply bounded gradients or sub-Gaussian tails. No stationary replacement recorded.

**Next test.** For a given deterministic schedule can one choose a **single** distribution of convex losses and one fixed subgradient rule depending only on query and fresh IID sample, with the required population objective and conditional moments? Audit tail mass across scales, integrability, measurability and recurrence without hidden time or step access. Separately vary stationarity, step visibility, almost-sure bounded gradients and conditional sub-Gaussian noise, specifying constants and whether the assumption is on raw gradients or centered errors. Seek a contrary upper guarantee in each stronger model.

**First distinction.** Separate a fixed loss distribution from a fixed additive noise distribution. A fixed sample rule may depend on the query, so its conditional response law can vary along the trajectory. A negative result for additive noise alone would not eliminate this possibility. Test the infinite-energy case first; the deterministic finite-energy branch is not the missing IID step.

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

**Next test.** Audit every input and output against the written quantifiers. Unless a higher-risk gap appears, prioritize the following obligations, one stable statement at a time:

1. Prove the D3 forward implication for the general scale, then derive the joint late witnesses and step cap required by `StaircaseBarrier`. Verify the scalar-to-box lift. Track the converse schedule separately: the SGD lower bound does not require it.
2. Realize `ProjectedShock` on one probability space. Derive the event and filtration assumptions above and the **conditional** raw moments, not just the two-atom arithmetic. Prove the path identification and the post-update gap.
3. Formalize the [enlargement lemma](proofs/tail-capped-enlargement.md) including the tail seam, divergent enlarged mass and whole-tail separation. Combine the energy cases on this scale with the instance chosen before draws, and transfer the resulting event to infinite limsup at the original scale. Recover D2 as a check, not a substitute.
4. D4 has no Lean coverage. For the [shorter route](proofs/upper-attribution.md#4-short-deduction-from-the-intermediate-estimates), freeze the schedule before the instance. Connect conditional distance to the finite expected series, measurable envelope, common proximal norm, normalized almost-supermartingale convergence and countable bias intersection. Predictable stopping and bounded overlap are needed only for the [block alternative](proofs/dyadic-shadow.md#6-independent-implication-check-using-the-earlier-envelope). Verify the two directions use identical oracle and gap definitions.

Follow the [freeze and replay rules](proofs/README.md); record exact imported types, open dependencies, axioms and manuscript correspondence. Do not report full verification until the composed implication replays and its meaning has been checked.

**Reopen.** A type mismatch, changed scale, failed replay, uncovered assumption or a stable new bridge. Use new names and receipts for changed targets.

## Cycle log

Append one dated row per new graded study using the [closeout format](agent-lab.md#icml-backlog-at-closeout). Preserve failures and evidence links. On other tracks record deferral, not progress. The row and the affected direction together are the record; retain older results in the trials and grades.

Baseline · 2026-12-25: [combined proof](experiments/recurrent-projected-shock-certificate.md) written; previous [COLT decision](experiments/colt-equal-delay-graph-implication.md) did not change it. Agenda setup only. No new trial, grade or independent audit.

- [colt-arrival-only-adaptation-audit](experiments/colt-arrival-only-adaptation-audit.md) — deferred: 2026-12-26 · Frozen COLT-only comparison ruled out direct transfers of the tested bounds, not the existence of an arrival-only learner. ICML evidence unchanged: combined deterministic proof at level 2, originality unresolved. D1 next for Dec 28: does the fixed staircase follow from prior work plus discrete Hardy? Reconstruct before comparing; Dec 31 closest-proof and human checks remain due.
- [deterministic-staircase-implication-audit](experiments/deterministic-staircase-implication-audit.md) — D1: 2026-12-26 · [Second proof](proofs/fixed-instance-audit.md), level 2: one fixed instance per deterministic schedule, limsup of last gap / b_n at least 1/2 almost surely. Prescribed times can fail; elementary height selection lets Hardy and prior methods suffice. Priority unresolved; retain as baseline. Can D2 rule out big-O on one instance?
- [iterated-log-staircase-transfer](experiments/iterated-log-staircase-transfer.md) — D2: 2026-12-26 · [Written proof](proofs/iterated-log-transfer.md), level 2: constant 4 in the tail test, gap at least B_n/2 infinitely often almost surely on one instance per deterministic schedule. Infinite single-log limsup excludes endpoint big-O. Priority and larger powers unresolved. D3: is the divergent mass criterion exact for the movement step?
- [weighted-movement-threshold](experiments/weighted-movement-threshold.md) — D3: 2026-12-26 · [Written proof](proofs/weighted-movement.md), level 2: for positive nondecreasing L, divergent mass iff every finite-energy schedule has zero movement liminf. With eventual weak decrease of B to zero, divergence gives gap at least B_n/2 infinitely often almost surely on one instance per deterministic schedule. Convergence defeats the movement step, not all SGD lower bounds. D4: is a matching upper guarantee attainable?
- [dyadic-noiseless-shadow-transfer](experiments/dyadic-noiseless-shadow-transfer.md) — D4: 2026-12-26 · [Written proof](proofs/dyadic-shadow.md), level 2: finite mass in the stated class gives almost-sure little-o for every instance with steps 1/(k B_k). D3 gives necessity, D2 excludes the log-power infimum 1/4. General big-O converse and priority open. D1: does earlier work already give the localized upper result?
- [finite-mass-upper-attribution](experiments/finite-mass-upper-attribution.md) — D1: 2026-12-26 · [Written audit](proofs/upper-attribution.md), level 2: exact-step coarse cost test needs finite sum 1/(k sqrt(L_k)); retaining descent from OPW p. 20 gives D4 for all finite mass with no blocks. Credit narrowed, priority open. D3: can enlargement on the entire tail exclude divergent-mass big-O?
- [tail-capped-mass-enlargement](experiments/tail-capped-mass-enlargement.md) — D3: 2026-12-27 · [Written proof](proofs/tail-capped-enlargement.md), level 2: capped enlargement preserves both monotonicities, divergence and whole-tail separation. Partial sums alone fail at ties. One fixed instance per deterministic schedule forces infinite normalized limsup almost surely. [Theorem 1](paper/last-iterate-sgd/README.md) now characterizes both guarantees. Priority and independent audit open; D1: is the synthesis already implied?
