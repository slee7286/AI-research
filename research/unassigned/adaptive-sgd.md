# Does feedback improve the almost-sure last iterate of SGD?

**Project:** `adaptive-sgd` · **Venue:** Unassigned · **Allocation:** 12 dedicated SGD cycles, AS01–AS12. This is a research agenda, not twelve registrations or results.

## The mathematical question

A step sequence sampled before optimization begins cannot respond to a surprising gradient. Can a policy that observes the history spend steps aggressively when progress is possible, then back off in time to prevent recurrent errors? Seek either a sharp impossibility theorem for the whole policy class or an explicit policy that improves the attainable rate. A comparison between two tuning heuristics is not the target.

Start with the [original square model](../paper/last-iterate-sgd/square-proof.md). Keep the unit square, start $(1,0)$, Euclidean projection, globally convex 1-Lipschitz objective and one response per update. The learner knows the target and may use past responses, iterates and independent private coins. It commits to a finite nonnegative $a_k$ **before** seeing $G_k$. The oracle sees $a_k$ and $x_k$, not hidden future coins. Given the pre-response history the mean is a subgradient and the raw second moment is at most two. No function values, known optimum, restarts from chosen points, gradient clipping or averaging. A rule that reads the current gradient before setting its step changes the experiment.

For positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero, put $B_n=(L_n/n)^{1/4}$. The [deterministic proof](../paper/last-iterate-sgd/square-proof.md) and [pre-play law argument](../proofs/randomized-schedules.md) are controls, not solutions for feedback. Focus on divergence of $\sum_n 1/(nL_n)$, starting with $L_n=\log(e+n)$.

- **Impossibility target:** for each fixed profile and then every horizon-free predictable policy, find one objective and one protocol fixed before draws with $\limsup_n (f(x_n)-\min_D f)/B_n=+\infty$ with positive probability. Distinguish the stronger probability-one statement.
- **Separation target:** for a divergent profile, exhibit one policy with almost-sure $O(B_n)$ on every admissible instance. Defeating one proposed hard family does not suffice. An example excluding little-o alone does not exclude big-O.

The hard dependency is circularity: the law of the steps may change with the very objective one wants to select from that law. The first proposed route couples histories under objectives agreeing outside a hidden interval. Fix each continuation from the policy and the distribution of **stopped** histories, never from the realized transcript. A policy able to enter or jump across that interval cheaply would put this route in doubt. For the energy tests below use $E=\sum_k(a_k/B_k)^2$, random under feedback. See the [D6 obstacle and prior negatives](../icml-backlog.md#d6-adaptive-and-randomized-learning-rates).

## Claim map and allocation log

- AS01 · 2026-12-31 · [square-iclr-direct-transfer-audit](../experiments/square-iclr-direct-transfer-audit.md#review-adaptive-sgd) · [Stopped coupling](../proofs/hidden-interval.md), written 2. Count once only with the verified archive for this key. Two fixed objectives with the same exterior responses have disjoint low-gap regions. Full crossings of a width d interval require steps at least d and both endpoint gaps at least d/3. The coupling stops before the first interior response. Reopen on a boundary tie, coin or projection defect. This does not force crossing, give recurrence or improve a rate. No result credited to core ICML. Reviews remain due after AS04, AS08 and AS12.
- AS02 · 2026-12-31 · [square-integrated-sufficiency-credit](../experiments/square-integrated-sufficiency-credit.md#review-adaptive-sgd) · [Four direct transfers fail](../proofs/predictable-transfer.md), written 2. Count once only with the verified archive for this key. Predictability transfers for Li–Orabona (2); the projected boundary and raw-tail witnesses break the estimates, a legal tuning misses the rate and a single pulse separates expectation from pathwise recurrence. Liu–Yuan (32), Ou–Wang Theorem 3.1 and OPW §4 do not settle this endpoint by substitution. Reopen with a matching source or a concrete defect. The endpoint remains open. No core credit. AS03 is recorded separately below.
- AS03 · 2026-12-31 · [colt-transcript-local-replay](../experiments/colt-transcript-local-replay.md#review-adaptive-sgd) · [Marked recurrence](../proofs/marked-recurrence.md), written 2. Count only with this verified archive. For every predictable policy, on divergence of normalized energy the single marked oracle forces unbounded normalized limsup almost surely. The next history reveals each useful hit. Stopping may prevent divergence. This adapts the earlier law and standard conditional recurrence, not an independent core result. Reopen on a clock or recurrence defect. AS04 remains proposed; reassess the entire direction after that decision.

## Reserved decisions

Each row is a distinct decision, not a predicted outcome. The order is provisional after the first test. Replace an invalidated dependency with the strongest remaining adaptive question before registration, not after scoring. Give both possible outcomes and an independent check in the actual brief.

| Slot | Question | What would settle or redirect it? |
|---|---|---|
| AS01 | Can two convex continuations hide different low-gap regions behind a common observed slope until the first entry, even with randomized steps? | Construct a stopped-transcript coupling and quantify the loss from a jump across the hidden region, or give a legal policy that exposes the construction. |
| AS02 | Does a prior predictable-policy theorem already settle the single-log endpoint with the required event? | Trace the primary proof at this normalization and quantifier order. Identify the first extra inference or retire the claimed contribution. |
| AS03 | Does divergent normalized energy force arbitrarily large normalized excursions under feedback? | Test conditional recurrence on the random divergence event for one marked protocol; challenge zero steps, clipping by projection and data-dependent stopping. Do not condition on the full step path. |
| AS04 | Can a fixed family of indistinguishable continuations force a tradeoff between progress and normalized step energy on one block? | Give a uniform conditional bound under all policies, or an explicit cheap crossing strategy. Compare with the deterministic movement bound. |
| AS05 | Can one choose infinitely many hard scales before sampling rather than inspecting realized steps? | Try to select nested extensions with summable changes to earlier transcript laws; reject a construction that changes past responses. |
| AS06 | Does a learner using zero-step probes and rare large steps defeat the proposed obstruction? | Bound the information gained from the probes or exhibit a legal policy exploiting them. Decide which lower-bound premise must change. |
| AS07 | Can a policy estimate a useful local scale from past stochastic subgradients alone? | Obtain a uniform, observable certificate sufficient to change step sizes or show that admissible indistinguishable histories preclude that certificate. |
| AS08 | Does an explicit predictable policy cross the deterministic endpoint on the entire class? | Control every late last iterate, including exits after first entry, or produce one fixed admissible counterinstance for that policy. |
| AS09 | Can one objective and protocol handle paths with both finite and infinite normalized energy? | Verify the same instance and conditional moments on both events, or exhibit a policy that moves between the candidate constructions' blind spots. |
| AS10 | Is any obstruction almost sure, or only of positive probability? | Test a restart or conditional amplification under one unchanged law against policies mixing qualitatively different behaviors with private coins. |
| AS11 | Does the conclusion extend from the log endpoint to an entire class of target profiles? | Prove a series criterion or isolate a profile separating proposed criteria; test long plateaus rather than just other log powers. |
| AS12 | Does the strongest surviving feedback claim stand independently of the original paper? | Reconstruct the proof against its strongest counterexample and closest primary theorem. Decide between an independent paper candidate, an extension note and a documented unresolved question. |

## Scheduling and credit

Reserve 12 eligible decisions under D6. In team mode, `adaptive-sgd` has its own worker when active. Keep `last-iterate-sgd` on distinct core work. Never register the same adaptive question twice. When a frozen core decision already uses an AS slot, omit the independent feedback arm before registration. In legacy mode D6 occupies the core slot. Neither route assigns a venue. Give this allocation precedence over discretionary extensions and repeated polish. Recovery, a frozen question, a material correctness issue, a binding submission gate or an unresolved deadlock take precedence. Record why a slot was deferred and when it becomes eligible again.

The original AS01 question was:

> D6: AS01 Can two convex continuations with the same outer slopes keep a randomized predictable SGD policy's observations identical until entry into a hidden interval while forcing a quantified cost for jumping across it?

Use the applicable slot token in the actual D6 question and the dossier log (the ICML cycle log only when the core worker owns the slot). Count **one** dedicated decision per distinct verified archived key with that registered objective, a substantive attempt and a terminal grade for the responsible arm. A checked negative counts. Do not count a mere suggestion, prior D6 work, a skipped test, setup, a worker report, a retry or another paper's grade. During recovery reuse the original key. Keep the existing progress and deadlock rules; do not manufacture work to exhaust slots.

Review the direction after AS04 and AS08. Keep the result inventory separate from the original manuscript. A separate paper needs a material feedback-specific theorem, separation or impossibility result, a distinct proof contribution, an attribution audit and an explicit comparison of overlap. Do not republish the deterministic criterion, change a locked abstract or pick a venue automatically.
