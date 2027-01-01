# Research system architecture

The authoritative state is the Git-tracked plan, experiments, archive, papers and
proof records. The local journal, pending handoff and Git push marker are recovery
inputs: **do not clean them**. Only derived data such as the SQLite literature
index, mypy cache and diagnostics can be rebuilt or discarded. A green software
check is neither a proof replay nor an originality assessment.

## Development from the repository root

Linux, Python 3.11+, Git, Make and SQLite FTS5 (for literature) suffice for
`make check`. No account, network, provider SDK, Lake or mypy is required.
The development-only checker used here was mypy 2.5.0:

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install mypy==2.5.0
make test-fast
make test
make typecheck
make quality
make benchmark
python3 -m research.tools.development benchmark --profile --simulate --suite-cost
```

`test-fast` runs deterministic unit, fixture and coordinator suites, excluding
real Git workflows. `test` discovers every unittest. `check` retains the status,
archive, formal receipt and full regression gates. `quality` adds strict mypy on
both implementation and tests; `MYPY=/absolute/path/to/mypy make typecheck`
selects another isolated install. `mypy.ini` is development configuration, not
an allowed study checkpoint path. Integrate engineering changes by ordinary
review, not by expanding the publication allowlist. Keep optional experimental
packages in a separate, study-specific environment with recorded versions and
seeds. Never import them from orchestration or require them in offline checks.

## Ownership and dependency direction

- `common` owns invariants, byte hashes, path checks and durable file operations.
  `models` defines typed wire projections, identities and serialization boundaries.
  `gitops` runs literal-path Git commands. `metrics` accepts fixed numeric labels.
- `publication` owns conference policy and evidence fields; `formal` checks
  frozen receipts or invokes the pinned Lean toolchain for explicit replay.
  `literature` builds and queries a disposable FTS5 index, not an evidence store.
- `roster` validates the [team configuration](team.json), safe project IDs, input paths
  and versioned trial markers. Conference slots remain in `publication`.
  The committed `icml` assignment travels with the worker manifest and evidence.
  Absence in a pre-transfer roster means the original calendar, not today's ID.
  Replay uses the registered assignment for material paths, briefs and the Director.
  The old `paper/last-iterate-sgd/` directory is a frozen citation archive, not
  a fifth manuscript. Its contents cannot satisfy a new dossier read or edit.

- `sgd` defines the [shared map](proofs/sgd-programme.md) and paired inputs, not
  extra roles. For new SGD researchers `parallel` checks both dossiers and manuscript
  entry points, records the map blob as `sgd_programme` and checks out a private
  index from the source revision. `evidence` verifies this binding against the
  registration tree and replays the successful pre-plan map read alongside the
  original own-material check. Revisions predating module and map retain their
  exact briefs. The roster, arm IDs, archive schema and support bindings do not
  change. `render` gates Director-only transfer guidance on the bound overview
  heading and selection; no current filesystem reads during packet rendering.
- `portfolio` owns eligibility checks, stagnation, deadlocks,
  reopening and backlog consistency. `validation` checks findings, per-project
  composition, decision versions and proposals. `render` deterministically
  parses context and produces bounded packets, successors and index entries.
- `planning` owns reservations, terminal receipts, retry timing and advisory
  concurrency. `next_search` runs isolated CLI sessions and checks observed tool
  events. `committee` owns public briefs, the lens, report schemas and Director
  assembly. See [planning](planning.md) for configuration and recovery.
- `evidence` checks worker streams, trial registration and evidence bindings
  without launching anything. `history` reconstructs the indexed chain and
  verifies original and successor identities. Neither imports a launcher.
- `checkpoint` owns candidate-tree validation, commits, outgoing markers and
  remote confirmation. `handoff` owns the locked transition, staging and CLI;
  compatibility exports retain the old call sites. `study` is the read-only
  lifecycle interface. `dispatch`, `parallel` and `team` run coordinated study work,
  not advisory calls. `development` is an offline client of these layers.

Imports point to the lower-level capability, never back to its caller. The graph
regression includes local imports. Keep I/O out of deterministic transformations.

## Execution teams

[Team mode](team.md) and the candidate-only workbench use the same roster and process launcher. The configured nonempty `active` list selects independent projects. It is neither a count of conference slots nor the number of advisers. Dispatch creates one isolated checkout and client per ID, with concurrent waiters and durable per-project receipts. Capacity is bounded by the host and provider; partial failures never justify a second launch.

For `research-team:v1`, bind the registration commit's selected public briefs and exact arm IDs to the manifest. Validate input, assignment, source, receipt, review and grade sets against the same registration. `team.evidence.projects` retains the snapshot for offline replay. Only the selected focus brief goes to the four advisers. The Director sees all graded outcomes. Existing `four-paper:v1` trials keep their fixed IDs, grade field, directories and original brief bytes. A different current roster cannot change the meaning of an old trial. The prelaunch amendment is historical, not a template for new registrations.

## Identity, transitions and interruption boundaries

1. A key is the unique study marker plus SHA-256 of **original plan bytes**.
   Read-only `make cycle` in the operating checkout diagnoses recovery before
   fresh work. Keyed preflight intentionally repeats the chain and plan checks.
   Registration and the verified remote baseline precede measurements.
2. The integrator submits one grade. Under the lab lock, validate the trial,
   portfolio, evidence, context and existing archive. Never overwrite a grade.
   The planner binds result, plan, context, sources and applicable backlog hashes.
   It journals before invoking, then binds each terminal receipt to that exact
   reservation. Jobs, retry timing and completion order do not change role order.
3. Local seal → pending link → explicit review → archive directory → index →
   successor. Preserve the first sealed timestamp and exact bytes, including
   after a lost link. Recheck grade, plan and index at publication boundaries.
   A failure after rollover is a checkpoint problem, not a reason to replan.
4. The separate Git lock protects branch, upstream, candidate and push checks.
   The pending marker contains only the verified outgoing commit ID. If a push
   loses confirmation, compare the remote before a retry. An interruption after
   commit but **before** a marker may leave a local lead: stop for manual tree,
   parent, index and remote reconciliation. Never infer permission to push an
   arbitrary local commit. See [entry and recovery](agent-lab.md#entry-and-recovery).

Legacy decisions lacking a routing version retain their historical validation;
integer 1 adds routed rankings and queries, 2 requires the isolated committee.
Unknown versions, duplicate JSON keys and malformed bindings fail closed. Legacy
pre-journal markers record consumption, not success. Archive JSON uses insertion
order, two-space indentation and a final newline. Canonical planner bytes are
sorted and compact; disk receipts add one newline. Formal snapshots use their
own sorted indented encoding. Reuse original bytes, not a parse-and-dump copy.
Do not retrofit fields or regenerate a tracked artifact to fit a new reader.

## Extension and diagnosis

- New validation rule: add a failing malformed fixture and a valid legacy case,
  put the rule in its owning module, and exercise both fresh acceptance and
  archive replay. New wire meanings need an explicit version and legacy reader.
- New planning role: review disclosure, session limits, eligibility and schema
  first. Version the committee if its roster changes. Keep the old roster for
  replay; update the role type, prompts, validation, ordering, metrics and tests
  together. Never increase the concurrency cap implicitly or give advice a vote.
- New tool: add an import-safe module with a typed function, a small argparse
  boundary, allowlisted inputs and fixture tests. Use the existing transaction
  owner for writes. Test mutation in a temporary repo with a local bare origin;
  never point a test at the active lab, external search or a live model.
- `AI_RESEARCH_METRICS=1 make status` writes numeric samples to ignored
  `build/metrics/`, not dispatch. Counts and seconds overlap for nested operations.
  Planner external time includes CLI startup, transport and parsing, not just
  network latency; queue time includes earlier waves and backoff. Git counts
  exclude nested Git processes. No queries, paths, prompts, tokens or results
  are logged. `--profile` prints local function costs; `--simulate` uses four
  artificial 50 ms calls with fresh journals; `--suite-cost` times the full
  offline suite including parent Git and fsync calls. No OS cache is flushed.

## Baseline before refactoring

At `cda6d0f` the live checkout was on main, at TRIAGE with an existing integrator
running and unrelated untracked work. No pending grade, publication or staged decision
was visible at intake. Measurements use a separate worktree of that commit; no
provider or remote is involved. Python 3.14.9, Linux, local disk, 61 archive entries.
`make check` passed (153/153, 21.634 s wall). Strict mypy 2.5.0 targeting 3.11:
1,134 diagnostics across 14 implementation files. No non-stdlib runtime imports.
3,225 physical implementation lines (research/tools), 2,803 test lines (9 files),
0/158 implementation functions fully annotated. Handoff was 707 lines; `advance`
spanned 122. A separate instrumented unittest discovery took 21.282 s median
of three, with 6,399 parent Python Git invocations (12.449 s cumulative median).
Git inside child processes is excluded. First call / median of seven subsequent
calls in one interpreter (ms, OS cache not flushed): full `handoff.check`
35.621 / 32.519, `study.preflight` 63.810 / 63.950, local FTS5 query
`stability AND generalization` limit 5 0.828 / 0.557. An audit hook counted
396 research file opens (190 distinct) and 252 JSON decodes in preflight.

High-risk seams: closeout mixed validation, Markdown, filesystem publication and
Git, with reverse imports from four-arm checks and checkpoint operations. The
planner indexed attempts by terminal history and consulted only the latest
outcome for throttling. The lab lock covers grade to decision; a separate Git
lock protects registration, candidate checks, push markers and verified pushes.
The ordering of grade, local seal, pending link, archive, index and replacement
is a recovery protocol, not a series of interchangeable writes. Repeated
preflight reads intentionally straddle a mutable boundary. Target duplicate Git
calls and immutable work within a pass, not these checks.

## Engineering result on the same 61-decision snapshot

At `55a65e3`, the same physical-line and AST measurements found 4,255 lines in
23 implementation modules and 3,478 in 22 test files. The largest module was
`handoff` (384 lines); the longest function was `dispatch.dispatch` (75 lines).
All 217 implementation and 253 test functions had argument and return annotations
(excluding implicit receivers). Strict mypy found no errors in either tree.
Open JSON extensions still require runtime checks; annotations do not certify data.

| Operation | Baseline | Refactor |
| --- | ---: | ---: |
| Full discovery, median of three | 153 tests, 21.282 s | 190 tests, 23.524 s |
| Parent Git calls, cumulative time | 6,399, 12.449 s | 5,256, 11.099 s |
| Fast tests, median of three | no target | 66 tests, 2.213 s |
| Archive, first / warm median (ms) | 35.621 / 32.519 | 33.425 / 31.397 |
| Preflight, first / warm median (ms) | 63.810 / 63.950 | 62.845 / 63.043 |
| Local FTS5, first / warm median (ms) | 0.828 / 0.557 | 0.891 / 0.747 |

These are local observations, not cold-cache or provider benchmarks. A separate
101-pair alternating FTS5 check on the same index returned identical rows and
warm medians of 0.688 and 0.693 ms. Preflight opens and JSON decodes were
unchanged. Batching compatible Git reads cut calls by 17.9% without caching
across transactions. The expanded suite took 2.242 s longer; it exercises 37
more cases and real durability barriers. A separate `--suite-cost` run counted
2,184 parent fsync calls taking 4.150 s. Do not remove these for test speed.

Four **simulated** 50 ms calls including fresh journal I/O, excluding the Director,
took 233.727, 126.027 and 71.475 ms at one, two and four jobs respectively
(warm medians of seven). The wave barrier deliberately waits for slower calls
before further launches. Provider latency, throughput and throttling were not
measured. In a separate disposable export, replay also matched all 62 successor
plans from `4631a98` byte for byte; that later history was not used for timings.
