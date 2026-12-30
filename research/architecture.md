# Engineering notes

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
