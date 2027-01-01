# SGD programme

How fast can the actual last iterate converge almost surely? What changes when the learner can price the next step using past replies? Which obstructions survive fixed sample losses, weaker oracles, different dimensions and different minimizer geometry?

## Operating rule

One continuous investigation. `adaptive-sgd` (ICML 2027) and `last-iterate-sgd` (active, no venue) are complementary directions, **not** evidence boundaries. Before freezing a plan, read this map and your own [working manuscript](../paper/adaptive-sgd/README.md) or [current dossier](../unassigned/last-iterate-sgd.md). Frozen protocols, exclusions, stops and recovery order take precedence. Neither a second assignment nor a new slot follows from a transfer.

Follow the [ascending roadmap](#ascending-roadmap) below for both directions, and refresh the [progress note](#progress-note) at each SGD closeout.

- Reuse **all relevant internal work** in either direction, including earlier ICML research, [AS history](../unassigned/adaptive-sgd.md), derivations, constructions, literature checks, dead ends and unpublished results. Follow the original proof and review, not just this index. Record the ID, source version and applicable hypotheses, quantifier order, information, noise, indices, dependencies, maturity and credit. Reprove only to establish fit, settle uncertainty, simplify or make a paper self-contained.
- Work independently on different questions. Use only the supplied prior snapshot, not other live outputs or private files. Neither concurrent report can be a premise of the other's test. The integrator must check imports and attempted falsifications independently, decide each grade on its own evidence, and give one advancement credit once. Report negative results, not just transfers that work. Respect [disclosure and search restrictions](../literature.md); keep blind challenges separate.
- At integration of **every material advance, correction or refutation**, update this map, both affected claim maps, attribution, manuscripts and queues as applicable before closeout. Keep IDs stable; add superseding rows with dated proof/trial links. For a weakened premise, trace reverse dependencies transitively through the register, overlap table and both texts; mark affected statements conditional or withdrawn until individually rechecked. Note unaffected arguments and why. Preserve prior verdicts, editions and failed attempts; annotate outside locked records. Commit reviewed updates for the next snapshot. If no material change, explain why in the trial and link it in the progress note.

## Model and proposed headline

**SGD-M.** Paid square model: $D=[0,1]^2$, Euclidean projection, $X_0=(1,0)$, $x_i=X_{i-1}$, $X_i=\Pi_D(x_i-a_i G_i)$. $F$ is convex and globally Euclidean 1-Lipschitz on the plane. Announce finite $a_i\ge0$ before the reply. A fixed Borel kernel on public history and that commitment sees neither hidden coins nor future choices. Given pre-reply information including the announcement, the mean belongs to the global subdifferential at $x_i$ and the raw second moment is at most two. Private randomness is independent of fresh innovations. Every reply costs one, even probes, zeros and holds. No values, extra samples, resets or modified gradients. Write $\Delta_t=F(X_t)-\min_D F$, $R_t=t^{1/4}\Delta_t$. The older **state** $x_n$ has only $t=n-1$ replies; shift the target too. See [full conventions](paid-standalone.md#theorem).

The desired matched theorem is **A + B + C**, subject to verification and priority checks. Probability one is separate for each specified experiment.

- **SGD-A**: for each deterministic schedule or Borel law $Q$ of finite nonnegative steps drawn privately before play independently of oracle innovations, there exists one $I_Q$ before the draw with $\limsup R_t=\infty$ a.s. jointly. No instance per seed and no single instance claimed for all laws.
- **SGD-B**: one deterministic horizon-free feedback policy, then each admissible instance, gives $R_t\to0$ a.s. Feedback can be deterministic without being pre-play.
- **SGD-C**: for each deterministic $c_t>0$ tending to zero, not necessarily monotonically, one $I_c$ before policy selection gives $\limsup R_t/c_t=\infty$ a.s. for each predictable policy separately, including private randomization. Never shift $c_t$ without proof. This is not A with $c_t=1$; on $(I_c,\pi_*)$ B and C coexist.

The same public instance can be used in A and B under **different laws**. One cannot condition on the future steps of a feedback run as if they were exogenous. No pathwise dominance, better polynomial exponent, common null set, step-blind or IID lower theorem follows.

## Result register and dependency edges

Use the [lab ladder](README.md#maturity-of-a-claim) for grades (see “Maturity of a claim”). Below **W** is an internal written result, **I** a documented independent check only in the cited scope (typically AI integration, not human or blind), **Cnd** conditional with missing premise, **X** exploratory/ungraded including conjectures, **H/F** human or formal verification only for the exact attested statement, **P** publication-ready only after the full gates. These are annotations, not new scores. No H or P for the headline; no automatic upgrade on reuse.

| Stable ID | Authority and dependency | Scope, check and limit |
|---|---|---|
| SGD-T1 | [Square proof, Theorem 1](../paper/last-iterate-sgd/square-proof.md), [print check](../paper/last-iterate-sgd/print-recovery.md) | W2/I. State index $n$, positive finite nondecreasing $L_n$, $L_n/n$ eventually nonincreasing to zero, $B_n=(L_n/n)^{1/4}$. Given the profile, existence of a horizon-free deterministic schedule giving a.s. little-o of $B_n$ on every instance, existence for big-O and $\sum 1/(nL_n)<\infty$ are equivalent. Upper: $1/(nB_n)$, entry and stopped retention. [Wider upper](diameter-free-envelope.md) does not extend the lower by itself. |
| SGD-MOVE | [Movement theorem](weighted-movement.md), [two derivations](randomized-schedules.md) §2 | W2. Divergence of that mass iff every finite-energy deterministic schedule has $\liminf B_n\sum_{i<n}a_i=0$, energy $\sum(a_i/B_i)^2$. No general full limit asserted. Used in necessity and law transfer, not a feedback guarantee. |
| SGD-T2 | [No common schedule](../paper/last-iterate-sgd/square-proof.md#corollary-no-common-schedule), [order audit](referral-order.md) | W2/I. Each deterministic schedule first, then a finite-mass profile and fixed instance giving infinite normalized limsup. Pilot and diagonal; not a universal hard profile. |
| SGD-LAW | [Fixed-law frontier](fixed-law-frontier.md) §§3–4, [different kernel](randomized-schedules.md) §§2–7, [reconstruction](../experiments/mixed-energy-corollary-reconstruction.md) | W2. T1 extends to private laws: divergent mass forces infinite limsup for one instance per law, conditional innovation probability one on almost every schedule. MOVE plus positive weighted prefixes, plateaus and signed shocks, or sparse speeds and marked shocks. Do not splice their kernels. [Escape](opw-escape-credit.md) prevents assuming a fixed predecessor example suffices. |
| SGD-A | LAW at $L=1$; [D5/D8 interface](paid-comparison.md), [reader ledger](paid-reconstruction.md); [direct appendix](../paper/adaptive-sgd/preplay-appendix.md) | W for internal corollary; see A2 for the strengthened proof. D8 comparison W2/I **conditional**, cited D9 route blocked on anonymous access. Continuous presentation X, not a D9 rescore. See below. |
| SGD-A2 | [Binary pre-play proof](binary-preplay.md), [check](../experiments/paid-window-record-retention.md#review-last-iterate-sgd) | W2/I. A with one deterministic vertical response and at most two conditional replies, raw moment at most $11/14$. Law-dependent center excludes countably many word atoms. No fixed alphabet, seed access or feedback lower bound. |
| SGD-PAY | [Paid prefixes](paid-prefix.md), [stopped motion telescope](paid-motion-stopped-telescope.md), [check](../experiments/paid-motion-stopped-telescope.md#independent-reconciliation) | W2/I. Exact dyadic probe/slot rule of [§1](paid-standalone.md), predictable reach through failure, absolute tracking and a common actual suffix imply $\mathbb E\sum_i\sqrt i\,a_i^2<\infty$. A post-reply survival mask can bias the sum. Exact contraction alone does not pay for noisy restarts. |
| SGD-B | PAY + [destination transfer](paid-destinations.md), [review](../experiments/paid-destination-tail-transfer.md#review-adaptive-sgd), [standalone](paid-standalone.md) §§1–5 and A4 | W2/I on M. Renew at calendar anchors through holds. Weighted energy alone fails (all steps zero); progress and probe tests matter. The alternative envelope comparison does not remove all proximal analysis. |
| SGD-REC | PAY + [paid record proof](paid-record.md), [check](../experiments/paid-window-record-retention.md#review-adaptive-sgd) | W2/I. B from the weighted bound, rule and actual states: early visit and running-record error $o(n^{-1/4})$ through $4n$ a.s. along dyadic starts. No second comparison. PAY itself still uses geometry. |
| SGD-C | [Multiplier proof](paid-multiplier.md), [standalone](paid-standalone.md) §§6–9, [review](../experiments/square-oracle-multiplier-audit.md#review-adaptive-sgd) | W2/I on M. Tail envelope of $c$ spaces plateaus; divergent predictable hazard uses stopped sums, not conditioning on realized steps. Shares shock and no-hit ideas with LAW, does not require A. |
| SGD-SEP | M + A2 + B (PAY + REC); sharpness adds C. [Historical comparison and credit](paid-comparison.md), [independent reconstruction limits](paid-reconstruction.md) | Cnd for manuscript inclusion. Recheck off-support permission and both event orders in one anonymous text. If A is withheld, [B and C stand separately](../paper/adaptive-sgd/anonymous.md) with [supplement](../paper/adaptive-sgd/supplement.md). |
| SGD-IID | [Boundary selection](iid-selection.md), [envelope protection](enveloped-accumulation.md), [smooth counterexample](smooth-population.md), [interior](interior-entry.md), [stationary face](stationary-shocks.md) | W2, differing hypotheses. Fixed IID sample losses are not arbitrary public kernels. For the irregular A.4 pair a common square-integrable envelope protects where uniform integrability alone need not; an interior argument need not survive a face. Not a lower bound over all schedules. |
| SGD-DIM | [A.4 definitions](segment-proof.md) §1, [square](tangential-occupation.md), [cube](cube-occupation.md), [four](four-occupation.md) §1, [pulses](high-dimensional-pulses.md) §1; [reviews](../unassigned/last-iterate-sgd.md#claim-map) | W2/I per fixed law. $a_n=B_n/\sqrt n$ on the specified clock, central stationary segment, smooth IID gradients with UI squares, constant fair last gradient $\pm1/16$ along the segment per draw. Actual gap $o(B_n)$ a.s. in dimensions 2–4; one law with infinite normalized limsup in each fixed dimension ≥19. Without the sign, [recurrent departures](segment-proof.md) defeat the square inference. Dimensions 5–18 unresolved here; do not infer the dimension of B. |
| SGD-FORMAL | [CriticalMovement](CriticalMovement/README.md), [StaircaseBarrier](StaircaseBarrier/README.md), [ProjectedShock](ProjectedShock/README.md) | F only for the frozen scalar/auxiliary Lean statements and their pinned audits. Check exact scales, boundedness and translations first. No formal certification of LAW, A, B or C. |

## Endpoint transfer and falsification

The harmonic mass diverges. In LAW, $n=t+1$ costs only the positive factor $(t/(t+1))^{1/4}$. For an independent check, the strict-prefix route at $L=1$ bounds $\sum_n n^{-3/2}(\sum_{i<n}a_i)^2$ by $16E$ on finite energy: split off $i^{-3/8}$ in Cauchy–Schwarz, sum $i^{-3/4}$ to $n$ and $n^{-5/4}$ beyond $i$. Truncate to $E\le j$ and average with harmonic weights as in [§2](randomized-schedules.md). This selects deterministic sparse times even without integrable energy. The [weighted-mean version](fixed-law-frontier.md) works for general divergent profiles.

For A prefer [A2](binary-preplay.md): deterministic dates and a translated staircase permit a two-point kernel. Bound the capped distance directly; its Euler map need not be monotone, and the clock estimate below assumes continuity and Lipschitz control not available at the jumps.

**Continuous alternative only.** The tail inequality gives a **full** normalized movement limit at $L=1$, so bounded convergence on the finite-energy event replaces the weighted prefix theorem. The new text counts through call $t$ and uses a capped-distance barrier instead of inverting a clock. Independently, on the late tail the clock $H(w)=\int_w^{1/2} ds/\psi(s)$ increments by at most $2\lambda_i\le3a_i/2$ by Lipschitzness. Thus $H(w_{t_j})\le H(w_{r-1})+3A_j/4<A_j\le H(\rho_j)$ eventually. This also forces the claimed plateau bound. It would fail without no-hit protection: an unbounded first step can project directly onto a boundary minimum. A mixture of zero and constant positive schedules tests both energy branches; choosing the branch after the draw is illegal. The case $c_t\to0$ in C alone cannot prove A. None of this establishes priority.

**Independent check of the working appendix** (Hermes AI, not a study grade; appendix SHA-256 `b2809a8f483cafea5cbe38a1fbd5f70fe24dd91dcb862301bc36de504d4fc83e`). A separate reader checked the law-before-draw quantifiers, exceptional set, moment cap, projection and conditional shock bound and found no flaw. Its alternative barrier check: with $h=2\rho_j$ and $z_i=(h-w_i)_+$, Lipschitz monotonicity gives $\psi(w)\le\beta_j+(w-h)_+$. The late update with $\lambda_i\le1/2$ implies $z_i\le z_{i-1}+\lambda_i\beta_j$, hence $z_{t_j}\le3\rho_j/8$ from zero deficit. This checks the stated argument, not a blind reconstruction, priority, the feedback proof or the combined anonymous manuscript. Keep the direct insertion ungraded pending its own eligible test.

## Contribution and overlap matrix

First presentation means proposed manuscript placement, **not** external publication. Preserve the [original attribution matrix](../paper/last-iterate-sgd/attribution.md), [AI-use history](../paper/last-iterate-sgd/public-contribution.md), [adaptive record](../paper/adaptive-sgd/README.md#claim-map-and-attribution) and primary comparisons in [D8](paid-standalone.md). Recheck primary editions for decisive assertions.

| Foundation / origin | Paper A · adaptive, ICML 2027 | Paper B · possible future work, no slot | Residual originality and risk |
|---|---|---|---|
| T1, MOVE, T2, LAW · original direction | Include the needed endpoint with proof and provenance. | General criterion, attainable rates and schedule-before-profile result first developed in original draft; distinguish law extension. | Synthesis; credit Hardy/Bennett via Okpoti–Persson–Wedestig, OPW, earlier affine/proximal and sparse-speed arguments where used. Do not resell A. |
| A, C · shared energy split | First proposed joint presentation with B. Law first for A, factor first for C. | Reference shared special case; justify genuinely wider applications. | Ou–Paudice–Wang (OPW) already supply shocks, no-hit and log obstruction. Respacing is not an independent shock invention. Neither the appendix nor a second rendering earns new lower-bound credit. |
| A2 · original; REC · adaptive | First intended joint use of the binary obstruction and actual-state progress. | Reference the shared comparison, not another endpoint novelty claim. | OPW already supplies movement and the shock split; Yousefian et al. use the signed projected square. Assess atom avoidance, outward compensation and the paid visit/record argument separately. |
| PAY, B, SEP · adaptive | Feedback, noisy-motion financing and progress, then matched separation if verified. | Cite as boundary, not a second claim. | Candidate contribution, not established priority. Compare exact geometry (Daniilidis et al.), OPW envelope descent and Li–Orabona past-only scaling at their actual outputs and hypotheses. |
| IID, DIM · original direction | Import only supported implications. | Potential first full treatment of geometry/noise transition and broader attainable-rate theory. | Need independently significant results and closest-work review, not the same lower argument on another box. |

Do not reserve an essential lemma for a hypothetical paper. Record first actual appearance, cross-reference, disclose overlap and check venue rules before release. If the remaining science cannot sustain two distinct papers, recommend **one stronger unified paper**. Neither this strategy nor mathematical reuse changes the four-slot calendar or author, disclosure, human review and anonymous-access gates.

## Ascending roadmap

**Aim:** characterize when feedback improves almost-sure last-iterate rates, with the broadest correct hypotheses and a demonstrably original contribution. These are priorities, not a queue, registrations or cycle quotas. Level numbers are **not** proof grades or ICML D-numbers. The model, result IDs and attribution above are part of every record. Unless changed explicitly, use SGD-M, the paid index and the quantifiers of A/B/C.

1. Complete the frozen investigation first. At each eligible handoff choose the first unresolved objective where a decisive test could materially change the science or submission. Secure genuine lower dependencies first; L1 is the highest substantive priority. A blocked dependency or an independent complementary opportunity can justify higher work. Explain why, name the obstacle, eliminated routes and return trigger, and keep pursuing the best independent question within the normal eligibility rules. No reset of [stalls or deadlocks](../agent-lab.md). Allow as many productive studies as needed, not activity for its own sake.
2. Prefer constructive algorithms, guarantees, feedback and extensions in [adaptive](../icml-backlog.md); impossibility, nonadaptive controls, IID, geometry and limitations in [last iterate](../unassigned/last-iterate-sgd.md). These are preferences, not evidence restrictions. Before freezing either plan identify the level, applicable result IDs, remaining objection and distinct falsifier within the assigned scope. No duplicate work or credit. Use targeted [originality checks](../literature.md) throughout, particularly on any widening of scope. Do not repeat a check without a specific unresolved objection or required release gate.
3. Keep the strongest established version with exact scope and evidence as fallback at every step. A stronger claim failing does not weaken it; a defect in a shared premise does require reassessment. Protect the [ICML milestones and scope freeze](../publication.md#icml-intermediate-checks) over speculative gains. Keep later work separate unless independently justified, compatible with registered claims and safe for readiness. No autonomous publication actions.

**Reading and updating the records.** Status concerns the stated objective, not every input. Use UNSTARTED (no dedicated test here), ACTIVE, PARTIAL, ESTABLISHED-INTERNALLY, INDEPENDENTLY-CHECKED (within cited scope), BLOCKED, REFUTED, SUBSUMED-BY-PRIOR-WORK or HUMAN-VERIFIED with evidence. A failed technique leaves the question open; a legal counterexample refutes the exact conjecture; impossibility needs a proof over the full claimed class; subsumption needs an explicit prior implication. AI agreement, repetition and software checks do not certify mathematics. Closest prior means the nearest identified control, **internal** if so indicated, not an exhaustive search. “None recorded” is not negative evidence.

At every SGD closeout the integrator updates affected records, including the parent level, and the progress note below before grading. Link the reviewed trial for detail, including failed routes, next test, fallback and the [eight-part report](../agent-lab.md#icml-backlog-at-closeout). Record no change explicitly; do not repeat entries or edit sealed records on recovery.

### L0 · Secure the baseline

- **Status:** PARTIAL · **Objective:** Independently secure SGD-PAY, B, C, T1 and LAW, including predictable execution, all paid probes, attribution and dependencies.
- **Strongest result:** B/C on the square, including payment at failure; T1 and LAW for the original profiles. · **Proof:** [Rule and pair](paid-standalone.md), [prefix](paid-prefix.md), [charge](paid-motion-stopped-telescope.md), [REC](paid-record.md), [T1](../paper/last-iterate-sgd/square-proof.md), [LAW](fixed-law-frontier.md).
- **Gap:** D8 post-energy dependency discharged. Pin scope and address originality and human review before lock. · **Closest prior:** OPW descent and shocks, Li–Orabona timing, DDCL geometry, Yousefian et al. Prop. 1.
- **Originality:** Candidate stochastic motion and progress argument; criterion is synthesis. · **Objection:** Survival after the reply biases centering; count the crossing even on final failure.
- **Failed approaches:** Energy alone permits all holds; finite closed probes can have a high gap. · **Next test:** Carry REC into the matched L1 test. No general repeat of D8.
- **Reopen:** A concrete unpaid edge, missing hypothesis, prior implication or required independent gate. · **Publication:** Preserve D3 and B/C, freeze dependencies by Jan 10.

### L1 · Complete the adaptivity separation

- **Status:** PARTIAL · **Objective:** Independently reconstruct A, B and C together in one anonymous, self-contained account on SGD-M.
- **Strongest result:** A2, B and C individually checked on M, not a reconstructed anonymous whole. · **Proof:** [Binary A](binary-preplay.md), [motion](paid-motion-stopped-telescope.md), [REC](paid-record.md), [C](paid-multiplier.md); [prior access limit](paid-reconstruction.md).
- **Gap:** One matched text with all essential inputs, common history, information, costs and proof of learner substitution. · **Closest prior:** Internal LAW and the AS series; OPW controls in the matrix.
- **Originality:** Potential feedback separation at a fixed exponent; not three independent novelty claims. · **Objection:** A kernel legal only on pre-play paths need not work off support for B. Events belong to different laws.
- **Failed approaches:** D9 citation route blocked for access, not refuted. A constant is not a null factor. · **Next test:** D5: fix one self-contained proof, independently derive its law changes, all paid claims and dependencies before comparison. Reject a missing premise or unsupported substitution.
- **Reopen:** Direct test needs the self-contained text, not publication of LAW. Revisit the old citation route only under its D9 trigger. · **Publication:** First-choice ICML package only after independent and originality checks. Otherwise retain B/C.

### L1A · Predetermined steps

- **Status:** INDEPENDENTLY-CHECKED · **Objective:** For every deterministic or independent pre-play law $Q$, one fixed $I_Q$ before sampling forces $\limsup R_t=\infty$ jointly a.s.
- **Strongest result:** W2/I, SGD-A2 on M, no integrability of schedule energy or extra vertical randomness. · **Proof:** [Construction](binary-preplay.md), [review](../experiments/paid-window-record-retention.md#review-last-iterate-sgd). The [continuous alternative](../paper/adaptive-sgd/preplay-appendix.md) stays ungraded.
- **Gap:** Integrate the law change in L1; not a blind or human verdict. · **Closest prior:** T1, MOVE, LAW and OPW App. E (including full movement little-o).
- **Originality:** Special case with a sharper support bound, not another discovery of A. · **Objection:** An exceptional support point can hit the center; almost every seed suffices.
- **Failed approaches:** Deterministic substitution at the old center can lose an atom. · **Next test:** Check one public protocol under both learners; test the scalar obstruction separately at L2.
- **Reopen:** Concrete projection, exceptional-set, moment, history or access defect. · **Publication:** Direct proof for ICML with original-direction credit.

### L1B · Constructive endpoint

- **Status:** INDEPENDENTLY-CHECKED · **Objective:** One deterministic horizon-free policy, then every instance separately: $R_t\to0$ a.s.
- **Strongest result:** W2/I, every paid time on M. · **Proof:** [PAY](paid-motion-stopped-telescope.md) then [REC](paid-record.md); independent [D3](paid-destinations.md) route retained.
- **Gap:** No known endpoint gap here; validate preservation in the combined text. · **Closest prior:** OPW Thm 4.2, DDCL Thm 3.3, Li–Orabona (2). Yousefian et al. Prop. 1 uses smoothness and persistent gains.
- **Originality:** Potential gain is financing motion and certifying progress, not merely using the past. · **Objection:** Predictable reach must include the last failed edge and the longest holds.
- **Failed approaches:** Actual iterates can reverse; selection on a slot outcome biases noise. · **Next test:** In D5 verify progress from the executed policy under the substituted kernel, not on a fixed sampled sequence.
- **Reopen:** Concrete reach, tracking, progress or prior-implication objection. · **Publication:** Constructive core of the fallback.

### L1C · Sharpness against predictable policies

- **Status:** INDEPENDENTLY-CHECKED · **Objective:** For each deterministic $c_t>0$ tending to zero, one fixed $I_c$ before policy choice forces $\limsup R_t/c_t=\infty$ a.s. for each predictable policy separately.
- **Strongest result:** W2/I on SGD-M, including private randomization, no monotonicity required. · **Proof:** [Multiplier proof](paid-multiplier.md), [standalone §§6–9](paid-standalone.md) and SGD-C review.
- **Gap:** Preserve the order and paid factor through integration; no uniform event over policies. · **Closest prior:** Ou–Wang Thm 3.1 pulse spacing and OPW App. E shocks.
- **Originality:** Credit antecedents; assess only the all-policy transfer as a distinct step. · **Objection:** Conditioning on all future feedback steps can destroy the conditional shock law.
- **Failed approaches:** Shifting an arbitrary null factor by one index is unsafe. · **Next test:** Check changed statements against the stopped hazard and factor envelope, not against A.
- **Reopen:** A legal exceptional policy, indexing discrepancy or matching prior theorem. · **Publication:** Sharpness clause of the fallback, not nonadaptive impossibility.

### L2 · Every fixed finite cube

- **Status:** PARTIAL · **Objective:** Prove B on $[0,1]^d$ for every fixed finite $d\ge1$ with the strongest matching A/C; permit dimension-dependent constants.
- **Strongest result:** Planar charge and endpoint; quantitative width loss for exact finite-dimensional self-contracted tails. SGD-DIM concerns a different clock. · **Proof:** [Geometry](feedback-geometry.md) points 1 and 6, [stopped telescope](paid-motion-stopped-telescope.md) (D).
- **Gap:** No full noisy restart transfer through PAY for arbitrary dimension. REC removes a second trajectory but still needs the correct diameter, probe, slot and compactness bounds. · **Closest prior:** DDCL Thm 3.3 proof (3.6).
- **Originality:** Width loss itself is prior; isolate the noisy transfer beyond substitution. · **Objection:** Separate comparison paths cannot telescope without common actual suffixes and summable absolute errors.
- **Failed approaches:** Noisy reversals defeat exact contraction; finite length alone does not price restarts. · **Next test:** Test finite directional nets versus mean width of suffix convex hulls for $D_M^n\le C_d W_M+C_d^\prime E_M^*$ replacing $8W_M+9E_M^*$. Propagate through proximal tracking, compactness, $\sqrt d$ diameter, failed slots, restart sums and progress. Separate policy inputs from proof constants; test embedding for $d\ge2$ and scalar obstructions separately. Complementary lower test: one scalar objective for both energy classes under every pre-play law (instance after law), versus a law escaping all scalar instances.
- **Reopen:** A uniform-in-horizon transfer or counterexample to the proposed charge, not merely a larger net. · **Publication:** First extension if fully supported; do not risk the square package.

### L3 · Minimal domain hypotheses

- **Status:** PARTIAL · **Objective:** Extend B through 3A–3D in order, retaining each success. Identify where compactness, diameter, projection, coercivity or attainment is needed.
- **Strongest result:** T1 finite-mass sufficiency extends to closed convex domains; paid B on the square. · **Proof:** [Closed-domain control](diameter-free-envelope.md) §§1–4. [Paid argument](paid-standalone.md).
- **Gap:** Finite-mass control excludes the endpoint $L=1$. · **Closest prior:** Internal diameter-free bound; DDCL for bounded exact curves.
- **Originality:** General lower examples are not a general upper theorem. · **Objection:** Stopping on a ball may change both the actual rule and its certificates.
- **Failed approaches:** No general adaptive reduction recorded. · **Next test:** Trace every geometric use in L2, starting with compact domains; separate universal upper from existential worst-domain lower.
- **Reopen:** A justified lossless transfer or a genuine geometric obstruction. · **Publication:** Keep each proved class as fallback; no global claim from the square.

### L3A · Compact convex domains

- **Status:** UNSTARTED · **Objective:** B on every nonempty compact convex $D\subset\mathbb R^d$, fixed feasible start.
- **Strongest result:** Paid square and finite-mass general control. · **Proof:** [PAY](paid-motion-stopped-telescope.md); [Closed-domain control](diameter-free-envelope.md) §§1–4.
- **Gap:** Boundary, lower-dimensional affine hull, arbitrary diameter and policy calibration. · **Closest prior:** DDCL exact width and internal square PAY.
- **Originality:** Distinguish a change of constants from a new mechanism. · **Objection:** A singleton forbids a hard example on every domain.
- **Failed approaches:** Per-domain necessity refuted by the singleton, not worst-case necessity. · **Next test:** Test L2 with metric projection alone: affine hull, diameter zero and non-box faces, no coordinate clipping lemma.
- **Reopen:** Cube transfer available or an independent domain-neutral charge. · **Publication:** Keep compact upper even if unbounded extension fails.

### L3B · Closed convex domains

- **Status:** UNSTARTED · **Objective:** B for every nonempty closed convex finite-dimensional domain with attained minimum, without assuming bounded iterates.
- **Strongest result:** Finite-mass deterministic upper needs no diameter bound. · **Proof:** [Closed-domain control](diameter-free-envelope.md) §§1–4.
- **Gap:** Derive boundedness or localize noisy motion and progress without assuming a finite diameter. · **Closest prior:** Internal projected-distance integrability argument.
- **Originality:** Need noncircular feedback stability, not just deterministic localization. · **Objection:** Using paid energy to bound radius while using radius to prove that energy is circular.
- **Failed approaches:** No endpoint localization failure proved. · **Next test:** Stop at first exit; seek bounds on exit probability tending to zero with radius, tracking every radius cost and testing noncoercive flat directions.
- **Reopen:** A noncircular radius estimate or an escaping admissible trajectory. · **Publication:** Preserve compact result regardless.

### L3C · Unconstrained optimization

- **Status:** UNSTARTED · **Objective:** B on $D=\mathbb R^d$ when admissible, initially with attained finite minimum. Identify any necessary stability hypotheses.
- **Strongest result:** Identity projection is included in finite-mass sufficiency. · **Proof:** [Closed-domain control](diameter-free-envelope.md) §§1–4.
- **Gap:** Determine whether proof or policy needs a projection barrier or growth at infinity. · **Closest prior:** Internal closed-domain control; 3B would include this case.
- **Originality:** If 3B applies, record a corollary, not a new contribution. · **Objection:** Removing attainment can invalidate the comparator, even for finite infimum.
- **Failed approaches:** None recorded for B here. · **Next test:** Specialize 3B first; if blocked, test direct distance drift without projection on noncoercive objectives before weakening attainment.
- **Reopen:** Closed-domain resolution or a distinct unprojected stability argument. · **Publication:** State only the exact unconstrained corollary earned.

### L3D · Scale and initialization

- **Status:** PARTIAL · **Objective:** Remove avoidable fixed Lipschitz, raw moment, start and domain scales. Distinguish known parameters from a parameter-free rule.
- **Strongest result:** Arbitrary finite $H,V$ and fixed feasible start for deterministic finite mass. · **Proof:** [Closed-domain control](diameter-free-envelope.md) §§1–4.
- **Gap:** No paid adaptive calibration for unknown scales established here. · **Closest prior:** Internal diameter-free upper with instance constants.
- **Originality:** Rescaling with supplied constants alone is not adaptivity. · **Objection:** Estimating scale may use unpaid observations or assume stronger tails.
- **Failed approaches:** None recorded for unknown-scale B. · **Next test:** Normalize with known scales first, including degenerate zero cases; then test a paid scale update without hidden bounds, including every restart.
- **Reopen:** Explicit scale dependence of a surviving theorem or a scale indistinguishability example. · **Publication:** Preserve explicit-constant versions and distinguish assumptions from algorithm inputs.

### L4 · Is step visibility essential?

- **Status:** PARTIAL · **Objective:** Determine A and C when the current step is hidden; compare visible public history, past-only history, fixed query kernels and fixed IID sample losses.
- **Strongest result:** B restricts to admissible subclasses; A2 uses only two replies but still sees the step; visible-step lower proofs and special IID controls only. · **Proof:** [A2](binary-preplay.md), [LAW](fixed-law-frontier.md), [C](paid-multiplier.md), [IID](iid-selection.md).
- **Gap:** One step-blind law per required quantifier order or a positive escape; distinguish public inferability and private randomness. · **Closest prior:** OPW App. E calibrates shocks to steps.
- **Originality:** Hiding an inferable deterministic action need not change information. · **Objection:** A shock scale chosen from a hidden innovation of the learner is not legal.
- **Failed approaches:** Deleting the step argument does not justify an unchanged calibrated shock. · **Next test:** Write the oracle filtration including public policy knowledge and past steps. Test dispersed conditional step laws against multiscale shocks, deterministic inference as control; separate policy-specific simulation from C’s one instance.
- **Reopen:** A legal blind hazard bound, information obstruction or escaping policy. · **Publication:** Weaker-oracle robustness only with a matched proof.

### L5 · Fixed IID stochastic optimization

- **Status:** PARTIAL · **Objective:** For $F(x)=\mathbb E f(x;Z)$ and $G_i\in\partial f(x_i;Z_i)$ with fresh IID draws from a single trajectory-independent law, settle 5A–5D or the strongest replacement rates.
- **Strongest result:** SGD-IID and DIM show sharply different behavior for particular clocks; B for admissible subclasses. · **Proof:** [Selection](iid-selection.md), [UI](uniform-shocks.md), [smooth samples](smooth-shocks.md), [smooth mean](smooth-population.md), [envelope](enveloped-accumulation.md).
- **Gap:** A criterion over schedules and policies under weak second moments, not just a hard clock. · **Closest prior:** Internal A.4 positive and negative controls, including [four dimensions](four-occupation.md) and [pulses](high-dimensional-pulses.md).
- **Originality:** Transfer to a fixed distribution must do more than relabel a public kernel. · **Objection:** A queried coordinate can encode the schedule; sample smoothness need not yield a common envelope.
- **Failed approaches:** Uniform integrability alone does not give envelope protection on A.4. · **Next test:** Separate pointwise second moments, UI and common square-integrable envelopes; compare fixed measurable selections to unique gradients, smooth losses to smooth population. Remove coordinate encodings as a control. If impossibility fails, prove a positive rate and seek a matching converse.
- **Reopen:** An uncovered schedule regime, genuine IID construction or uniform positive bound. · **Publication:** Major conventional-model objective; not a claim of the visible-kernel paper.

### L5A · Deterministic IID obstruction

- **Status:** PARTIAL · **Objective:** For each fixed deterministic schedule seek one IID instance forcing infinite endpoint limsup, or characterize escaping schedules.
- **Strongest result:** Divergent unweighted square sum permits fixed selected shocks; exact weak-square test for scalar single jumps. · **Proof:** [Selection §§A–B](iid-selection.md), [smooth example](smooth-shocks.md).
- **Gap:** Cover square-summable schedules with divergent weighted energy and reconcile the slow-movement branch under fixed sampling. · **Closest prior:** Internal IID clock selection versus OPW step calibration.
- **Originality:** Query encoding limits the interpretation of the control. · **Objection:** A fixed law must give valid sample slopes and pointwise moments at every feasible query.
- **Failed approaches:** Finite weak-square count bound prevents scalar IID single-jump divergence, not accumulation. · **Next test:** Test accumulation on the critical power schedule against envelope protection; compare a clock-free law to state encoding.
- **Reopen:** A new accumulation estimate or a single schedule with a universal positive proof. · **Publication:** Deterministic comparison first, never advertised as randomized.

### L5B · Private pre-play IID obstruction

- **Status:** PARTIAL · **Objective:** For each independent law of schedules seek one fixed IID loss law before the seed with joint a.s. divergence, or a randomized escape.
- **Strongest result:** 5A covers some point masses; LAW handles arbitrary laws only under the richer oracle. · **Proof:** [Randomized controls](randomized-schedules.md), [selection](iid-selection.md).
- **Gap:** Transfer the energy split without step observation or seed-specific sampling. · **Closest prior:** Internal law-before-instance selection of sparse times.
- **Originality:** Needs a true uniformization over draws, not conditioning on the realized schedule to design losses. · **Objection:** Incompatible steps can visit the same query.
- **Failed approaches:** No general IID construction recorded; mixing seed-specific instances is not a proof. · **Next test:** Start with laws sharing prefixes but assigning dispersed steps at indistinguishable queries; test a common fixed loss and selection against collision bounds.
- **Reopen:** A seed-independent witness family or a separation of deterministic and randomized controls. · **Publication:** Required for the full pre-play statement in IID.

### L5C · IID adaptivity separation

- **Status:** PARTIAL · **Objective:** Match 5A/B with one horizon-free adaptive guarantee under the same IID law class, or locate a different boundary.
- **Strongest result:** SGD-B applies when fixed selection and fresh samples meet SGD-M support and raw moment assumptions. · **Proof:** [B](paid-standalone.md), [envelope control](enveloped-accumulation.md).
- **Gap:** No full matched IID lower bound. · **Closest prior:** Internal envelope result for one pair; conditional separation is stronger in oracle power.
- **Originality:** Inherited upper alone adds no novelty. · **Objection:** Changing selection or integrability between sides invalidates a separation.
- **Failed approaches:** Special hard schedules do not establish a universal obstruction. · **Next test:** Compare classes after 5A/B; if a common positive endpoint survives, optimize its rate rather than assert a separation.
- **Reopen:** IID lower or credible uniform competitor in an identical model. · **Publication:** Potential independent contribution subject to overlap review.

### L5D · IID sharpness

- **Status:** UNSTARTED · **Objective:** For each prescribed positive null factor, test one fixed IID instance against every predictable policy separately, or sharpen the attainable IID rate.
- **Strongest result:** Only B inherited generally here; C proved under the visible kernel. · **Proof:** [C](paid-multiplier.md), [single-jump limits](iid-selection.md).
- **Gap:** Replace policy-sensitive hazard by a policy-independent sample distribution. · **Closest prior:** OPW shocks and internal C are richer-oracle controls.
- **Originality:** Factor spacing alone is not a new theorem. · **Objection:** Repeated probes sample the same law, not a fresh step-calibrated family.
- **Failed approaches:** No policy-uniform IID test recorded. · **Next test:** Test uniform tail and accumulation limits along private step choices; if the endpoint changes, challenge the improved rate instead.
- **Reopen:** An IID candidate endpoint or a policy-uniform fixed-law hazard. · **Publication:** Claim sharpness only for the verified noise model.

### L6 · Minimum information and algorithmic power

- **Status:** PARTIAL · **Objective:** Characterize the least feedback and operations permitting B. Match sufficient constructions with impossibility for weaker capabilities.
- **Strongest result:** Paid probes, block decisions and displacement tests suffice; necessity unknown. · **Proof:** [Rule §1](paid-standalone.md), [horizontal control](probe-motion.md), [log clock](feedback-clock.md). [REC](paid-record.md) uses a record for analysis, not as feedback; no probe elimination.
- **Gap:** Strictly positive steps, no adaptive restarts, norm-only, displacement-only, delayed and partial feedback, simple implementable and standard adaptive methods. · **Closest prior:** Li–Orabona past-only scaling; internal PAY.
- **Originality:** Seek an information boundary, not a cosmetic rewrite. · **Objection:** Tiny positive moves can change the queried subgradient and what a step-visible kernel returns; norm of a mean is not a mean of norms.
- **Failed approaches:** No necessity proof recorded; a failed simulation would exclude only that simulation. · **Next test:** First isolate zero probes: can a positive-step block certify progress and still pay for motion? Test indistinguishable histories on the restricted observation filtration, then remove one resource at a time.
- **Reopen:** A stable paid replacement or a lower bound for the full restricted policy class. · **Publication:** Explanation or simplification, not required to protect B.

### L7 · Separable Hilbert spaces

- **Status:** UNSTARTED · **Objective:** Prove a dimension-free endpoint for closed convex feasible sets with attained minimum in separable Hilbert spaces, or a sharp finite/infinite separation.
- **Strongest result:** Planar B; OPW has a broader Hilbert guarantee with logarithmic loss. · **Proof:** [OPW comparison](paid-standalone.md), [geometry limits](feedback-geometry.md).
- **Gap:** Control motion and noisy proximal stability independently of dimension, or prove an algorithmic obstruction. · **Closest prior:** OPW Thm 4.2 versus finite-dimensional DDCL Thm 3.3.
- **Originality:** The target is removing the loss or proving the boundary, not Hilbert feasibility alone. · **Objection:** Diverging constants or lack of compactness of the unit sphere do not disprove B.
- **Failed approaches:** A fixed finite directional net cannot cover an infinite orthogonal family at small radius; that excludes a method only. · **Next test:** Challenge an energy or variational displacement potential on growing orthogonal blocks. Try monotone operator stability, martingale and stochastic approximation bounds before seeking one fixed infinite-dimensional hard instance.
- **Reopen:** A dimension-free estimate or a coherent obstruction surviving all eligible policies. · **Publication:** Either theorem is valuable; keep all finite-dimensional guarantees.

### L8 · Unified optimal-rate theory

- **Status:** PARTIAL · **Objective:** Find necessary and sufficient conditions for attainable almost-sure last-iterate rates by policy, feedback, oracle information, noise and moments, dimension, geometry, smoothness, convexity, feasible domain and resources.
- **Strongest result:** T1 and LAW classify regular predetermined targets; B/C locate an adaptive endpoint on the square. IID dimension contrasts are scoped. · **Proof:** [Criterion](../paper/last-iterate-sgd/square-proof.md), [LAW](fixed-law-frontier.md), [paid pair](paid-standalone.md), SGD-DIM.
- **Gap:** No general equivalence spanning information classes and irregular profiles. · **Closest prior:** [Six-way comparison](attainable-envelope-priority.md), OPW and original T1/T2.
- **Originality:** Look for a unifying necessary statistic and a matching construction or exact phase transition, not another collection of cases. · **Objection:** A schedule per profile is not one schedule for all; changing quantifiers can reverse feasibility.
- **Failed approaches:** [Regular majorization](plateau-majorant.md) fails as a general reduction; [universal schedule](universal-schedule.md) fails for the specified profiles. · **Next test:** Compare movement versus energy across adjacent information classes at one common target; identify what replaces the mass criterion and test both implications against IID geometry.
- **Reopen:** A mechanism predicting multiple regimes or a counterexample separating competing criteria. · **Publication:** Long-term synthesis. Consolidate unless another manuscript has independently significant content.

## Progress note

Maintain one current summary here, keyed to the latest reviewed SGD trial(s). Put the durable eight answers and eliminated approaches in the linked trial, not a parallel grade log. Preserve previous versions in Git. A prospective test in a record never replaces [the frozen decision](../next.md).

**2027-01-01 · [paid-window-record-retention](../experiments/paid-window-record-retention.md#outcomes).** L0 dependency discharged, L1A/B/C checked separately on the paid square (written 2, independent AI reconstruction). No whole level publication-cleared. REC replaces the second comparison, A2 gives a direct binary lower. Test the combined argument before claim lock; preserve B/C and D3. L2 scalar lower complements the next proof test. No inference to hidden steps or IID laws. Originality, structural access and human gates remain open.
