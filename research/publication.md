# Four manuscripts for 2027

One original paper per [track](README.md#paper-portfolio), with [adaptive SGD](paper/adaptive-sgd/README.md) as the sole ICML target. The [last-iterate project](unassigned/last-iterate-sgd.md) is the complementary venue-free direction of the same [SGD programme](proofs/sgd-programme.md). All dates use Anywhere on Earth (AoE, UTC−12). Calls checked 25 December 2026. These are reminders, not scheduled jobs or evidence of submission. Confirm the live call and portal before any human handoff.

This calendar controls submissions, not execution concurrency. The [team roster](team.json) can include any number of independent projects. [Venue-free work](unassigned/README.md) has no calendar slot or automatic promotion. Audit overlap with those projects as well as other manuscripts before release.

For SGD, use the [contribution and overlap matrix](proofs/sgd-programme.md#contribution-and-overlap-matrix) at each scope and release review. Paper A targets the matched feedback separation and its limits. Paper B is a possibility, not a reserved venue: require distinct value beyond the shared endpoint (general rates, geometry or noise). Prefer one stronger paper if the remaining science does not justify two. Never withhold a needed result merely to split papers. Provide essential arguments in an anonymous reviewable form; prior hosting, publication or acceptance of our own results is not required for a self-contained proof. Preserve attribution, related-work and overlap disclosures, AI records, human verification and all venue gates.

## Official deadlines and author actions

|Track|Submission gate|Other items to verify with the authors|
|---|---|---|
|ICML · `adaptive-sgd`|Jan 14, 23:59: complete title, abstract and authors. Jan 22, 23:59: paper and supplementary material.[1]|See [confirmed status and remaining checks](#icml-administrative-readiness). Fee or granted waiver by Jan 28 if submitted. Eight main pages and AI Disclosure Statement.[1]|
|COLT · `colt`|Jan 29: full manuscript.[2]|Anonymous single PDF, 12 PMLR main pages. Preserve proof details and substantial human guidance. Document model, prompting and contributions in an AI usage section.[2]|
|ICALP Track A · `icalp`|Feb 10: submission to Algorithms, Complexity, and Games.[3]|Anonymous HotCRP submission. Put contributions and core ideas in the first ten pages after the title page, include proofs and an AI methodology section. Check reviewer obligations and consent to AI-assisted review.[3]|
|UAI · `uai`|Feb 26, 23:59: paper including supplementary material.[4][5]|Jan 25 is the opening and suggested OpenReview account date, not an abstract deadline.[4] Check reviewer nomination or exemption, final author order, eight main pages and mandatory AI statement before references.[6]|

For ICML also see the [author instructions summary](author-practices.md#icml-2027-fixed-constraints). Do not transfer the ICML abstract requirement to the other venues. Account, consent, reviewer, payment and submission actions are human responsibilities. Flag them early; pending human actions need not stop mathematical work.

## ICML administrative readiness

**Scope after reassignment.** The account and eligibility facts below concern the previously intended authors. Do not treat them as approval, authorship, contribution evidence, a registered abstract or a receipt for adaptive SGD. There is still only one planned ICML paper. Confirm the adaptive paper's actual contributors and consent, then apply the existing eligibility determination only if its premises still hold. No title, disclosure, draft readiness or milestone completion transfers from the prior manuscript.

**Confirmed by the author, Dec 27, 2026:** OpenReview account created; intended author list confirmed. Identifying details stay in the local, Git-ignored author record, not in planner inputs or the anonymous paper.

**Dec 31 reviewer eligibility check: complete.** On the confirmed facts, no author is an eligible reciprocal reviewer. That author group was exempt from designating one for a single planned submission. ICML checks quotas at abstract registration. This determination is not a submission receipt or a fee waiver.[7]

Do not flag eligibility again unless new information changes it (for example, a qualifying acceptance by Jan 14 or a change in the author list affecting eligibility) or ICML changes the policy. If submission plans change, reassess the quota separately.[7]

Remaining human checks:

- [ ] Dec 31: verify OpenReview profile activation and completeness, including current affiliation and publication information. Check the record of human contributions against the work performed.[7]
- [ ] Jan 14: confirm consent, complete the abstract forms, register the final title, abstract and authors, and retain the receipt.[1]
- [ ] Before submission: personally verify the research, proofs, originality and citations. Check that contribution disclosures are accurate and include the mandatory AI Disclosure Statement covering substantive use. Describe AI methods separately where required.[1]
- [ ] Jan 22: check anonymity, complete all remaining submission forms and file the paper and supplement. Retain the receipt. By Jan 28, confirm payment or a granted waiver.[1]

## Internal milestones, not venue deadlines

|Track|Question and closest theorem|Proof or sharp negative result|Full draft|Independent audit|Anonymous handoff|
|---|---|---|---|---|---|
|ICML|Dec 28|Jan 5|Jan 12|Jan 17|Jan 20|
|COLT|Dec 31|Jan 12|Jan 19|Jan 24|Jan 27|
|ICALP A|Jan 6|Jan 21|Feb 1|Feb 5|Feb 8|
|UAI|Jan 12|Feb 4|Feb 15|Feb 20|Feb 24|

At each handoff check all four rows, not just the outgoing venue. Record the next unmet milestone and its evidence or blocker per paper in the portfolio. Select by least remaining slack (time to milestone less work still needed), breaking ties by earlier hard gate and then scientific value. Protect writing and review time. Scope COLT while ICML is still in proof development; do not wait for submissions to start later tracks. If a milestone slips, narrow to a defensible result and record the risk; a failed attempt is not a publishable negative result.

## ICML intermediate checks

|By (AoE)|Evidence required to advance|If missing|
|---|---|---|
|Dec 28|One consequential conjecture compared with the nearest theorems, including lower bounds|Narrow or change the question if subsumed|
|Dec 31|Reconstruct the closest proof. Check profile activation, completeness, actual authors and contribution record for the feedback paper; apply the eligibility conditions above.|Resolve assumptions before claiming an improvement|
|Jan 5|Secure the key mathematical dependencies or a rigorous counterexample, identifying the regime. Prioritize the [matched A/B/C separation](proofs/sgd-programme.md#ascending-roadmap).|Separate failure of a technique from a negative theorem. Preserve the checked fallback.|
|Jan 10|Choose the strongest independently defensible theorem package. Freeze the intended primary contribution, assumptions and dependency versions. Record limitations, draft abstract and competing derivation.|Narrow to supported claims; flag an indefensible core rather than promise results.|
|Jan 12|Complete the full scientific draft and substantive abstract, title and author checks with consent.|No placeholder or unsupported extension.|
|Jan 14, 23:59|Human title, abstract and author registration deadline. Confirm the actual lock and receipt.|Escalate any risk to the authors; never presume registration.|
|Jan 17|Independent line-by-line mathematical and originality audit against the frozen abstract, including dependencies, closest results and boundary cases. Re-run supporting checks.|Narrow unsupported scope or escalate; never silently pivot.|
|Jan 20|Complete anonymous package rebuilt from pinned inputs, with supplement, independent critical read, ethics, disclosures and format checks.|Reserve time for fixes and human submission.|
|Jan 22, 23:59|Human full-paper and supplement deadline. Check receipt with authors.|Flag missing evidence; no claim of submission.|

These 2027 checks protect the ICML paper over speculative extensions. Record the Jan 10 **internal** freeze in the adaptive claim map; it is not the human registration. Later research may continue separately. Integrate a later improvement only if independently supported, consistent with frozen and registered claims and safe for submission readiness. Escalate any defect in a frozen claim immediately. Never register, submit, pay or perform other human-only actions for the authors.

## Promotion criteria

Apply these gates separately to each paper, whether developed in parallel or sequentially. Track each contribution, closest overlap with sibling papers, venue, deadline and abstract lock separately. A new topic never replaces the claim of a locked abstract. Do not submit overlapping versions as separate papers.

- Novelty: for each closest work, name the precise overlap, the unresolved difference, and what result would erase it. Compare information models, constants and parameter regimes, not just asymptotic notation. Check newer preprints, errata and journal versions again before claiming priority.
- Empirical: identify the target population, unit of independence and estimand. Match training data, architecture where appropriate, tuning opportunity, compute and stopping rule. Report variation across seeds separately from sample uncertainty. Use paired comparisons where justified. Include raw per-unit summaries, all attempts, exclusions and failure rates. Do not select the best seed. Plan power or precision against the minimum meaningful effect; a wide interval spanning zero is not equivalence.
- Theory: state assumptions and quantifiers, strongest existing theorem, novelty in hypotheses or conclusion, boundary examples, counterexample search and a second derivation or independent proof audit. Numerical checks are not proofs.
- Paper: link each claim in the [map](README.md) to a primary source or versioned evidence, exact regeneration command and scope. Maintain a working abstract, introduction, related work, method, results, limitations, impact, disclosures and reproducibility appendix under `research/paper/<paper-id>/` as warranted. Store sensitive drafts in ignored `private/`. New evidence must change a sentence, figure, decision or explicit open question. Red-team the strongest claim: write the rejection argument first, then answer it with evidence or narrow it.
- Human release gate: verify author accountability, conflicts, dataset licenses and consent, ethics review where needed, AI disclosure, originality, concurrent-submission rules, template, links, PDF metadata, Git history and archive anonymity. Use a clean export without this repo's history, paths, account identifiers or tracking URLs. Never upload, pay, sign, accept reviewing duties or contact organizers as part of a cycle.

Mark a manuscript ready only after a complete build, claim-by-claim evidence audit, comparison with the other three papers, independent critical read, venue checks and dated handoff. Record the artifact and remaining human actions separately. A submitted or accepted status requires a real receipt. If a gate is missed or evidence is insufficient, flag that track as at risk or missed, retain its work and prioritize the other viable tracks. Do not move it into a sibling slot, silently change venues, open a fifth paper or manufacture a result. Update changed official dates here, in `research/tools/publication.py` and in the boundary tests together.

## Sources

[1] https://icml.cc/Conferences/2027/CallForPapers
[2] https://learningtheory.org/colt2027/cfp.html
[3] https://2027.icalp.org/track-a
[4] https://www.auai.org/uai2027/call_for_papers
[5] https://www.auai.org/uai2027/important_dates
[6] https://www.auai.org/uai2027/submission_instructions
[7] https://icml.cc/Conferences/2027/ReciprocalReviewingAndSubmissionQuotas
