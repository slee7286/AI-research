# Next decision: Test a plateau obstruction

<!-- study: plateau-majorant-obstruction -->

**Proposed, not run.** Leave this for the next cycle.

**Last result (pass):** Pass D1 comparison only. JNN v2 contains genuine fixed-instance recurrence at a smaller scale; KS v3 uses terminal examples. On steps n^(-2/3) both families have gap little-o of n^(-1/4) almost surely. This rules out direct reuse for every schedule, not other transfers or priority. Keep the short synthesis. Test lower-side target regularity next, not the upper side.

**Papers:** last-iterate-sgd

- last-iterate-sgd: D3: For positive nonincreasing targets B tending to zero with divergent sum of 1/(n^2 B_n^4), can one remove monotonicity of n B_n^4 on the lower side by finding an admissible majorant with divergent mass, or does an irregular target defeat that reduction?

## One bounded goal

**Control:** ICML last-iterate-sgd D3, necessity only. Theorem 1 as supplied assumes a positive finite nonincreasing T tending to zero, n T_n^4 nondecreasing, and divergent sum over positive integers n of 1/(n^2 T_n^4). For every deterministic schedule of finite nonnegative steps there is one instance allowed to depend on T and the schedule, fixed before play, giving infinite limsup of the last objective gap divided by T_n almost surely. Preserve the theorem's projected update, starting point, oracle law and conditional moment assumptions verbatim; the packet does not reproduce the complete oracle specification. An eventual majorant T of B would transfer this conclusion by pointwise comparison without choosing a new instance at each time or multiplier. The old enlargement assumes the very regularity now in question.

**Test:** One sequential proof-only D3 audit, local CPU only, at most 5 GB scratch, no simulations. Minutes 0 to 4: formalize the universal assertion that for every positive finite nonincreasing B tending to zero with divergent sum of 1/(n^2 B_n^4), there exists a positive finite nonincreasing T tending to zero that eventually dominates B, has n T_n^4 nondecreasing and retains divergent mass. Target its negation with one B excluding every such T, allowing the domination cutoff to depend on T. Minutes 4 to 10: test the candidate integer endpoints N_k equal to 2 raised to k squared for positive integers k, with B_n^4 equal to 1/N_k from N_k through N_{k+1} minus one and a compatible finite prefix. Check positivity, monotonicity, decay and a uniform positive lower bound on each original block's mass using its first N_k indices. Minutes 10 to 19: for arbitrary eventual majorant T and each sufficiently late block, use domination at N_k minus one in the preceding plateau and monotonicity of n T_n^4 to propagate a lower bound throughout the current block. Derive an upper bound on its transformed mass by the preceding endpoint ratio times the current harmonic block sum. Check the exact endpoint correction and whether the resulting bounds form a convergent series. Minutes 19 to 24: independently regroup by dyadic intervals, counting the intervals in each plateau and bounding transformed mass per interval from the inherited record. Check arbitrary finite cutoffs and that no choice of a smoother, larger T evades the inequality. Minutes 24 to 27: audit quantifier negation and distinguish failure of the reduction from failure of SGD necessity. Minutes 27 to 30: record the proof or precise gap and its permissible claim wording. Preserve Dec 31 profile activation, completeness and contribution checks; freeze evidence Jan 5, complete proof Jan 10, prepare anonymous artifact and draft Jan 12, lock title, abstract and authors Jan 14 at 23:59 AoE, audit Jan 17 and hand off Jan 20 for Jan 22 AoE. Protect COLT and UAI Jan 12 and ICALP Jan 21 milestones. Do not submit or release.

**Budget:** 30 min total, local only, 5 GB scratch, CPU by default. Use the registered resource limits. Stop if any step requires more.

**Pass:** Accept an obstruction only if the same explicit B satisfies every original hypothesis, its block masses admit a uniform positive lower bound infinitely often, and every eventual majorant with nondecreasing n T_n^4 has finite transformed mass by a summable bound independently checked by dyadic regrouping. Record only that the proposed regular-majorant reduction cannot remove the assumption in general. Retain the regular necessity theorem and leave irregular-target SGD necessity open.

**Fail:** An explicit admissible divergent-mass T eventually dominating the proposed staircase falsifies this candidate obstruction. A verified general construction for every eligible B would instead settle the reduction positively and permit the necessity transfer after checking the unchanged theorem interface. A candidate-specific rescue alone does not establish the universal claim. Do not infer anything about sufficiency or attainability.

**Stop:** Stop at 30 minutes or earlier if an essential endpoint, summability or quantifier issue remains unresolved and cannot be independently checked within budget. Classify a failed derivation, finite numerical check or failure of a single smoothing formula as inconclusive. Keep the existing ICML claim unchanged and record the exact missing inequality; after two blocks on the same fact require a new source or instrument rather than another equivalent envelope attempt.

## Why this task, not the alternatives?

1. **Test a plateau obstruction** — Challenge: Can one explicit decreasing staircase have divergent original mass but finite mass for every admissible tail majorant? Rank first because a universal obstruction would settle the proposed D3 reduction and prevent an unsupported extension of the ICML claim. The strongest contrary fact is that a failed smoothing formula alone excludes no alternative majorant. A necessary pointwise bound applying to every majorant makes this a discriminating 30-minute proof audit.
1. **Derive a minimal envelope criterion** — Advance: Does the running maximum of n B_n^4 yield an exact necessary and sufficient series criterion for the existence of an admissible majorant? Rank second because a general characterization could delimit the reduction even without resolving whether original divergence suffices. The strongest contrary fact is that pointwise minimality does not itself transfer divergence. Cost 25 minutes; a characterization would sharpen the manuscript's scope but is less decisive than an explicit universal obstruction.
1. **Review the necessity interface** — Unblock: Does the existing necessity proof actually require global regularity of n T_n^4 rather than regularity only at its selected witnesses? Rank third because a genuinely weaker interface could bypass the reduction, but the previous proof audit supports only the stated regular control and the named backlog asks about majorants. Cost 30 minutes; a documented weaker dependency would motivate a separate subsequent decision, not establish this reduction.

## Independent planning advice (not evidence)

- **Explorer:** Defer. The proposed shock experiment addresses one schedule and one target, whereas D3 quantifies over arbitrary decreasing divergent-mass targets and asks about deterministic majorants. Increasing shock amplitudes does not resolve that dependency.

- **Creative:** Defer. Single-jump recurrence and accumulation concern a direct stochastic lower bound, not the existence of a regular majorant. The earlier strict-prefix witness issue also makes an isolated-shock argument an unsuitable substitute.

- **Adversary:** Retain the warning that bounded conditional second moments permit recurrent shocks, but reject it as a discriminator here. The strongest relevant objection is that failure of one envelope need not exclude another. Require a bound for every tail majorant, without changing the oracle or inferring attainability.

- **Literature:** Defer the broad rate comparison. The supplied lead is unverified, and the recent D1 comparison already distinguishes fixed-instance recurrence from terminal examples. The relevant control is the existing regular-target necessity theorem; only an explicit primary-text implication covering irregular targets would change the significance of this reduction.

**Search lead, not verified evidence:** <https://arxiv.org/pdf/2611.24151> — Unverified lead only. Before making any priority claim, check whether its primary theorem or proof treats arbitrary nonincreasing divergent-mass targets with one fixed projected instance per deterministic schedule and an almost-sure infinite normalized limsup. A matching implication would change the manuscript's positioning, not the deterministic majorant test. Do not reopen the prior D1 comparison during this cycle.

Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: save `research/experiments/plateau-majorant-obstruction-result.json`, review `make plan`, then run `make finish`. History: `research/experiments/archive/README.md`.
