# Decision: Can sublevel distances replace the moving envelope?

Original key: stopped-sublevel-full-class:91dba223a2e6c58a25c1f5e5e3e28a9c203df55f9f0789a3a8cbafe62c2f43d8

## Before outcomes · 30 December 2026 UTC

**Derive and try to falsify · ICML D1.** Follow the [selected question](../icml-backlog.md) and [frozen decision](archive/square-criterion-primary-coverage/decision.json). At `72fc4c5efd145843b60fdeffab902449176d0408` the [square argument](../proofs/square-criterion-coverage.md#what-survives-before-taking-expectations) and [wider envelope](../proofs/diameter-free-envelope.md) are written level 2. The proposed substitution in [Theorem 1, proof §1](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass) is not yet established. Zero consecutive stagnant turns. Protect the current proof against a change that merely trades one subtle stopping step for another. A capped exit value is already [ruled out](diameter-free-envelope-transfer.md); test the real overshoot.

1. **Derive a stopped sublevel replacement** — Advance: Can a deterministic low sublevel on each enlarged dyadic block yield the full D1 sufficiency theorem without a diameter bound? Rank 1, 30 minutes. A standalone proof could eliminate the moving-envelope machinery while retaining the exact claim. The strongest contrary fact is that the existing proof already works and the proposed substitute has only been described on the square. Adoption requires a genuine reduction in review burden.

2. **Test a stopped exit boundary** — Challenge: Can an unbounded feasible set or an adapted rare shock invalidate the stopped distance estimate after first entry? Rank 2, 18 minutes. A legal counterexample would identify a precise obstruction and preserve the envelope. The strongest contrary fact is that projection onto a fixed closed convex sublevel may already control such excursions using only conditional second moments. This is narrower than checking the complete replacement.

3. **Review a sublevel proof dependency** — Unblock: Does the unscreened primary lead contain a stopped sublevel argument under the exact D1 oracle that changes proof attribution or dependency count? Rank 3, 15 minutes. Direct overlap would change credit and possibly the preferred exposition. The strongest contrary fact is that the lead is unverified and an aligned rate statement alone would not settle the proof choice. This is weaker than resolving the mathematical dependency directly.

**Scope correction.** The lead https://arxiv.org/html/2611.24151 is OPW, not an unscreened work. Only its relationship to this fixed-sublevel comparison is at issue. Use the local PDF pinned by the [last receipt](square-criterion-primary-coverage-sources.json), cross-check the edition hash, raw and layout extracts, and inspect relevant proof lines twice. Search the local index for `"sublevel" AND "last iterate"` (limit four). No citation expansion, fresh priority search, PPS rerun, blocked journal retry or lower-bound arm.

**Opportunity cost.** ICML has least slack before Jan 5 and the Dec 31 profile and contribution checks. COLT has a short synthesis but needs significance, isolation and portal review by Jan 12. ICALP A and UAI still need results beyond inherited baselines by Jan 21 and Feb 4. All four initial comparisons recorded. Choose one proof decision, not another manuscript.

### Control

The recorded moving-envelope sufficiency proof is the control, not a new rate claim. For every positive finite nondecreasing L_n with L_n divided by n eventually nonincreasing to zero and finite sum of 1 divided by n L_n, define B_n as the fourth root of L_n divided by n. Choose deterministic horizon-free a_n equal to 1 divided by n B_n after fixing the profile and before choosing the instance. For every finite-dimensional nonempty closed convex feasible set, fixed feasible start and globally convex Lipschitz objective attaining its constrained minimum, use projection of the raw stochastic subgradient step. Given the pre-response history, the response mean belongs to the global subdifferential at the current iterate and the conditional raw second moment admits a finite uniform bound. The target is last objective gap little-o of B_n almost surely on each instance, with no common probability-one event across instances, compactness, independence or bounded responses. Compare proof dependencies and credit under precisely this scope.

### Test and decision

Minutes 0 to 3: Pin the square argument and envelope dependency lists from available notes. Inspect the supplied primary lead locally if available for a directly matching proof dependency, without inferring novelty from absence.

Minutes 3 to 9: Fix an arbitrary admissible profile, then the prescribed schedule, then an arbitrary instance. Write F_n for pre-response history, x_n for the current iterate, g_n for the raw response, M for a uniform conditional raw second-moment bound and K for a positive Lipschitz bound. Check finite-time square integrability by projection against a fixed minimizer and conditional expansion. Derive almost-sure finiteness of the sum of a_n times the objective gap using the nonnegative almost-supermartingale argument, explicitly checking square summability.

Minutes 9 to 14: For each positive rational epsilon and sufficiently large dyadic N use the deterministic feasible sublevel C_N of gap at most epsilon B_N. Define first entry among indices from N through 2N minus one, with a separate no-entry convention. Seek a uniform positive lower bound proportional to epsilon on the weighted gap paid by a missed entry, using eventual monotonicity of B_n. Deduce eventual entry pathwise rather than assuming a summable entry probability.

Minutes 14 to 21: For each fixed block project x_n onto C_N and verify measurability, integrability and the conditional squared-distance drift outside C_N. Inside C_N use x_n itself as comparator. Start a stopped process at first entry with zero distance, activating payments only for pre-response measurable steps and stopping at the first distance at least epsilon B_N divided by K through index 4N. Derive the exit probability bound by summing conditional inequalities with entry and survival indicators, including the crossing update and any overshoot. Do not condition on a future entry event.

Minutes 21 to 25: Bound the sum over dyadic blocks of M K squared times the block sum of a_n squared divided by epsilon squared B_N squared by a constant multiple of the finite profile mass. Check bounded overlap and profile comparability on indices N through 4N without smooth variation. Apply first Borel-Cantelli and countably many rational epsilon values. Use Lipschitz continuity and explicit B_N to B_n comparison on the covered intervals from 2N through 4N to obtain every intermediate last iterate.

Minutes 25 to 30: Independently reconstruct the exit estimate using a distance process set to zero before entry and frozen after exit; check entry at the last eligible index, exit at the terminal index, zero Lipschitz objective, unbounded sublevels and discontinuous admissible profiles. Compare nonstandard lemmas, required assumptions and unresolved credit against the envelope. Record a proof-choice decision only. Use local CPU and at most 5 GB scratch. Preserve Jan 5 evidence freeze, Jan 10 dependency closure, Jan 12 anonymous draft and artifact preparation without consuming COLT draft time, Jan 14 23:59 AoE ICML title, abstract and authors lock with profile completeness check, Jan 17 proof audit, Jan 20 handoff and Jan 22 AoE paper deadline. No claim pivot after lock, submission or release.

- Pass: Recommend replacement only if the full quantified proof closes, both stopped-process derivations agree on the crossing payment, the dyadic charges are summable under exactly the stated profile condition, and every sufficiently late index is covered for each rational tolerance on a single per-instance probability-one event. Require a documented reduction in nonstandard dependencies or proof obligations without a new unresolved attribution dependency. Otherwise retain the envelope even if the alternative is mathematically sound. No rate, necessity or priority upgrade.
- Fail: A legal instance or explicit conditional calculation contradicting a required stopped-distance inequality, a valid profile defeating the asserted block comparison, or an uncovered infinite subsequence refutes the corresponding replacement step. Reject that version and retain the envelope. A counterexample to the actual full-scope conclusion would instead trigger an audit of the control before any abstract commitment. Failure to find a proof is not such a counterexample.
- Stop: Stop at 30 minutes or earlier if the substitute requires compactness, stronger noise, a random target, an instance-dependent schedule or an unverified indispensable lemma. Mark unresolved integrability, stopping, summability, coverage or comparative simplicity as inconclusive and preserve the control. An unavailable primary source leaves credit open, not disproved. Do not repeat a twice-blocked fact without a new source or instrument, reopen closed comparisons, or reset stagnation on advice. On DEADLOCK switch within the authorized four-paper portfolio at the next selection rather than rename this obstacle.

**Comparison rule.** Cancel the common projected square, integrability and weighted-gap costs. Compare the remaining proof-specific estimates, auxiliary optimization problems, measurability and probabilistic obligations side by side. Count new ones too. Require a net simplification in specialized dependencies, not fewer words or omission of credit. Preserve the checked square extract as a control. First attempt, 30 minutes total including failures, cumulative ceilings, CPU, 5 GB scratch, one integrator. Reserve one seeded blind review only at three stagnant turns on a live in-budget proof obstacle. No reroll; stop by six or deadlock. Record an informal proof and separate check in `research/proofs/stopped-sublevel.md`, at most level 2. No external submission.

## Inputs and first comparison

[Edition checks](stopped-sublevel-full-class-sources.json) · [dependency comparison](../proofs/stopped-sublevel.md#scope-and-controls). No local index match. OPW v1 is the supplied lead, verified against the earlier receipt. Raw and layout extractions agreed on the decisive steps; inspected the rendered (4.1)–(4.4) pages as well after the font warnings. These are transcription checks of one work. Retain (4.3), not the moving smoothing estimate, as a common input to reconstruct. No gap inferred. Compare against the shorter local envelope, not just the rate printed in OPW. Progress: pinned the common step and the point of departure. Stagnant turns: 0.

## Evidence · 30 December 2026 UTC

**Pass for proof choice only.** [Full proof §§1–4](../proofs/stopped-sublevel.md#proof-on-the-full-class) and [second derivation](../proofs/stopped-sublevel.md#second-derivation-and-boundary-tests). The substitution advances from proposal to written proof (2). The underlying rate stays at 2. No new Lean statement or machine check. One integrator; the separate finite-interval supermartingale check is not external review.

- The original minimizer bound controls integrability even for the nearest point in an unbounded sublevel. Every missed window would spend at least half the tolerance from a vanishing tail. No conditioning on eventual entry.
- The pre-response indicator charges the update **into** the crossing. The process frozen at its actual value spends exactly the same amount. Charge each update to at most two dyadic blocks; their output windows abut. Intersect countably many tolerances per instance. No new assumption or missing lemma identified.
- A legal rare response at the last update of an unbounded strip example disproves a pathwise cap: the exit square is 49 times the threshold square. The expected charge is 49/7200, below 2/49. The path enters at the last eligible index and exits at the terminal index. This is not a counterexample to the bound, schedule or criterion.
- [Dependency comparison](../proofs/stopped-sublevel.md#choice-of-proof): another projection and explicit window accounting replace a penalized minimization, parameter cancellation, normalized drift and small-mean subsequence. The envelope remains valid. The proof needs no new imported research lemma; priority of the argument itself is not resolved.

**Diagnostic log.** Local Python 3.14, standard library, no input data. Exact three-atom calculation in the boundary test; checked the stopping identity on 16,384 distance traces (not assumed to be legal SGD runs). One auxiliary profile check stopped on a mixed integer/float plateau: at $(N,i)=(32,49)$ it compared 1.5312500000000002 with $49/32$. Using a rational plateau gives equality there and passes all 6,152 pairs, including right endpoints. This fixes the diagnostic, not the theorem. Reproduction of the two finite loops with `python3`:

```python
from fractions import Fraction as F
from itertools import product
traces = 0
for row in product((0, F(1,64), F(1,16), F(49,16)), repeat=7):
    v = dict(enumerate(row, 2))  # indices 2 through 8; 9 = absent
    t = next((i for i in (2,3) if not v[i]), 9)
    s = next((i for i in range(t,9) if v[i] >= F(1,16)), 9)
    paid = sum(v[i+1]-v[i] for i in range(2,8) if t <= i < s)
    y = 0
    for i in range(2,8):
        if t <= i < s:
            y = v[i+1]
        assert y == (v[min(i+1,s)] if t <= i+1 else 0)
    assert paid == y and y >= F(1,16)*(s <= 8)
    traces += 1

def L(i):
    j = (i.bit_length()-1)//2
    return 2**j * min(F(i,4**j), F(2))

pairs = 0
for j in range(11):
    n = 2**j
    for i in range(n,4*n+1):
        assert 1 <= (L(n)/n)/(L(i)/i) <= F(i,n) <= 4
        pairs += 1
print(traces, pairs)
```

Last change: full-scope projection, stopped exit and dyadic coverage checked. Zero consecutive stagnant turns. Blind review not triggered. No separate run for the two lower-ranked options, citation expansion or submission.

**Manuscript decision.** Adopt the [fixed sublevel proof](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass), writing H and V for K and M. Change the method description in the working abstract and [credit matrix](../paper/last-iterate-sgd/attribution.md), not the model, contribution sentence, necessity or supporting results. Keep the earlier envelope sources and the [square extract](../paper/last-iterate-sgd/main-proof.md) as controls. This choice changes what a reader must verify, not what rate the paper claims.

## Handoff

1. **What is established?** For every finite-mass profile under the two monotonicities in the control, fix the stated steps before the instance. Each finite-dimensional closed convex problem with attainment, fixed feasible start, global convexity and Lipschitz continuity, conditional global subgradient mean and uniformly bounded conditional raw second moment has last gap little-o of the target almost surely. The argument covers unbounded domains and every late index. No common null set is asserted. The weighted sum, entry cost, stopped distance and overlap are proved in writing (2); monotone convergence and first Borel–Cantelli apply under the checked signs and summability.
2. **Originality?** None established. OPW v1 (4.1)–(4.3) and the standard projected square also found in PPS v2 (3.2) are inputs. The first change relative to the OPW proof is to use the square against the nearest point of a low sublevel instead of introducing a moving envelope. Position this as a short deduction. The paper still offers the two-sided synthesis, not a new upper mechanism or separate lower-bound credit.
3. **Strongest objection?** A standard stochastic set-distance argument might already supply the entire excursion step, reducing the significance of even this simplification. A matched primary line would change attribution. A legal failure of the conditional charge or all-index coverage would instead restore the envelope pending repair. A counterexample to the actual conclusion would require auditing both proofs. A large realized exit alone does neither.
4. **Most valuable next test?** A bounded D1 primary-proof comparison in the stochastic quasi-Fejér or sublevel literature. Check for the transition from a single fixed-set bound to an all-index normalized guarantee under exactly this oracle. A distinct proof could change a sentence in the abstract or §1 before freeze. Allow one cycle, not another OPW or PPS rerun, and stop short of priority clearance. No study started.
5. **Further research or consolidation?** This is attribution work within consolidation. Reading now beats tuning or another proof variant. The proof choice did not weaken the theorem. The strongest alternative is specialist falsification of the integrated draft; protect that independent review rather than counting this second derivation as a substitute. Feedback still changes the dependence of the steps on the hard instance; a fixed IID converse still needs a stationary witness for each arbitrary schedule. Neither has a new separation to justify displacing the audit.

**Calendar and risk.** Initial comparisons recorded for all four papers. ICML has least slack. Check profile activation and completeness (affiliation, publications) and human contributions by Dec 31. Protect Jan 5 evidence freeze, Jan 10 dependency closure, Jan 12 anonymous draft and artifact inventory, Jan 14 23:59 AoE title, abstract and authors lock with consent, Jan 17 independent audit, Jan 20 handoff and Jan 22 paper. No pivot after lock. COLT has a short synthesis; keep Jan 12 for significance, isolation and portal checks, Jan 19 draft, Jan 24 audit, Jan 27 handoff, Jan 29 paper. ICALP A and UAI still risk inherited baselines: check coverage beyond logarithmic delay by Jan 21 and joint width under equal information by Feb 4 respectively. Check UAI portal Jan 25. Their drafts are due internally Feb 1/15, audits Feb 5/20, handoffs Feb 8/24 and papers Feb 10/26. Later gates permit sequencing, not abandonment.

**AI use.** Hermes with gpt-6.3-astra traced the pinned comparison using Poppler text and page images, developed and checked the proof, tested the boundaries with Python fractions and drafted the revision. Corrected the auxiliary numeric type, not the inequalities. Citation checks verify the reference ledger, not the conclusions. No execution worker. Specialist, contribution, originality and anonymity checks remain human responsibilities. No submission or release.

**Execution cost.** Registration through verified evidence push including documentation: 12.26 min, local CPU, 664,018 scratch bytes at cutoff, no GPU or execution worker. Parent gpt-6.3-astra session deltas: 35 calls, 109,928 uncached input, 23,457 output including 7,383 reasoning, 4,902,255 cache read, 0 cache write. Dec 30 standard price scenarios USD 3.7786 short or 7.0881 long. Actual tier, billing and CPU seconds unknown. Excludes intake, grade, committee and final closeout. Price basis in the source receipt. Planning separate: [decision](archive/stopped-sublevel-full-class/decision.json) and the reservation journal keyed by plan digest.

[Final grade](stopped-sublevel-full-class-result.json) · [Frozen plan](archive/stopped-sublevel-full-class/next.md).
