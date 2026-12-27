# What to automate, and where to stop

Primary-source review, 25 December 2026. These are authors’ accounts, not independent replications or estimates of conference acceptance. We compared instructions, implementation notes, research reports and the target venue’s rules. The recommendation is to automate the path from a question to a checked observation, not the decision that the observation deserves publication.

## Five practices that change this lab

**Freeze the judge.** In `program.md` (Setup, Experimentation), Andrej Karpathy gives the agent a training file to change, keeps preparation and evaluation fixed, and compares validation bits per byte under five minutes of training excluding startup and compilation.[2]
That measures progress under a particular clock and machine. In this lab, freeze the evaluator, tuning allowance and baseline revision. Track total cost separately. A best validation score after repeated adaptive trials remains exploration. Preserve rejected runs rather than resetting away their history.

**Force a genuinely different rival.** Wen, Qiu, Benton, Kirchner and Leike describe independent sandboxes, shared results, and in- and out-of-distribution evaluation in their weak-to-strong supervision work.[8]
In section 3.2 they report that undirected agents converged on a few approaches while directing search maintained more diversity in their setting.[8]
Our cheaper analogue: make one candidate challenge the entire explanation, not change a hyperparameter. Check the archive for repeated method families. For a claimed robustness gain, try an equally tuned simple baseline and an independently chosen shift before attributing it to the proposed mechanism.

**Keep alternatives visible without running all of them.** Sakana’s AI Scientist-v2 uses progressive tree search with an experiment manager and configurable parallel workers and steps.[4]
Google’s co-scientist team separates generation, reflection, ranking, evolution, proximity and meta-review, using tournaments to compare hypotheses.[5]
These are different systems, not direct evidence that multiple agents outperform one in this lab. Retain three ranked decisions with a reason each loser lost. Spend compute on one. A model ranking can select a test but cannot certify novelty or substitute for an observation.

**Audit the paper separately from the experiments.** Sakana reports that one of three generated papers met the workshop acceptance threshold, describes withdrawal before publication, and documents an incorrect LSTM citation.[3]
That is not ICLR main-track acceptance. For every claim, verify the cited passage, regenerate its table from receipts, check that the text uses the same denominator and compare with the strongest narrower explanation. Give a human the primary evidence, not just the generated draft.

**Make disclosure possible from day one.** ICML requires an AI Disclosure Statement, holds human authors responsible, excludes AI systems from authorship, and separately requires methodological detail when AI contributes to the research method.[6]
Capture model, role, outputs used, checks, mistakes, rejected suggestions, human decisions still pending and costs on every trial. If model behavior is an experimental variable, pin prompts, version, sampling settings and evaluation as part of the method, subject to data rights.

## ICML 2027: fixed constraints

All authors need OpenReview accounts; December 31, 2026 AoE is the suggested creation date, not a paper deadline.[1]
By January 14, 2027 at 23:59 AoE supply the full title, complete abstract and author list; placeholders risk removal and authors cannot subsequently be added or removed.[1]
January 22 at 23:59 AoE is the full paper deadline, including supplementary material.[1]
The [reviewer exemption is confirmed](publication.md#icml-administrative-readiness). It does not waive the standard $20 submission fee; separate waiver and discount provisions apply.[1]
Use the official LaTeX style, anonymous PDF and at most eight pages of main text; follow the author instructions’ more specific placement of the unnumbered AI disclosure before references.[7]
For code via GitHub, author instructions require an anonymous repository and a branch frozen after the deadline, with the link in a standalone text file in a submitted zip.[7]
Do not submit a link to this identified, evolving development repository. Recheck official instructions before freezing; this summary is not the entire policy.

## Sources

[1] https://icml.cc/Conferences/2027/CallForPapers
[2] https://raw.githubusercontent.com/karpathy/autoresearch/master/program.md
[3] https://sakana.ai/ai-scientist-first-publication
[4] https://raw.githubusercontent.com/SakanaAI/AI-Scientist-v2/main/README.md
[5] https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist
[6] https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors
[7] https://icml.cc/Conferences/2027/AuthorInstructions
[8] https://alignment.anthropic.com/2026/automated-w2s-researcher