# Decision: does the published witness cover the missing scale?

Original key: siam-fixed-witness-attribution:5c1089980cd6b01db6b9bb7e7ede75e9c61380a3af3f1669ef6732557a8b3726

## Before looking at outcomes · 30 December 2026

ICML `last-iterate-sgd`, [D1](../icml-backlog.md#d1-independent-proof-and-novelty-audit), review literature. At `d8df47447e7dd4c95e4378285018b554eaf2daa4` the [paper](../paper/last-iterate-sgd/README.md#question) and [matrix](../paper/last-iterate-sgd/attribution.md) credit fixed-instance recurrence to a branch of the preprint, not the full obstruction. The [earlier proof comparison](../proofs/anytime-witness-quantifiers.md) is written level 2. The [edition log](anytime-witness-quantifier-audit-sources.json) records HTTP 403 HTML, not a journal proof. The new comparison starts at 0. Last ICML progress: [published excursion comparison](hudiani-published-excursion-credit.md), zero stagnant turns. Do not repeat either proof audit as a new result.

### Priorities

1. **Review the journal witness** — Unblock: Does the authenticated SIAM edition of Jain, Nagaraj and Netrapalli materially strengthen the fixed-instance witness beyond arXiv v2 at the D1 scale? Rank 1, 30 minutes. This decides whether the closest predecessor requires narrowing the ICML contribution before evidence freeze. The strongest contrary fact is that the v2 bounded strong examples miss the required scale even after fixed rescaling at steps n^(-2/3). Only new authenticated journal text can change that attribution.

2. **Test the journal quantifiers** — Challenge: Can a journal lower bound that appears to cover D1 still depend on the horizon, realized path or an expectation-only branch? Rank 2, 15 minutes conditional on authenticated text. A concrete dependency would defeat direct coverage and preserve the distinction between synthesis and an existing implication. The strongest contrary fact is that v2 already contains a fixed-path branch, so a blanket quantifier objection is insufficient. This is weaker than reviewing the entire witness because valid quantifiers alone do not settle the scale.

3. **Derive a witness transfer criterion** — Advance: What sufficient conditions on a published witness would permit fixed rescaling into the D1 square and conditional oracle without losing the divergent normalized limsup? Rank 3, 20 minutes. A transfer lemma could distinguish a genuine predecessor from a superficially similar theorem. The strongest contrary fact is that fixed rescaling cannot repair the known v2 exponent deficit. Without a materially changed journal witness this would spend proof time on an unnecessary supporting lemma.

ICML credit affects the abstract before the earliest freeze. The [COLT rate](colt-pending-width-certificate.md) is written, with lower-bound significance still open. Keep its Jan 12 evidence and portal check, Jan 19 draft, Jan 24 audit, Jan 27 anonymous handoff and Jan 29 paper. ICALP A and UAI have baselines and first comparisons but need contributions; their freezes are Jan 21 and Feb 4, drafts Feb 1 and 15, audits Feb 5 and 20, handoffs Feb 8 and 24 and papers Feb 10 and 26. Protect the Jan 25 UAI portal check. No parallel arm.

### Fixed test and controls

Pin Jain, Nagaraj and Netrapalli arXiv:1904.12443v2 Theorem 5 page 5 and Appendix B pages 13–19 against the authenticated SIAM journal theorem and corresponding proof for DOI 10.1137/19M128908X. The supplied v2 comparison distinguishes expectation from almost-sure failure at 1/t and records a fixed-path branch; its bounded strong examples after fixed rescaling have almost-sure gap little-o of n^(-1/4) for steps n^(-2/3). D1 requires for every positive finite nondecreasing sequence L with L_n/n eventually nonincreasing to zero and divergent sum of 1/(n L_n), and every finite-valued deterministic nonnegative step sequence, one fixed problem and oracle chosen after L and the steps but before all draws, independent of horizon and realized draws. Projected SGD starts at (1,0) on the unit square with a globally convex 1-Lipschitz objective, conditionally unbiased subgradient and conditional raw second moment at most two, without an IID requirement. The target is almost-sure infinite limsup of the last objective gap divided by (L_n/n)^(1/4). This is an attribution test, not a claim that D1 is proved.

Minutes 0–7: Seek a genuinely new authenticated full-text source for the SIAM edition, such as a journal-linked version of record or institutionally archived publisher edition with matching DOI and publication metadata. Reject the previous 403 HTML, unverified mirrors and preprint-only copies. If unavailable, stop without rerunning v2.

Minutes 7–13: Locate the journal theorem, proof and any authenticated correction; record page and equation references and map each schedule branch to the pinned v2 locations. Identify changes to the construction, event, scale or quantifier order rather than editorial changes.

Minutes 13–22: For each materially changed branch trace when the loss, oracle, schedule, horizon and randomness are fixed. Check projection, initialization, global Lipschitz extension, conditional mean and raw second moment, and whether any fixed rescaling preserves the prescribed steps. The decisive step is to derive from the journal witness itself a probability-one event on which every positive integer multiple of the target scale is exceeded infinitely often, for every admissible L and schedule, without changing the instance between multiples.

Minutes 22–26: Independently check the strongest claimed implication at L identically one and steps n^(-2/3) directly from the journal witness recurrences or bounds, separately checking any expectation-only or horizon-dependent branch. Do not reuse the old v2 calculation as journal evidence.

Minutes 26–30: Record a source-pinned attribution decision, unresolved branches and an anonymous comparison sheet for last-iterate-sgd only. Use local CPU, at most 5 GB scratch and no simulation. Schedule backward from the Jan 22 AoE paper: Jan 20 anonymous manuscript and artifact handoff, Jan 17 proof audit, Jan 14 title, abstract and author lock, Jan 12 draft while protecting COLT, Jan 10 dependency closure, Jan 5 evidence freeze, and Dec 31 profile activation, completeness and contribution checks. No claim pivot after lock, submission or release.

- Pass: Authenticated journal text supplies a material change and a complete source-pinned implication under every D1 quantifier and oracle condition, including the independent schedule check. Attribute the covered result to the predecessor, remove any independent novelty claim for that implication and retain only separately defensible synthesis within the existing ICML manuscript. A stronger but incomplete branch earns only explicitly delimited credit.
- Fail: An authenticated journal proof demonstrably retains the deficient witness or contains a specific incompatible branch, with a source-pinned logical obstruction or rigorous admissible schedule showing failure of the required normalized conclusion for that construction. Reject direct transfer from that proof, not D1 or the possibility of another proof. Preserve synthesis-only attribution and do not infer priority clearance.
- Stop: Stop at minute 7 without new authenticated full text, or at minute 30 if the proof mapping, rescaling, schedule coverage or probability-one event remains unresolved. Missing text and failed derivations are inconclusive. Preserve the current scope and return to consolidation and specialist review within the existing budget; allow one blind fresh-context review only if unused for this obstacle. Do not repeat the blocked publisher route or v2 analysis without a new source or instrument, reset stagnation on advice, or open another direction under a different name.

A missing journal version is **blocked**, not a negative comparison. A different branch at a smaller scale need not imply the target. Require primary locators and a second check of decisive lines (raw and layout text, rendered pages for ambiguity). If the journal changes credit, revise the comparison, matrix and manuscript together. No Lean promotion.

### Search and resources

Run the first two queries on local PMLR FTS (five hits each), then the four web searches (six each); allow at most two additional targeted searches from a discovered repository or correction. Keep returned URLs and exclusions, deduplicate by work.

- `"Making the Last Iterate"`
- `"last iterate" AND (Nagaraj OR Netrapalli)`
- `"10.1137/19M128908X" "pdf" repository published version Jain`
- `"Making the Last Iterate" "SIAM J. OPTIM." Jain "1108" filetype:pdf`
- `"Making the Last Iterate of SGD" 2021 journal Jain institutional repository OR archive OR erratum`
- `"Making the Last Iterate of SGD Information Theoretically Optimal" Jain accepted full text site:edu OR site:ac.in OR site:microsoft.com`

New routes: DOI resolution, Crossref version links, OpenAlex locations, OpenAIRE and Semantic Scholar, and public publisher or institutional links up to one hop from these records or results. Check the [secondary lead](https://arxiv.org/pdf/2611.24151) for a journal or correction pointer only. Match authors, edition, DOI, venue, pagination and actual proof in the body. No retry of the old blocked PDF, access bypass, metadata-only inference or use of an unverified mirror. Keep downloads out of Git. Start the seven-minute access gate with study execution including registration; stop sooner if the routes are exhausted. Thirty minutes total including failures, CPU only and 5 GB additional scratch. One integrator. Reserve the single blind review for an eligible mathematical stall at three stagnant turns, never for access. At most one different in-scope route; park on deadlock or six stagnant turns.

## After evidence · 30 December 2026

**Blocked at the edition check.** The apparent open copy is the wrong publication. The [access receipt](siam-fixed-witness-attribution-sources.json) records both local queries, all six discovery searches, candidate URLs, response types, hashes, checks and exclusions. The last access checks finished about 1.9 minutes from registration preparation, before the seven-minute cap. No more retrieval. The remaining work is documentation and closeout.

### Comparison sheet · fixed-instance obstruction

1. **Which publication?** Crossref identifies Jain, Nagaraj and Netrapalli, *SIAM Journal on Optimization* 31(2), 1108–1130 (2021). Its sole version-of-record link is marked for similarity checking.[1] It matches the [old failed PDF request](anytime-witness-quantifier-audit-sources.json), not new access. The distinct DOI landing route returned a verification page, not article text.
2. **Which open file?** OpenAlex groups that DOI with a second `publishedVersion` at PMLR and a submitted version at arXiv. The journal location has no PDF URL; `open_access.oa_url` selects PMLR.[2] Page 1 of the linked four-page PDF gives COLT 2019, volume 99, and explicitly labels it an extended abstract pointing to arXiv:1904.12443 v2.[25] This rules out that file, not an inaccessible copy behind a different endpoint.
3. **Does a second route identify the proof?** The OpenAIRE URL fields lead back to DOI, bibliography, conference and preprint records.[4] Ou, Paudice and Wang v1 cite the paper on p. 1 and give the journal reference on p. 15, not a proof or correction in those passages.[6] Raw and layout extractions agree on the decisive identifiers in both PDFs. A visual check of p. 15 confirmed the citation after a font warning. These are transcription checks, not independent proofs.
4. **First missing line.** There is no authenticated journal statement here to align with v2 Theorem 5, let alone an Appendix B counterpart or correction. Schedule split, expectation versus almost-sure event, horizon and path dependence, rescaling into the square, conditional moments and the unbounded normalized limsup on one problem are all **unknown for the journal**. No journal branch mapping, special-schedule calculation, transfer lemma, simulation or repeat v2 analysis was run. Neither scientific pass nor scientific failure applies.

The search results are leads only. A missing index match, inaccessible page or absent correction in this search says nothing about existence or priority. Reopen only with newly accessible, authenticated journal or corrected full text for this DOI including the proof. Do not repeat the same access routes. Compare any changed branch before transferring a single locator.

## Sources

[1] https://api.crossref.org/works/10.1137/19M128908X
[2] https://api.openalex.org/works/https://doi.org/10.1137/19M128908X
[4] https://api.openaire.eu/search/publications?doi=10.1137/19M128908X
[6] https://arxiv.org/pdf/2611.24151
[25] https://proceedings.mlr.press/v99/jain19a/jain19a.pdf
