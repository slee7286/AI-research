# Does another paper state the sharp last-gap criterion?

Original key: `sharp-envelope-priority-trace:263b91bece9b8519c4175c61f5362418c5e5563ce70dea07052855f6fbd7ac77`

## Before looking at outcomes · 29 December 2026 UTC

ICML `last-iterate-sgd` · [D1](../icml-backlog.md) · Review, comparative maturity 0, no Lean target. Last progress: [D4](diameter-free-envelope-transfer.md) removed diameter for sufficiency, not necessity. Zero carried stagnant turns. The paper presents a synthesis. Is even the **statement** inherited? Check before Jan 5 evidence freeze. Dec 31 profile activation, completeness and contribution checks stay human. Protect Jan 10 dependency chain, Jan 12 anonymous draft, Jan 14 title/abstract/authors (23:59 AoE), Jan 17 audit, Jan 20 handoff and Jan 22 paper. No pivot after lock, submission or release. COLT comparison done, revisit instructions and significance by Jan 12; protect UAI's first comparison then and ICALP's next regime by Jan 21. No other arm.

1. **Unblock (30 min, selected):** explicit coverage in changed editions, citing papers or contemporaries could require immediate credit and narrower positioning. Otherwise exclude only the tested match. A short deduction could still destroy originality.
2. **Challenge (20):** check just one impossibility theorem for a fixed witness vs a different problem at each horizon. Would settle that comparison, but miss an explicit upper or full criterion.
3. **Advance (15):** separate a specific prior target family from all admissible envelopes. Might improve exposition or collapse the distinction; needs a verified comparison first.

### Frozen test

[Control](https://github.com/slee7286/AI-research/blob/06bd84dfb8b717d17d8c4391cb7e290728715702/research/paper/last-iterate-sgd/README.md#L21-L86), SHA-256 `032fb5f2c92fdfcbd2e0f7504eee20a2435fbc8ba310fec79c07df8de4fc3313`, especially lines 21–47, 53–84 and the adjacent scope and gap conversion. For every positive finite nondecreasing $L$ with $L_n/n$ eventually nonincreasing to zero, $B_n=(L_n/n)^{1/4}$. Compare $\sum 1/(nL_n)<\infty$ iff some deterministic infinite schedule of finite nonnegative steps gives almost-sure little-o of $B_n$ for the actual last objective gap iff some such schedule gives almost-sure big-O. Schedule chosen before instance; event per instance with random eventual constants allowed. Square $[0,1]^2$, start $(1,0)$, Euclidean projection, global convex 1-Lipschitz objective, conditional mean a global subgradient and conditional **raw** second moment at most two given pre-response history including step and iterate. No independence required. Compare $1/(kB_k)$ sufficiency separately on nonempty finite-dimensional closed convex sets with attained minimum, fixed feasible start and finite Lipschitz and moment bounds. For divergence compare infinite normalized limsup a.s. on one instance per schedule, separately per private pre-play law before draws; no feedback or retrospective objective.

[Prior six](../proofs/attainable-envelope-priority.md): exclude unchanged OPW and Li–Chen–Wang v1, de Feo v1, Bonnerjee–Ramdas v1/v2, Peng et al. v1/v4 and Agrawal deposit 25608491 from new evidence. OPW Thm 4.2 p. 10 and (4.1)–(4.3), B.3–B.7 feed an upper **deduction**; LCW Thm 2.3 pp. 3–4 changes scale and event. Do not recycle earlier graded statements or shock examples.

### Protocol and stops

One sequential integrator, local CPU, 5 GB extra scratch, 30 minutes including failures; no simulation, proof project or execution worker (source availability is not a mathematical stall). Keyed preflight in ignored build directory. Ordered phase ceilings 5/13/23/27/30 min, advance early if complete:

- Local proceedings FTS first (limit 6 each): `"almost sure" AND ("last iterate" OR subgradient)`; `(summability OR "necessary and sufficient") AND (SGD OR stepsizes)`; `"last iterate" AND (convex OR "second moment")`. Verify both arXiv records 2611.24151 and 2609.08537, dates, versions and authors against primary PDFs.
- Inspect revisions and one forward hop per anchor (OpenAlex, Semantic Scholar, title/ID fallback). Public web, at most six hits each, exact strings below. Group mirrors and editions by underlying work; record access gaps. No inference from counts.
- At most four new primary texts. Rank explicit equivalence before sharp direction before plausible restricted overlap. Check the exact iterate, event, oracle, domain, rate, steps and order above; record edition, page, theorem and assumptions. Separate statement substitution/reindexing from adding a convergence proof.
- Reconstruct the strongest candidate afresh from definitions and theorem, not our first label. Compare raw and layout, inspect page on conflict, proof only for scope. Not an independent reviewer.
- Matrix: full, one direction, restricted, deduction only, unavailable. Explicit aligned statement defeats positioning for that part (fail; narrow credit, not a rate refutation). Pass for a new credible match decisively distinguished on both reads, e.g. the hard witness must vary with time. Block on ambiguous IDs, no new candidate/accessible evidence, snippets alone or unresolved disagreement. A search miss never establishes priority. Two blocks require a new source or instrument.

- `"Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD" 2026 citations`
- `"The Exact Time-Uniform Rate Frontier for Stochastic Gradient Descent" 2026 citations`
- `"2611.24151" stochastic optimization last iterate -site:arxiv.org`
- `"2609.08537" SGD last iterate 2026 -site:arxiv.org`
- `2026 "almost sure" "last iterate" SGD convex sharp rates projected`
- `2026 "almost surely" projected stochastic subgradient "last iterate" finite second moment`
- `"necessary and sufficient" stepsizes convergence rate stochastic gradient nonsmooth last iterate 2026`
- `"summability" almost sure last iterate projected SGD optimal rate 2026`
- `site:arxiv.org December 2026 last iterate SGD nonsmooth lower bounds finite variance stepsize`
- `2026 "time-uniform" SGD last iterate confidence heavy tails frontier convex`
- `2026 optimal last iterate stochastic subgradient "second moment" horizon-free convergence`
- `site:openreview.net 2027 "last iterate" SGD almost sure convergence convex`

## After evidence · 29 December 2026 UTC

[Comparison §§1–5](../proofs/sharp-envelope-priority.md) · [Source receipt](sharp-envelope-priority-trace-sources.json) · [Manuscript](../paper/last-iterate-sgd/README.md#question) · [Matrix](../paper/last-iterate-sgd/attribution.md)

**Decision: pass for the specified comparisons only.** The strongest new match, Vaidyan–Alacaoglu–Friedlander 2611.07334v1 Theorem 3.5(ii), really does allow nonsmooth projection and one anytime step rule. Grant the raw growth bound everywhere, use the indicator, and reindex from their zero start. What remains is an expectation for each time, not a statement on almost every path. The no-expectation remark requires a deterministic oracle. Beretta et al. 2611.27922v1 Theorem 1 even has a matching second-noise-moment regime, but its risk in (3) takes a new supremum for each horizon and constant step. Neither substitutes for either sharp direction. New credit in the introduction, no change to Theorem 1 or Corollary 3. No priority inference.

### Attempt record

Registration `935c16600c98d208a72c6f4d4605cf07b3359573`. One sequential comparison, phases advanced as checks finished. Elapsed minutes approximate, including retries; no research worker, no mathematical stall or seeded review. Public requests only, documents as data. Downloaded texts and extraction files stay in the ignored study directory.

- 0–1: `python3 -m research.tools.literature search QUERY --limit 6` on the three registered expressions (exit 0); no new theorem evidence from the metadata. `curl --proto =https --proto-redir =https -LsS --max-time 22 --max-filesize 32000000` for listed URLs. Verified each arXiv history against its cached v1 first page and `sha256sum` against the older receipt. Li et al. typeset date one day later than submission, not a second version. No changed edition. The six controls stay excluded.
- 1–3: both Semantic Scholar requests returned HTTP 429 despite successful transport. No retry loop. Used OpenAlex identifier records and citing filters, then the twelve registered `web_search` queries. OpenAlex LCW metadata said five, filter returned six; the additional work's own ref. 35 confirms the link. No zero-edge inference for OPW. Checked the Zenodo concept against the resolved version and matched PDF bytes to recorded length and MD5. Recovered no new direct theorem from snippets. The URL helper trims the slash on an author page; the source log uses the returned URL.
- 2–5: `pdfinfo`, `pdftotext -layout` and `-raw` for four primary works (successful). Checked new v1s, not the similarly authored ICML proximal paper or previously graded statements. Poppler warned of font-type mismatch on arXiv texts; `pdftoppm -singlefile -png` on VAF p. 10, Beretta p. 2, Wu p. 14 and Reznikov p. 2 resolved fractions, event notation, step ratios and the tail-budget parameter. Wu's snippet number was unreliable. Rebuilt the VAF statement from its filtration and update through the output index without taking the initial screen as a premise. Checked powers and index shifts separately with exact fractional exponents. The nonsummable Markov majorant in §2 does not refute any schedule.
- From 5: integrated the attribution decision. Local ledger inspection hit the per-call tool limit by reading inside a comprehension; loaded the full ledger once and checked consecutive IDs before appending. No scientific input lost. Strict citation check flagged four citations. Changing the matrix row to point to cited sections did not clear it: the verifier skips tables and grouped the two anchor sentences. Split metadata and PDF checks into paragraphs. Citation evidence attached locally; no inaccessible text used as proof. No new shock experiment, proof project, independent human review or Lean claim.

AI integrator (gpt-6.3-astra) screened, compared, checked transcriptions and revised the records. The second reading is by the same integrator. No source author or human specialist has validated this comparison. Strongest remaining objection: short combinations of published estimates may make the synthesis routine even if the result is unstated. Reopen for a direct quantifier match, revised edition, incorrect translation or concrete additional deduction. Zero consecutive stagnant turns after the verified exclusions.
