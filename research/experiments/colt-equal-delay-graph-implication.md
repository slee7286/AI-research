# Does the temporal graph literature already separate equal-delay schedules?

Original key: colt-equal-delay-graph-implication:ed262e7a082e3188bd1668b6f0f5f9af925db311b2ca1cd1ed96c3c9b955ea00

## Before looking at outcomes · 25 December 2026

Routing pilot 4, **Review**, `colt` alone. First COLT comparison; no prior grade, blocker or carried stagnant turns. The [previous handoff](archive/recurrent-projected-shock-certificate/decision.json) supplies leads, not theorem evidence. Decide by Dec 31 whether “equal total delay can hide different minimax rates” can be a standalone contribution. COLT needs a proof or sharp negative by Jan 12, draft Jan 19, audit Jan 24, anonymous handoff Jan 27 and paper Jan 29 AoE. Check the call for an earlier abstract lock. ICML has a written core but needs human profile, contribution and reviewer checks Dec 31, a priority audit before the Jan 14 title/abstract/author lock and paper Jan 22. ICALP and UAI have later initial comparisons (Jan 6 and Jan 12). None is a second arm.

1. **Unblock (30 min, selected).** Do both directions follow from prior results on prescribed graphs? If so, retire the novelty claim; otherwise identify the precise missing implication. Read arXiv:2407.00571 first, before deriving anything. Version, proofs and theorem scope not yet checked.
2. **Challenge (20 min alone).** Does a matching total-delay lower bound hold on every fixed schedule? That could preclude divergence; a supremum over schedules would not. The graph audit can expose this distinction directly.
3. **Advance (25 min alone).** Would ignoring a short prefix and hiding one sign per block suffice? Such a proof would not settle attribution. Use only as an independent direction check, not a replacement study.

**Frozen comparison (conjecture, level 0 at entry).** For all sufficiently large even m, T=m² and two experts, take the infimum over randomized learners told the full schedule before round one, then supremum over oblivious sequences in [0,1]² of expected cumulative loss minus best fixed cumulative loss. Vector s is revealed at the end of s+d_s along with all simultaneous arrivals; count s<t with s+d_s ≥ t as pending. A delays just rounds 1 through m/2 by m(m−1); B reveals each consecutive block of length m at its end. Check arrivals by T, D=m²(m−1)/2, peaks m/2 and m−1. Seek a published upper on A and lower on B with diverging ratio, targeting O(m) and Ω(m^(3/2)). Verify graph orientation, side information, adversary order, constants, logs and any dimension restriction. A lower bound requiring many experts or a different graph would break that implication, not refute separation.

**Decision rule.** Pass only on a verified prior implication for this or another aligned equal-budget pair, with two checks (including a separate missing-pairs count). Fail only on a verified uniform matching theorem excluding divergence. Neither two upper bounds nor a mismatch decides the claim. Stop inconclusive at an inaccessible primary or decisive model gap. Record imported dependencies, exact unsupported step if any and a separate novelty decision. No simulation, formalization, implementation or new research arm; record a written specialization separately from any open question.

**Bounds.** From registration, at most 30 min local CPU, 5 GB additional scratch, no external contact or submission. Allocate up to 9/5/8/5/3 minutes to sources, schedules, specialization, independent checks and record, stopping early when decided. Two local PMLR queries (`"temporal feedback"`, `"delayed feedback" AND regret`, limit 10 each), then two public queries (`Adversarial Online Learning with Temporal Feedback Graphs 2407.00571 versions proceedings`, `full information delayed feedback experts regret fixed delay sequence lower bounds 2026`, limit 6 each). One primary control and at most two aligned sources for clarification or stronger results, at most one citation hop; deduplicate versions and proceedings. Verify decisive passages twice; log dates, locators and exclusions. No new worker unless three stagnant turns leave an in-scope mathematical obstacle and enough time to verify one blind review. No reroll; stop at practical deadlock or by six. No repeated block without new evidence. Grading and the single planner handoff are separate; do not start the successor.

## Primary-source check · 25 December 2026

[Queries, editions, PDF digests, pages and exclusions](colt-equal-delay-graph-implication-sources.json). Started from the verified registration on main. Both `python3 -m research.tools.literature search QUERY --limit 10` calls and both web searches succeeded. Retrieved the original PDFs via `curl -fsSL`, checked `pdfinfo` and `sha256sum`, read `pdftotext -layout` and repeated the decisive checks against `-raw` or the other edition. Inspected v1 pp. 6, 13 and 15 with `pdftoppm` to resolve symbols. No citation hops or code from a source.

Gatmiry and Schneider use an a priori graph, simplex actions, fixed-vector sequences, linear loss and a single hindsight comparator (v1 pp. 1, 4; proceedings pp. 1, 4–5).[1][2]
Their Corollary 1 (p. 8; proceedings Corollary 8, p. 10) is an existence upper bound; Theorem 7 (pp. 12–13; proceedings Theorem 15, pp. 17–18) lower-bounds every learner on each transitive graph, with a two-action loss construction.[1][2]
Check the rate in Lemma 1 rather than copying Algorithm 1 line 2, and verify the conditional bias estimate directly. Theorem 8's example concerns two programs on **one** graph, not regret on two schedules.[1]

The strongest apparent contrary lead was Table 2 of Ryabchenko, Attias and Roy (PDF p. 5). Its full-information lower row cites Theorem 3 (p. 9); §D.1 and Theorem 28 (p. 32) use a common lag on every round. Figure 1 (p. 3) also has a tracking constraint and at most current-round advance notice of the delay.[22]
That argument does not assert the same lower rate on every prescribed vector of delays.

The COLT call and important dates list Jan 29 AoE and no separate abstract gate; submission instructions are still pending. Recheck the portal before any claim lock. Substantial human guidance, redaction and disclosure remain required.[3][23]

## After evidence · 25 December 2026

**Pass for prior implication; reject standalone novelty.** [Derivation and independent checks](../proofs/equal-delay.md) · [COLT related-work example](../paper/colt/equal-delay.md). For every even $m\ge2$, all reports arrive by $T=m^2$ and the two totals agree. On A use the immediate suffix and singleton prefix orders. On B an order sees at most one node per block, so uniform dual weight $1/\sqrt m$ works; taking chains by within-block position is tight. The upper bound on A and lower bound on B alone force a ratio at least $\sqrt m/(150\sqrt{\log 2})$. Matching directions give orders $m$ and $m^{3/2}$. These are applications of the same work, not two independent literature confirmations.[1][2]

I checked the correspondence of mixed actions to sampling, rederived the weighted upper bound with the inverse learning-rate scaling required by the proof, and checked the conditional Gaussian test on B (§§1–4). This does not validate the literal Algorithm 1 line 2. As a separate check I counted invisible pairs by prediction, bounded A by ignoring the prefix and projecting on the suffix, and used a fair sign hidden throughout each block for B (§5). No extra learning theorem needed. At $m=2$ the peaks agree. The histogram and maximum lag differ in general: the comparison does not identify peak overlap as the cause. A common-lag lower bound is not uniform in the schedule.

Reopen attribution only for a specific failure of the model translation or bound, not because the source omits the pair. A failure of that citation would not on its own disprove the independent argument. No inference here about a learner ignorant of the schedule. Maturity 2 for the written specialization only; no human review, Lean claim or novelty clearance.

**Execution.** The AI integrator read and compared the primary proofs, derived the checks and drafted the text. `uv run --no-project --offline --with sympy python` (SymPy 1.14.0) checked algebra for the two delay sums and missing-pair counts, peak difference, smallest case, primal/dual scales, likelihood ratio, Gaussian bias constant, fourth moment and rate ratio. No empirical run. The local proof index rejected a Markdown-only module directory; moving the note to a flat `.md` restored `make check` without changing the gate. Usage in the [grade](colt-equal-delay-graph-implication-result.json) at close. Routing pilot 4 resolved, no repeated blocker. Last advance: the independent bounds verify the two directions. `colt`: 0 stagnant turns. Blind review skipped because no stall threshold was reached; no lens drawn, worker attempts or worker cost.

**One next focus, not started.** Keep `colt` for a bounded prior-work check on a single learner that sees arrivals but not the future schedule. The initial comparison is complete but removed the entire candidate contribution. Establish whether a viable distinction remains by Dec 31 to protect Jan 12. This is a change of information model, not a deadlock or a claim that the question is open. ICML has a written core and nearest-proof comparison; protect its priority check before Jan 5, Dec 31 human checks and Jan 14 lock. Defer initial ICALP and UAI comparisons only to their Jan 6 and Jan 12 gates, respectively. No fifth paper or parallel arm.

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[3] https://learningtheory.org/colt2027/cfp.html
[22] https://raw.githubusercontent.com/mlresearch/v291/main/assets/ryabchenko25a/ryabchenko25a.pdf
[23] https://learningtheory.org/colt2027/index.html
