# ICML 2027 decision calendar

See [primary sources and venue rules](author-practices.md). These are internal targets, not a scheduled runner. Every cycle updates the Venue row with the nearest unmet milestone and verified status. Pending author actions do not block research. The clock in `make cycle` is a reminder, not proof of submission.

|By (AoE)|Evidence required to advance|If missing|
|---|---|---|
|Dec 28|One consequential conjecture compared with the nearest theorems, including lower bounds|Narrow or change the question if subsumed|
|Dec 31|Human confirms author profiles, contributions and reviewer eligibility. Reconstruct the closest proof and isolate the missing step.|Resolve assumptions before claiming an improvement|
|Jan 5|Prove the key lemma or construct a rigorous counterexample. Identify the regime in which it matters.|Separate failure of this proof strategy from a negative result|
|Jan 10|Write the main theorem, complete dependency chain, limitations and draft abstract. Seek a competing derivation.|No invented future results; move to a later venue if core claim is not defensible|
|Jan 12|Assess readiness: complete title, named authors with consent and substantive abstract|Do not file a placeholder. Jan 14 23:59 is the official abstract cutoff|
|Jan 17|Independent line-by-line audit, dependency check and boundary cases against the frozen abstract. Re-run any supporting checks.|Narrow unsupported scope or escalate; never silently pivot|
|Jan 20|Anonymous manuscript and supplement rebuilt from pinned inputs; independent critical read, ethics, disclosures and format checks|Reserve time for fixes. Human handles submission before Jan 22 23:59|

## Promotion criteria

Apply these gates separately to each paper, whether developed in parallel or sequentially. Track each contribution, closest overlap with sibling papers, venue, deadline and abstract lock separately. A new topic never replaces the claim of a locked abstract. Do not submit overlapping versions as separate papers.

- Novelty: for each closest work, name the precise overlap, the unresolved difference, and what result would erase it. Compare information models, constants and parameter regimes, not just asymptotic notation. Check newer preprints, errata and journal versions again before claiming priority.
- Empirical: identify the target population, unit of independence and estimand. Match training data, architecture where appropriate, tuning opportunity, compute and stopping rule. Report variation across seeds separately from sample uncertainty. Use paired comparisons where justified. Include raw per-unit summaries, all attempts, exclusions and failure rates. Do not select the best seed. Plan power or precision against the minimum meaningful effect; a wide interval spanning zero is not equivalence.
- Theory: state assumptions and quantifiers, strongest existing theorem, novelty in hypotheses or conclusion, boundary examples, counterexample search and a second derivation or independent proof audit. Numerical checks are not proofs.
- Paper: link each claim in the [map](README.md) to a primary source or versioned evidence, exact regeneration command and scope. Maintain a working abstract, introduction, related work, method, results, limitations, impact, disclosures and reproducibility appendix under `research/paper/<paper-id>/` as warranted. Store sensitive drafts in ignored `private/`. New evidence must change a sentence, figure, decision or explicit open question. Red-team the strongest claim: write the rejection argument first, then answer it with evidence or narrow it.
- Human release gate: verify author accountability, conflicts, dataset licenses and consent, ethics review where needed, AI disclosure, originality, concurrent-submission rules, template, links, PDF metadata, Git history and archive anonymity. Use a clean export without this repo's history, paths, account identifiers or tracking URLs. Never upload, pay, sign, accept reviewing duties or contact organizers as part of a cycle.

If the abstract is missed or the paper is weak, retain the evidence and choose among NeurIPS, ICLR, ICML, AAAI and IJCAI by fit. Retrieve the new official call, update this calendar, the Venue row, `research/tools/publication.py` and boundary tests together. Do not carry over ICML rules or infer a deadline.
