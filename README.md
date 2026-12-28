# AI-research

> **All rights reserved. No human, AI or LLM use without prior written permission.**
> This public repository is not open source. Do not reuse, scrape, mine, train on or supply its contents to AI systems. See [LICENSE](LICENSE) for scope and exceptions, including rights under law and GitHub's terms. The [crawler declaration](robots.txt) does not control access on GitHub.

The 2027 goal is exactly four submission-ready papers: the current ICML paper and one each for COLT, ICALP Track A and UAI. One decision per cycle. Interleave or parallelize tracks under the same budget. Additional topics must contribute to one of these papers, never a fifth. Start with the [paper portfolio](research/README.md#paper-portfolio), [next question](research/next.md) and [four-venue calendar](research/publication.md).

Focus on theoretical machine learning, optimization and statistical learning theory. Seek a useful theorem, separation, impossibility result or counterexample with a checkable proof. No training infrastructure required.

The [ICML research backlog](research/icml-backlog.md) tracks nine directions for the same last-iterate SGD manuscript. It supplies the next eligible ICML question, not a replacement for the frozen decision. Review it every cycle and [record progress or deferral before grading](research/agent-lab.md#icml-backlog-at-closeout).

## Owner's workflow

Run `make prompt` here and paste its output into the agent. `make cycle` inspects state only; it does not launch an agent. The owner's agent has standing authority to run and recover the research workflow, including verified commits and pushes. No renewal is needed after an interruption. Read the [operating procedure](research/agent-lab.md) before first use.

For the [literature workflow](research/literature.md), run `python3 -m research.tools.literature build` once on each machine, then `python3 -m research.tools.literature search 'stability AND generalization'`. The local index is not a novelty check. Use the [proof record](research/examples/trial.md) to distinguish a conjecture from a result.

- `make status`, `make check`, `make preflight`: conference reminder, offline integrity and tests, then proposal identity. No model calls. Requires Linux, Python 3.11+, Make and Git.
- `make goal`: print a scoped alternative for a reviewed foreground study. Never use a repeating goal to continue into the successor.
- `make plan`: final grades only. Runs the [independent planning committee](research/planning.md) through the authenticated Hermes CLI and web search. Review the staged decision, search leads and dissent. Recoverable failures get targeted retries; there is no daily planning quota.
- `make finish`: publish the validated decision without another model call. Requires a writable main tracking origin/main. Neither command is a readiness check.

The [author research](research/author-practices.md) explains why the loop freezes evaluation, deliberately looks for contrary evidence and requires a separate publication review. Follow the [trial template](research/examples/trial.md) and preserve [negative results](research/experiments/README.md). No topic has been selected by the infrastructure itself.

## Lean 4 and Mathlib

See [formal verification](research/proofs/README.md) for the pinned setup and maturity ladder. `make check` validates receipts offline; `make proofs` actually compiles the statements and proofs in fresh directories and checks their axioms. An elaborated statement alone is not a proof. Run live replay before relying on any formal result.

## Provenance

Adapted from the owner's hutter-prize lab: keyed study lifecycle, Git checkpointing, dispatch limits, search-event validation, compact handoff, recovery and isolated tests. Compression examples remain only as legacy test fixtures. No prize assets, experimental results, corpora, model weights, Git history or running jobs were imported. Conference dates are reminders, not submission automation. Scientific judgments, resource limits, release permissions and anonymous exports still require review.
