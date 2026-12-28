# Decision: Is Proposition 2 an attributed corollary?

Original key: `opw-escape-attribution-audit:caeec2cede1ceccbd308384bd001d39ea2f3b41ab66fe20af354de5fdb08eda6`

## Before looking at outcomes · 2026-12-28

[ICML D1](../icml-backlog.md#d1-independent-proof-and-novelty-audit), `last-iterate-sgd` only. [Proposition 2](../paper/last-iterate-sgd/README.md#proposition-2-why-the-fixed-example-cannot-just-be-reused) has a level 2 written proof ([earlier check §5](../proofs/criterion-implication.md)), no Lean claim. [Matrix](../paper/last-iterate-sgd/attribution.md) gives provisional separate credit. Test **attribution**, not whether the example can be escaped again. Last progress: [joint private-law proof](../proofs/fixed-law-frontier.md) removed a similar distinction. Zero carried stagnant turns. Neither the failed pointwise clock substitution nor their different stated rate settles credit.

1. **Unblock** (selected, 30 min): can one recover the escape directly or by short recombination? Yes removes separate credit; an actual obstruction isolates a missing bridge.
2. **Challenge** (25 min, unrun): try to separate single-offset feasibility from simultaneous clearance. A witness might obstruct one transfer but would not answer the priority question.
3. **Advance** (30 min, unrun): abstract a sufficient transfer lemma. A positive lemma might itself be routine; no new proof project before checking prior estimates.

**Control.** Read OPW v1 (2611.24151), pp. 21, 35–36, (B.14)–(B.15), (E.3)–(E.6) against the printed algorithm and Theorem 4.1, not just the lower-rate statement. Check the presumed Euclidean box, start (0,2), half-sum of absolute error and flat loss, minimizer, projection, predictable information, shock and multiplier joint sampling including boundary steps, profile regularity and constants. For the fixed example first, one deterministic admissible nonnegative sequence depending only on the profile and time, not a horizon or draws, must satisfy both finite sum of sqrt(k) times squared steps over k from 1 and almost-sure convergence of n^(1/4) times the last objective gap to zero. Keep the original step-aware rule, not a replacement oracle. No squared gap, average, gradient, expectation or big-O proxy.

**Test.** 0–5 min: pin sources and example. 5–12: extract exact schedule assumptions, inequalities and quantifiers from each primary proof (especially Siegel–Wojtowytsch 2310.17610, §2 and references). 12–21: mark the shortest individual and joint deductions, including any extra lemma. Try a profile with very long plateaus: clearance at one offset might buy only a constant factor, or require too much weighted energy at a later offset. Check the actual level costs and simultaneous tail bound, not a different sequence at each accuracy. 21–26: independent backward calculation from both normalized errors, testing the whole blocks, random last shock and countable intersection. 26–30: record audit, credit and limits. No simulation or proof automation.

**Gates.** Pass only for explicit coverage or a fully sourced short chain including the common schedule, weighted energy, unchanged noise and agreeing backward check. Fail this implication only for a concrete incompatible hypothesis or counterexample with no inspected repair. Neither failure nor a search miss grants novelty. Stop inconclusive for missing decisive text, unalignable comparison, unsupported step without demonstrated obstruction, or budget. Reserve one shared blind review at three stagnant turns (no reroll); at most one different route, no third block without a new source/instrument, switch at deadlock or six. One integrator, no extraction worker planned, 30 minutes including failures, CPU, 5 GB scratch; planning separate.

**Review boundary.** Local index `"gradient flow" AND convex` then up to six hits each below, up to two citation hops, at most six primary works within the same clock. Deduplicate editions by work, prefer aligned objective-level/integral estimates and the original stochastic rule. Check decisive pages twice; snippets, abstracts, inaccessible editions and nonmatching models are leads only.

- "2611.24151" last iterate SGD lower bound arbitrary schedules nearly optimal almost sure
- convex gradient flow convergence "arbitrarily slow" Siegel Wojtowytsch inverse levels integrable proof
- gradient descent hitting time convex objective inverse level sets integrability trajectory finite length slow decay
- 2026 almost sure last iterate stochastic subgradient hard instance stepsize lower bound convex nonsmooth Ou Paudice Wang
- convex gradient flow dissipation function value rate integrable inverse clock convergence time change gradient descent 2026

**Calendar.** ICML Dec 31 profile activation, completeness and contribution check; protect Jan 5 evidence freeze, Jan 10 proof, Jan 12 draft and inventory, Jan 14 title/abstract/authors, Jan 17 audit, Jan 20 handoff, Jan 22 paper AoE. COLT certificate comparison and portal check done for Dec 31, recheck instructions and learning relevance by Jan 12 (draft Jan 19); ICALP Jan 6 scope done, larger-delay question before Jan 21 freeze (draft Feb 1); UAI calibration comparison Jan 12, proof Feb 4. Each has more evidence slack. No submission.
