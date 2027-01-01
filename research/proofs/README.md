# From conjecture to a checked statement

Keep the informal argument readable without Lean. Do not interrupt exploration for library engineering. Use a separate named directory per frozen proposition, including key lemmas. Scope the proof to exactly the statement in the paper and cite the name in the trial and manuscript. The Square example is an installation control (nonnegativity of a square in a linearly ordered ring), not a scientific result.

For either SGD direction start at the [programme register](sgd-programme.md). Refer to stable IDs, source versions and exact proof scopes. Update dependencies and overlap there when integrating changed mathematics; a link is neither a verification upgrade nor an anonymous substitute for a needed proof.

## Maturity of a claim

Record the level explicitly, separately from the verdict. A review can pass with a level 0 conjecture. No numerical or model-generated evidence promotes a claim to a proof. A formal statement is not an informal proof; record both facts independently.

0. Conjecture only.
1. Precisely formulated: `statement` and `assumptions`, including quantifier order and parameter ranges.
2. Informally proved: supply `argument` and `independent_check`, with all dependencies accounted for.
3. Formally stated: add `formal_claim` (the directory name). The pinned proposition elaborates independently of any proposed proof.
4. Partially verified: also give `verified_lemmas` (a nonempty list of audited names) and `open_obligations`. Do not present the parent claim as proved.
5. Fully verified: the target itself has an audit. Run `make proofs` on clean inputs. Explain the correspondence in `independent_check`.
6. Publication-ready: also record `manuscript_match`, `novelty_review`, `significance` and `human_review` with locators. Assess readiness from the evidence; do not invent a human review. Submission is separate from this assessment.

## Reproducible workflow

Use Elan on PATH; this repository pins Lean with `lean-toolchain` and locks Mathlib and its dependencies in `lake-manifest.json`. In a fresh checkout run `lake exe cache get Mathlib.Algebra.Order.Ring.Basic` for the control. Fetch additional specific modules as needed, not the whole library. Do not update the lockfile during a study. Review Lean sources as executable code before running them.

1. State the conjecture in prose first. Align variables, quantifiers, measurability, probability space, norms, endpoint cases, constants and independence conditions against the paper. Compare it to the strongest prior result. Record known counterexamples and explicitly flag unanswered obligations.
2. Write only `research/proofs/Name/Statement.lean`, defining `Name.claim : Prop` with every hypothesis explicit. Use a fresh alphanumeric module name starting with a capital letter. Run `lake env python3 -m research.tools.formal freeze Name`. Check the translation, then checkpoint the statement and `freeze.json` before working on the proof. A different statement needs a fresh name and a documented reason, not an overwritten freeze.
3. Keep unfinished drafts under ignored `build/`. Once ready, write `Proof.lean` next to the statement. Import `Name.Statement`, prove `Name.result : Name.claim` and run `lake env python3 -m research.tools.formal verify Name`. The checker compiles into a new temporary directory and generates a separate module that checks the proposition and re-ascribes the proof to the frozen type. It checks transitive `#print axioms` output against propext, Classical.choice and Quot.sound only. No placeholders, declared axioms, native_decide or suppressed warnings. Do not import unrelated local code or execute untrusted tactics.
4. `make proofs` replays from source, including the axiom audits, against the configured dependencies. Checkpoint `Proof.lean` and `audit.json` together after review. `make check` is offline: it verifies receipt consistency, not proof validity. The checker trusts the pinned Lean environment, imported modules and reviewed sources, not hostile metaprograms. For publication, reproduce from a clean checkout, inspect axiom reports and have an independent reader check that the verified proposition really is the paper's claim. Record partial coverage rather than borrowing credit from a nearby result.
