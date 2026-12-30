# Next decision: Review published excursion argument

<!-- study: hudiani-published-excursion-credit -->

**Proposed, not run.** Leave this for the next cycle.

**Last result (pass):** COLT: One oblivious input law forces expected regret at least T^(3/4)/320 for every randomized loss-blind router with isolated copies at T=m², integer m ≥ 16, despite full graph UB ≤ 2√T on each table. Saving experienced copies and opening fresh ones cannot avoid at least T/5 short prediction histories in expectation. A per-decision hidden-sign test suffices even though a cap on every history fails. Advance this lower bound to proof and credit audit, not to a claim about pooled learners or optimal rates.

**Papers:** last-iterate-sgd

- last-iterate-sgd: D1: Does the published Hudiani chapter (10.1007/978-3-032-24804-6_13) supply a different excursion estimate that survives the never-hit control and implies our all-index sufficiency, or does the v4 transfer objection remain?

## One bounded goal

**Control:** Compare authenticated Hudiani chapter DOI 10.1007/978-3-032-24804-6_13, pages 220–247, by proof content with arXiv:2507.07281v4 Theorem 2.7, Corollary 3.4 and equations (3.1)–(3.2), including lines before stopping at zero. Pin Euclidean projection onto the unit square from (1,0), globally convex 1-Lipschitz loss, conditional mean a global subgradient at the current iterate and conditional raw second moment at most two. No smoothness, IID noise or absorption. Use the supplied never-hit example with L_n equal to 16 times the square root of n as a diagnostic for raw-gap drift, not a counterexample to the rate.

**Test:** Minutes 0–5: Seek the publisher citation PDF with DOI verification or authenticated published pages from a distinct authorized source. Verify chapter identity, pagination and proof completeness. Stop immediately if unavailable; do not repeat the preprint study. Minutes 5–11: Map published theorem, hypotheses, stopping definitions and proof lines to the v4 control by content, recording exact page and equation references and any changes. Minutes 11–20: For every deterministic finite positive nondecreasing sequence L_n with L_n divided by n eventually nonincreasing to zero and the sum of 1 divided by n times L_n, with both factors in the denominator, finite, set B_n equal to the fourth root of L_n divided by n, with the ratio inside the root, and choose steps 1 divided by the product n B_n before choosing the instance. For every loss and adapted oracle in the control, trace whether the published estimates imply that the actual objective gap above the square minimum divided by B_n tends to zero almost surely along all indices. Require one probability-one event per instance controlling every sufficiently large index for each positive tolerance. Identify the decisive conditional inequality or excursion bound, its summability and its coverage of departures after zero. Minutes 20–26: Independently reconstruct the implication backward from the all-index conclusion, checking filtration, projection, moment normalization and the distinction between a stopped process and actual iterates. Compare any retained drift line against the documented even-update increases in the never-hit control without rerunning it. Minutes 26–30: Record a page-pinned credit decision, unresolved assumptions and anonymous proof-audit notes. Use local CPU only and at most 5 GB scratch. Preserve December 31 profile activation, completeness and contribution checks, January 5 evidence freeze, January 10 consolidation and anonymous artifact review, January 12 audited draft, January 14 23:59 AoE title, abstract and authors lock, and January 22 AoE manuscript deadline. Do not pivot claims after lock, submit or release.

**Budget:** 30 min total, local only, 5 GB scratch, CPU by default. Use the registered resource limits. Stop if any step requires more.

**Pass:** Authenticated published lines and an independent reconstruction establish a valid implication under every pinned assumption, including actual all-index coverage and survival of the never-hit diagnostic. Credit the sufficient direction to the chapter and narrow the proposed D1 contribution to independently supported remaining claims before abstract lock.

**Fail:** An authenticated published proof explicitly requires a conditional inequality contradicted by the documented legal never-hit control, or explicitly controls only a stopped process with a demonstrably invalid transfer to actual iterates, and no alternative published argument in the relevant proof supplies the missing implication. Record the exact defect and retain the transfer objection only against that argument. Do not infer that the rate is false or that priority is established.

**Stop:** Block as inconclusive immediately if authenticated chapter text or necessary proof pages cannot be obtained through the new source. Otherwise stop at 30 minutes if a changed estimate, quantifier, normalization or independent check remains unresolved. A failed derivation, missing citation or changed theorem wording is not a falsifier. After two access blocks require a genuinely new authenticated source or retrieval instrument; do not retry the preprint example or reset stagnation on advice.

## Why this task, not the alternatives?

1. **Review published excursion argument** — Unblock: Does the authenticated Hudiani chapter contain a proof of all-index sufficiency that avoids the disputed raw-gap drift? Rank first because direct prior implication would change ICML attribution before the evidence freeze. Cost 30 minutes including authentication and independent proof audit. The strongest contrary fact is that the published text was previously unavailable; the preprint objection alone cannot establish what the chapter proves.
1. **Benchmark projected last-iterate coverage** — Challenge: Does the separate last-iterate rate lead already imply the D1 sufficient direction for every admissible target schedule under the exact projected oracle? Rank second because a matching theorem could narrow the contribution independently of Hudiani. Cost 20 minutes if primary text is accessible. The reported exponent and moment assumption do not establish projection, schedule coverage or almost-sure little-o control, and this comparison cannot resolve the named chapter dependency.
1. **Derive an excursion transfer criterion** — Advance: What additional conditional excursion estimate would suffice to convert a stopped-gap argument into an actual all-index rate without absorption? Rank third because a precise bridge could distinguish a repair from an existing implication. Cost 25 minutes. The never-hit control defeats the natural raw-gap drift, and a newly supplied lemma would not establish published priority; defer unless the authenticated comparison exposes a specific missing estimate.

## Independent planning advice (not evidence)

- **Explorer:** Defer the logarithmic endpoint experiment. It changes the schedule and addresses necessity rather than published sufficiency; prior endpoint failures warn against inferring schedule separation from an unattainable target.

- **Creative:** Use the distinction between excursion peaks and squared-distance drift as a reading check only. A one-dimensional workload comparison does not justify a global objective-gap estimate on the square, and a new proof would not settle credit.

- **Adversary:** The inverse-square-root shock objection concerns a different schedule. It does not refute D1 sufficiency. The stronger relevant objection is the supplied legal never-hit control, which challenges a proof step without contradicting the target rate.

- **Literature:** Use the proposed assumption-by-assumption comparison, but prioritize the authenticated Hudiani chapter against v4. The supplied search lead is unverified and cannot substitute for the chapter. The outgoing COLT proof and credit audit remains separate; protect its January 12 evidence and portal review.

**Search lead, not verified evidence:** <https://arxiv.org/pdf/2611.24151> — Check whether this unverified secondary lead identifies the published Hudiani argument, a correction or an exact projected all-index implication. It is not an authenticated chapter source. Do not spend the chapter audit budget on an unrelated rate comparison or infer coverage from the reported exponent.

Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: save `research/experiments/hudiani-published-excursion-credit-result.json`, review `make plan`, then run `make finish`. History: `research/experiments/archive/README.md`.
