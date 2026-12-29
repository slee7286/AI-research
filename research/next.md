# Next decision: Review the revised proof chain

<!-- study: revised-chain-referee-audit -->

**Proposed, not run.** Leave this for the next cycle.

**Last result (pass):** Pass D1 by short deduction. Abel uses preceding sums; Dini gives inclusive division. Multiplying L by inclusive mass P breaks ratio monotonicity at ties. Adding one to the product instead of the sum fixes every tie and keeps at least half the divided mass. Replace the recursive proof in Theorem 1, not its statement. No separate novelty. Audit the revised manuscript as one proof before freeze.

**Papers:** last-iterate-sgd

- last-iterate-sgd: D1: Can a referee derive Theorem 1 and Corollary 3 from the revised manuscript alone, including every use of enlargement versus the original scale, with no hidden assumption from earlier proofs?

## One bounded goal

**Control:** Pin the current revised ICML D1 manuscript, Theorem 1 and Corollary 3, including their printed definitions and dependencies. Project SGD onto the unit square from (1,0) for a globally convex 1-Lipschitz objective. The conditional mean must be a global subgradient and the conditional raw second moment at most two. Steps are finite, nonnegative and deterministic or drawn from a private law fixed before play independently of oracle innovations. For every fixed finite positive nondecreasing L with L_n divided by n eventually nonincreasing to zero, set B_n to the fourth root of L_n divided by n. The target is equivalence of convergence of the sum of 1 divided by n L_n, attainable almost-sure little-o of B_n and attainable almost-sure big-O of B_n. Check that the upper schedule precedes the admissible instance and that divergence requires for every schedule or law one instance chosen before draws with almost-sure infinite normalized limsup. Use the outgoing inclusive-mass deduction only as a comparison specification, never as an unprinted premise. Recover Corollary 3 exactly from the manuscript rather than guessing its statement.

**Test:** One sequential referee audit, local CPU only, at most 5 GB scratch, no runs or external searches. Minutes 0 to 4: identify the revised text by its inclusive enlargement and shortened envelope proof; transcribe both statements, filtration, update indices, quantifier order and every cited internal dependency. Minutes 4 to 11: trace the finite-mass construction from the printed schedule to the final iterate, checking conditional inequalities, shifted indices, strict prefixes, exceptional events and the conversion to little-o. Minutes 11 to 17: independently expand P_n as the inclusive sum through n of 1 divided by i L_i and M_n as one plus L_n P_n. Check positivity, finiteness, monotonicity, ratio decay and eventual ratio monotonicity including ties, whole-tail separation and divergent divided mass. Mark every downstream use of L, M and their fourth-root scales; reject any unproved monotonicity of M_n divided by L_n. Minutes 17 to 24: trace deterministic and private-law lower bounds through zero steps and mixed energies. Check that selection uses the original target where required, the instance is independent of private draws, the oracle satisfies both conditional requirements, and the probability argument yields the stated limsup on one path. Minutes 24 to 28: derive Corollary 3 from its printed premises and independently reverse-trace both conclusions to the exact cited equations, checking that no null set or schedule-dependent witness changes scope. Minutes 28 to 30: record the first unsupported inference in dependency order with location, required premise and consequence, or give a complete dependency ledger. Use the result for Dec 31 profile activation, completeness and contribution review and Jan 5 evidence freeze; reserve Jan 10 for the integrated chain, Jan 12 for the draft, Jan 14 23:59 AoE for title, abstract and authors, Jan 17 for proof audit, Jan 20 for anonymous artifact and manuscript handoff and Jan 22 AoE for the paper. Protect COLT and UAI Jan 12 and ICALP Jan 21. No submission, release or post-lock claim pivot.

**Budget:** 30 min total, local only, 5 GB scratch, CPU by default. Use the registered resource limits. Stop if any step requires more.

**Pass:** Every inference needed for both printed conclusions has a manuscript location and a valid derivation under the stated assumptions, with the reverse trace independently confirming scale transfers, conditioning and quantifier order. Record a manuscript-only proof-audit pass for the unchanged D1 claim and retain it for evidence freeze, without inferring novelty, formal verification or external approval.

**Fail:** A concrete admissible boundary case contradicting a required implication, or a located inference that needs an unavailable premise such as increasing M_n divided by L_n or a witness chosen after private draws, fails the printed-chain audit. Record the earliest defect and affected conclusions, withhold their freeze and require a targeted repair before abstract lock. Only a counterexample to the quantified statement itself refutes that statement.

**Stop:** Block as inconclusive if the exact revision or a necessary printed dependency is missing, the statement cannot be pinned, or 30 minutes expire before both traces close. Report the first unresolved location and what evidence is missing. Do not reconstruct from older notes, reopen settled attribution or staircase questions, or treat inability to finish a proof as disproof.

## Why this task, not the alternatives?

1. **Review the revised proof chain** — Unblock: Can a referee derive Theorem 1 and Corollary 3 from the revised manuscript alone without importing an obsolete multiplier property or changing the oracle quantifiers? Rank 1, 30 minutes. This directly determines whether the central equivalence is ready for evidence freeze. The strongest contrary fact is that the separate deductions already have short proofs, but those checks predate the combined text and cannot certify their interfaces.
1. **Test the mixed-energy witness** — Challenge: Can a private schedule law mixing zero steps and different energy regimes defeat selection of one fixed adverse instance before the schedule is drawn? Rank 2, 20 minutes. A valid counterexample would narrow the lower bound substantially. The strongest contrary fact is that the revised selection reportedly uses the original target rather than the enlarged multiplier. This narrower attack cannot clear the upper bound or corollary.
1. **Derive a stopped excursion estimate** — Advance: Does stopped squared-distance drift control peak objective gaps uniformly over the moving sublevel sets used in D1? Rank 3, 25 minutes. A sufficient estimate could repair a missing upper-bound inference. The strongest contrary fact is that duration control need not imply height control for flat objectives, and no such defect has yet been identified in the shortened proof. A replacement argument is premature.

## Independent planning advice (not evidence)

- **Explorer:** Defer the separate spike construction. The proposed power schedule at the bare fourth-root scale concerns a divergent target and cannot by itself refute attainability for convergent mass. Retain the sign-cancellation and projection objections as checks on the printed lower bound.

- **Creative:** Defer the excursion replacement. Its unresolved conversion from duration to peak height makes it weaker than checking the actual moving-envelope argument before freeze.

- **Adversary:** Use the rare-shock objection to inspect conditional moments, predictable events, projection and recurrence in the manuscript. Infinitely many innovations alone do not imply infinitely many normalized objective excursions, and one schedule cannot settle the universal lower bound.

- **Literature:** The relevant comparison is an almost-sure last-iterate theorem with aligned projection, conditional raw second moments, target class and fixed-instance quantifiers. The supplied hit is unverified. Prior comparison checks do not certify the revised proof, and another source search would not resolve the named dependency.

**Search lead, not verified evidence:** <https://arxiv.org/html/2611.24151v1> — Retain only as an unverified comparison lead for a later novelty review. Check whether its actual theorem covers the same oracle, target criterion and private-law quantifier order before attributing overlap. Do not consult it to fill a gap in this manuscript-only audit.

Freeze this plan's digest before measuring. Follow `research/agent-lab.md`: save `research/experiments/revised-chain-referee-audit-result.json`, review `make plan`, then run `make finish`. History: `research/experiments/archive/README.md`.
