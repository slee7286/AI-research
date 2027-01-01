# AI-research

> **All rights reserved. No human, AI or LLM use without prior written permission.**
> This public repository is not open source. Do not reuse, scrape, mine, train on or supply its contents to AI systems. See [LICENSE](LICENSE) for scope and exceptions, including rights under law and GitHub's terms. The [crawler declaration](robots.txt) does not control access on GitHub.

The 2027 goal is exactly four submission-ready papers: [adaptive step-size SGD](research/paper/adaptive-sgd/README.md) for ICML and one each for COLT, ICALP Track A and UAI. The default cycle makes one decision. A [team cycle](research/team.md) runs one independent researcher per active project, including [projects without venues](research/unassigned/README.md). New studies stop on evidence or stagnation rather than a fixed time or token allocation. Start with the [paper portfolio](research/README.md#paper-portfolio), [next question](research/next.md) and [four-venue calendar](research/publication.md).

Focus on theoretical machine learning, optimization and statistical learning theory. Seek a useful theorem, separation, impossibility result or counterexample with a checkable proof. No training infrastructure required.

[One SGD programme](research/proofs/sgd-programme.md) has two independently tested directions. Adaptive SGD owns ICML; [last-iterate SGD](research/unassigned/last-iterate-sgd.md) remains active without a venue. Read the [L0–L8 roadmap](research/proofs/sgd-programme.md#ascending-roadmap) before either plan and update it at each SGD closeout. Secure the baseline first, then prioritize a self-contained separation. Reuse the mathematics in both directions, not the grade or novelty claim. The [ICML backlog](research/icml-backlog.md) supplies the next eligible ICML question, not a replacement for the frozen decision. Review it every cycle and [record progress or deferral before grading](research/agent-lab.md#icml-backlog-at-closeout).

## Owner's workflow

Run `make prompt` here and paste its output into the agent. `make cycle` inspects state only; it does not launch an agent. The owner's agent has standing authority to run and recover the research workflow, including verified commits and pushes. No renewal is needed after an interruption. Read the [operating procedure](research/agent-lab.md) before first use.

For the [literature workflow](research/literature.md), run `python3 -m research.tools.literature build` once on each machine, then `python3 -m research.tools.literature search 'stability AND generalization'`. The local index is not a novelty check. Use the [proof record](research/examples/trial.md) to distinguish a conjecture from a result.

- `make status`, `make check`, `make preflight`: conference reminder, offline integrity and tests, then proposal identity. No model calls. Requires Linux, Python 3.11+, Make and Git.
- `make goal`: print a scoped alternative for a reviewed foreground study. Never use a repeating goal to continue into the successor.
- `make plan`: final grades only. Runs the [independent planning committee](research/planning.md) through the authenticated Hermes CLI and web search. Review the staged decision, search leads and dissent. Recoverable failures get targeted retries; there is no daily planning quota.
- `make finish`: publish the validated decision without another model call. Requires a writable main tracking origin/main. Neither command is a readiness check.

The [author research](research/author-practices.md) explains why the loop freezes evaluation, deliberately looks for contrary evidence and requires a separate publication review. Follow the [trial template](research/examples/trial.md) and preserve [negative results](research/experiments/README.md). No topic has been selected by the infrastructure itself.

### Autonomous team cycle

`make team-roster` shows the configured researchers without starting anything. The current [roster](research/team.json) has seven projects: the four conference manuscripts, reward-blind exploration in reinforcement learning, memory for anytime inference and nonadaptive last-iterate SGD. All seven follow the same research cycle. To change team size, change `active` at a fresh boundary. Add a public topic and dossier for a new project following [Configure the team](research/team.md#configure-the-team). No worker count is hard-coded. This does not add submissions or planner roles.

In **one existing Hermes session**, paste the output of `make team-prompt`. Or, from a shell, run **`make team-auto`** once to start the integrator. Do not do both. `make team-cycle` is a read-only intake check. Use a reviewed, committed setup on `main` in sync with `origin/main` and an authenticated Hermes CLI.

The [integrator](research/team.md) recovers unfinished work first. On fresh intake it registers one distinct decision per active ID, starts the researchers concurrently, independently checks the findings and updates each manuscript or dossier or explains why not. It grades separately, reviews the planning committee, commits, pushes and verifies against the live remote. There is one shared archive and one active next proposal, with other follow-ups recorded per project. None is started. This is a real research and publication command, not a preview.

### Candidate-only team workbench

For parallel research and drafting, use these commands in a terminal at the project root. This is **not multiple copies of the autonomous cycle**. The frozen study stays reserved, and only the integrator can change the canonical papers, grade or publish through the normal workflow.

| Command | Effect |
| --- | --- |
| `make parallel` | Preview the active project assignments without calling a model. |
| `make parallel-run` | Start concurrent foreground Hermes sessions, one per active project. Keep the terminal open. |
| `make parallel-status` | Show each project's status and the local results directory, including while other sessions are working. |
| `make parallel-review` | Validate the complete round and print a read-only prompt to paste into a fresh integrator session. It does not call a model or accept edits. |

Run only at **TRIAGE**, before registration. Finish recovery first. The launcher checks the lab, tracked research inputs and live origin, then holds the checkpoint lock. Use an authenticated Hermes CLI with `openai-codex` access. Each session requests the lab's full model with xhigh reasoning and no turn or elapsed-time cap. Use local CPU. Stop the route after three stagnant turns and request a council redirection at planning; park by six. All researchers consume provider quota; a rate limit can leave a partial round.

Each agent gets a separate copy of its manuscript or dossier, shared evidence and the local literature index if present, without the project's Git remote or private directory. Use trusted sessions only: separate working directories are not OS sandboxes. Both SGD researchers also receive both directions’ committed texts and must read the shared map before planning. Agents must read their assigned material, record the test and falsifier before calculations, then provide evidence, a separate check, limitations and proposed manuscript text or a reason not to change it. A `candidate` is **not a verified result**. Independently reconstruct the argument, check the sources and compare prior negatives before using it. Keep the normal registration, review and publication gates.

Find `work/out/plan.md` and `work/out/report.md` under `build/parallel/<plan digest>/<project>/`. Keep raw `events.jsonl`, `diagnostic.log` and `receipt.json` local. Review before advancing the study. A failed or interrupted session does not discard the others; no receipt means completion is unknown. Inspect the saved evidence rather than relaunching. The launcher reserves one round per frozen plan and will not reroll it.

## Engineering checks

Run `make test-fast` for local unit and simulated planner tests, `make test` for
all regressions, and `make check` for offline research integrity plus regressions.
See [architecture and development](research/architecture.md) for `make typecheck`,
`make quality`, benchmarks and opt-in diagnostics. These are not research runs.
Planner concurrency is [separately configurable](research/planning.md#bounded-advisory-planning)
and defaults to one; it does not set the number of researchers.

## Lean 4 and Mathlib

See [formal verification](research/proofs/README.md) for the pinned setup and maturity ladder. `make check` validates receipts offline; `make proofs` actually compiles the statements and proofs in fresh directories and checks their axioms. An elaborated statement alone is not a proof. Run live replay before relying on any formal result.

## Provenance

Adapted from the owner's hutter-prize lab: keyed study lifecycle, Git checkpointing, dispatch limits, search-event validation, compact handoff, recovery and isolated tests. Compression examples remain only as legacy test fixtures. No prize assets, experimental results, corpora, model weights, Git history or running jobs were imported. Conference dates are reminders, not submission automation. Scientific judgments, resource limits, release permissions and anonymous exports still require review.
