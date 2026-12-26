"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import handoff

if __package__:
    from .test_checkpoint import git, repository
else:
    from test_checkpoint import git, repository


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.lab = Path(tmp.name).resolve() / "research"
        self.studies = self.lab / "experiments"
        self.archive = self.studies / "archive"
        self.archive.mkdir(parents=True)
        (self.archive / "README.md").write_text("# History\n\n")
        (self.studies / "README.md").write_text("Rejected: midpoint tables.")
        (self.lab / "README.md").write_text("Budget for the pair, not a score.")
        self.plan = self.lab / "next.md"
        self.plan.write_bytes(b"# Compare bytes\r\n\r\n<!-- study: control -->\r\n")
        self.original = self.plan.read_bytes()
        self.result: dict = {
            "plan_sha256": hashlib.sha256(self.original).hexdigest(),
            "verdict": "reject",
            "finding": "The control diverged before the last byte.",
            "offset": 17,
        }
        self.proposal: dict = {
            "study": "trace-state",
            "ranked": [
                {"title": "Diagnose the first divergence",
                 "why": "Unblock: Does state drift precede byte 17? A cheap trace tests the matching prefix."},
                {"title": "Reproduce the input",
                 "why": "Challenge: Is the source wrong? A fresh read is cheap but the inputs already match."},
                {"title": "Test fixed weights",
                 "why": "Advance: Do updates cause the divergence? A rebuild needs a working control."},
            ],
            "lead": "https://example.org/encoder",
            "relevance": "Check the initialization order against the pinned source.",
            "control": "Unmodified encoder and decoder.",
            "test": "Record both states immediately before byte 17.",
            "budget": 5,
            "pass": "A first differing state is isolated.",
            "fail": "Identical states exclude this boundary.",
            "stop": "Missing inputs or timeout block interpretation.",
        }
        self.search = Mock(
            return_value={
                "proposal": self.proposal,
                "queries": [
                    {"query": "encoder state drift", "urls": [self.proposal["lead"]]},
                    {"query": "decoder initialization", "urls": [self.proposal["lead"]]},
                ],
                "usage": None,
            }
        )
        self.receipt = self.studies / "control-result.json"

    def test_backlog_routes_only_the_reviewed_question_and_travels_with_closeout(self):
        from research.tools import study

        backlog = self.lab / "icml-backlog.md"
        question = "D1: Is the combined bound inherited?"
        start = f"Next ICML: {question}\n" + ''.join(f"## D{i} Topic\n" for i in range(1, 10))
        backlog.write_text(start + "Private-to-planner notes\n## Cycle log\n")
        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0},
                     next_papers={"last-iterate-sgd": question, "colt": "What control?"})
        with patch.object(handoff, "ROOT", self.lab.parent):
            self.assertIn("research/icml-backlog.md", study.cycle(self.lab))
            with self.assertRaisesRegex(ValueError, "cycle log"):
                handoff.complete(grade, lab=self.lab, search=self.search)
            backlog.write_text(backlog.read_text() + "- [control](experiments/control.md) — D1: audited the first step.\n")
            with self.assertRaisesRegex(ValueError, "Next ICML"):
                handoff.complete(grade | {"next_papers": {"last-iterate-sgd": "Unrelated?"}},
                                 lab=self.lab, search=self.search)
            self.search.assert_not_called()
            self.assertFalse(self.receipt.exists())
            self.assertFalse((self.lab.parent / "build/dispatch").exists())
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_called_once()
        packet = self.search.call_args.args[0]
        self.assertIn(question, packet)
        self.assertNotIn("Private-to-planner", packet)
        self.assertIn(question, self.plan.read_text())
        self.assertEqual(git(self.lab.parent, "show", "origin/main:research/icml-backlog.md"),
                         backlog.read_text().rstrip())

    def test_production_backlog_only_appends_the_current_cycle_to_committed_log(self):
        backlog = self.lab / "icml-backlog.md"
        notes = "Next ICML: hold\n" + ''.join(f"## D{i} Topic\n" for i in range(1, 10))
        notes += "## Cycle log\nOne entry per study.\n\n- Baseline: initial review.\n"
        first = "- [first](experiments/first.md) — D1: prior result.\n"
        second = "- [second](experiments/second.md) — deferred: COLT only.\n"
        current = "- [control](experiments/control.md) — D1: audited the control.\n"
        unknown = "- [other](experiments/other.md) — D1: unreviewed.\n"
        backlog.write_text(notes + first + second)
        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers={"colt": "Next?"})
        notes = notes.replace("D1 Topic", "D1 Updated audit")
        with patch.object(handoff, "ROOT", self.lab.parent):
            for invalid in (second + current, first + first + second + current,
                            first.replace("prior", "changed") + second + current, second + first + current,
                            first + unknown + second + current, first + current + second):
                backlog.write_text(notes + invalid)
                with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "cycle log"):
                    handoff.complete(grade, lab=self.lab, search=self.search)
                self.search.assert_not_called()
                self.assertFalse(self.receipt.exists())
                self.assertFalse((self.lab.parent / "build/dispatch").exists())
            backlog.write_text(notes + first + second + current)
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_called_once()

    def test_backlog_records_frozen_direction_not_new_question(self):
        plan = self.original + (b"**Papers:** last-iterate-sgd\n\n"
                                b"- last-iterate-sgd: D1: Is the proof valid?\n\n## One bounded goal\n")
        self.plan.write_bytes(plan)
        question = "D2: Does the tail estimate hold?"
        grade = dict(self.result, plan_sha256=handoff.sha(plan), stalled_turns={"last-iterate-sgd": 0},
                     next_papers={"last-iterate-sgd": question})
        backlog = self.lab / "icml-backlog.md"
        notes = f"Next ICML: {question}\n" + ''.join(f"## D{i} Topic\n" for i in range(1, 10))
        notes += "## Cycle log\n- [control](experiments/control.md) — D1: audited the first step.\n"
        backlog.write_text(notes.replace("— D1:", "— D2:"))
        with self.assertRaisesRegex(ValueError, "cycle log"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        backlog.write_text(notes.replace(question, "hold"))
        with self.assertRaisesRegex(ValueError, "Next ICML"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())
        backlog.write_text(notes)
        handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_called_once()
        self.assertIn(question, self.plan.read_text())

    def test_backlog_deferral_survives_interrupted_publication_without_replanning(self):
        from research.tools import checkpoint, study

        self.original += b"**Papers:** colt\n"
        self.plan.write_bytes(self.original)
        self.result.update(plan_sha256=handoff.sha(self.original),
                           stalled_turns={"colt": 0}, next_papers={"colt": "Can we adapt?"})
        self.legacy_lab()
        backlog = self.lab / "icml-backlog.md"
        notes = "Next ICML: D1: Is the argument new?\n" + ''.join(f"## D{i} Topic\n" for i in range(1, 10))
        notes += "## Cycle log\nOne entry per study.\n- Baseline: initial review.\n"
        row = "- [control](experiments/control.md) — deferred: COLT only.\n"
        notes += row
        with patch.object(handoff, "ROOT", self.lab.parent):
            for invalid in (None, notes.replace("D9 Topic", "D8 Topic"), notes.replace("deferred:", "D1:"),
                            notes.replace("control.md", "other-control.md"), notes + row,
                            notes + row.replace("control", "unknown")):
                if invalid is not None:
                    backlog.write_text(invalid)
                with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "backlog|cycle log"):
                    handoff.complete(self.result, lab=self.lab, search=self.search)
            self.search.assert_not_called()
            backlog.write_text(notes)
            token = study.active(lab=self.lab)
            self.interrupt_archive_rename()
            self.assertNotIn("Is the argument new?", self.search.call_args.args[0])
            backlog.write_text(notes + "post-grade edit\n")
            with self.assertRaisesRegex(ValueError, "inputs changed"):
                handoff.complete(lab=self.lab, search=self.search)
            backlog.write_text(notes)
            with patch.object(checkpoint, "check_candidate", side_effect=ValueError("interrupt")), \
                    self.assertRaisesRegex(ValueError, "checkpoint close"):
                handoff.complete(lab=self.lab, search=self.search)
            backlog.write_text(notes + "post-rollover edit\n")
            with self.assertRaisesRegex(ValueError, "backlog changed"):
                checkpoint.close(token, lab=self.lab)
            backlog.write_text(notes)
            checkpoint.close(token, lab=self.lab)
            self.assertIn("trace-state", study.verify(token, lab=self.lab))
        self.search.assert_called_once()

    def test_deadlock_rotates_to_parallel_papers_and_preserves_one_key(self):
        from research.tools import study

        self.git_lab()
        original = study.active(lab=self.lab)
        grade = dict(self.result, verdict="park", stalled_turns={"rates": 6},
                     deadlocks={"rates": "A uniform bound on the tail."},
                     next_papers={"stability": "Is removal stable?", "noise": "Is variance necessary?"})
        handoff.complete(grade, lab=self.lab, search=self.search)
        packet = self.search.call_args.args[0]
        for text in ("DEADLOCK: rates", "stability: Is removal stable?", "noise: Is variance necessary?"):
            self.assertIn(text, packet)
        self.assertIn("park", study.verify(original, lab=self.lab))
        self.assertIn("**Papers:** stability, noise", self.plan.read_text())
        status = study.cycle(self.lab)
        self.assertIn("stability, noise", status)
        self.assertIn("3 stagnant turns", status)
        self.assertIn("6", status)
        self.assertIn("deadlock", study.goal(self.lab))
        self.assertFalse((self.studies / "trace-state.md").exists())
        self.search.assert_called_once()

    def test_stalled_or_malformed_routes_stop_before_receipt_or_search(self):
        grade = dict(self.result, stalled_turns={"rates": 6}, deadlocks={"rates": "A sharper lemma."},
                     next_papers={"noise": "Is variance necessary?"})
        with self.assertRaisesRegex(ValueError, "stalled_turns"):
            handoff.validate_result(self.result, self.original, require_portfolio=True)
        for change in ({"deadlocks": {}}, {"deadlocks": {"rates": " "}},
                       {"deadlocks": {"unknown": "New source."}}, {"stalled_turns": {"rates": True}},
                       {"stalled_turns": {"rates": -1}}, {"stalled_turns": {}},
                       {"next_papers": {}}, {"next_papers": {"bad\n/goal": "Question?"}},
                       {"next_papers": {"noise": "é" * 161}},
                       {"next_papers": {"rates": "Try again?", "noise": "Unrelated arm?"}},
                       {"reopened": {"rates": "Another attempt."}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                handoff.complete(grade | change, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())

    def test_cycle_carries_stagnation_across_interleaved_papers(self):
        from research.tools import study

        self.git_lab()
        grade = dict(self.result, stalled_turns={"rates": 4}, next_papers={"noise": "Is noise bounded?"})
        handoff.complete(grade, lab=self.lab, search=self.search)
        self.assertNotIn("rates: 4", study.cycle(self.lab))
        self.proposal["study"] = "new-route"
        grade = dict(self.result, plan_sha256=handoff.sha(self.plan.read_bytes()),
                     stalled_turns={"noise": 1}, next_papers={"rates": "Does a different bound help?"})
        handoff.complete(grade, lab=self.lab, search=self.search)
        self.assertIn("rates: 4", self.search.call_args.args[0])
        _, _, prior = handoff.history(self.lab, "trace-state", resuming=True)
        self.assertEqual(prior, {"rates": 4})  # Replay must not see its own noise grade.
        status = study.cycle(self.lab)
        self.assertIn("rates: 4", status)
        self.assertNotIn("noise: 1", status)

    def test_early_deadlock_keeps_good_arm_and_requires_evidence_to_return(self):
        grade = dict(self.result, stalled_turns={"rates": 1, "noise": 0},
                     deadlocks={"rates": "New proof of the missing lemma."},
                     next_papers={"noise": "Is variance necessary?"})
        handoff.complete(grade, lab=self.lab, search=self.search)
        self.proposal["study"] = "return-to-rates"
        retry = dict(self.result, plan_sha256=handoff.sha(self.plan.read_bytes()),
                     stalled_turns={"noise": 0}, next_papers={"rates": "Does the lemma apply?"})
        for change in ({}, {"reopened": {"rates": ""}},
                       {"stalled_turns": {"other": 0}, "reopened": {"rates": "Lemma 1."}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                handoff.complete(retry | change, lab=self.lab, search=self.search)
        with self.assertRaises(ValueError):
            handoff.complete(dict(self.result, plan_sha256=retry["plan_sha256"]),
                             lab=self.lab, search=self.search)
        self.search.assert_called_once()
        retry["reopened"] = {"rates": "Independent proof, Lemma 1 in the trial."}
        handoff.complete(retry, lab=self.lab, search=self.search)
        self.assertIn("Independent proof", self.search.call_args.args[0])
        self.assertNotIn("rates: 1", self.search.call_args.args[0])
        self.assertEqual(handoff.check(self.lab), "return-to-rates")

    def test_grade_searches_and_publishes_one_successor(self):
        handoff.complete(self.result, lab=self.lab, search=self.search)
        self.search.assert_called_once()
        context = self.search.call_args.args[0]
        self.assertIn(self.result["finding"], context)
        self.assertIn("Rejected: midpoint", context)
        self.assertIn("Compare bytes", context)
        self.assertEqual((self.archive / "control/next.md").read_bytes(), self.original)
        self.assertEqual(json.loads(self.receipt.read_text()), self.result)
        index = (self.archive / "README.md").read_text()
        for link in (
            "control/next.md",
            "control/decision.json",
            "../control-result.json",
        ):
            self.assertIn(f"]({link})", index)
        new = self.plan.read_text()
        self.assertIn("<!-- study: trace-state -->", new)
        self.assertIn("5 min total, local only, 5 GB scratch", new)
        self.assertIn("Use the registered resource limits", new)
        self.assertNotIn("approval", new)
        for field in ("control", "test", "pass", "fail", "stop", "lead"):
            self.assertIn(self.proposal[field], new)
        self.assertIn(self.result["finding"], new)
        for choice in self.proposal["ranked"]:
            self.assertIn(choice["why"], new)
        _, saved = handoff.read_archive(self.archive / "control")
        self.assertEqual(saved["routing_version"], 1)
        handoff.check(self.lab)

    def test_router_covers_eight_actions_and_any_role_can_win(self):
        from research.tools import next_search

        decision = self.search.return_value | {"routing_version": 1}
        choices = self.proposal["ranked"]
        for verb in ("Benchmark", "Bound", "Diagnose", "Instrument", "Review", "Derive", "Reproduce", "Test"):
            choices.append(choices.pop(0))
            choices[0]["title"] = verb + " a new issue " + verb
            with self.subTest(verb=verb):
                self.assertIn(verb.lower(), next_search.PROMPT.lower())
                self.assertEqual(handoff.validate_decision(decision), "trace-state")

    def test_legacy_rankings_are_readable_but_cannot_be_published_anew(self):
        for candidate in self.proposal["ranked"]:
            candidate["why"] = "Legacy rationale."
        self.assertEqual(handoff.validate_decision(self.search.return_value), "trace-state")
        with self.assertRaisesRegex(ValueError, "role"):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertFalse((self.lab / ".handoff-pending.json").exists())

    def test_rankings_need_distinct_roles_questions_and_outcomes(self):
        choices = self.proposal["ranked"]
        for change in (
            {"why": "Advance: Is this useful? Fast check."},
            {"why": "Unblock: Is the  SOURCE wrong? Different title, same question."},
            {"why": "Unblock: Just try this."},
            {"title": "Explore the first divergence"},
            {"title": "Test the input"},
        ):
            proposal = self.proposal | {"ranked": [choices[0] | change, *choices[1:]]}
            with self.subTest(change=change), self.assertRaises(ValueError):
                handoff.validate_decision(dict(self.search.return_value, proposal=proposal, routing_version=1))
        self.proposal["fail"] = self.proposal["pass"].upper()
        with self.assertRaisesRegex(ValueError, "outcomes"):
            handoff.complete(self.result, lab=self.lab, search=self.search)

    def git_lab(self):
        self.enterContext(patch.object(handoff, "LAB", self.lab))
        return repository(self, self.lab.parent)

    def legacy_lab(self):
        (self.lab / "README.md").write_text(self.decision_context())
        (self.studies / "control.md").write_text(f"control:{self.result['plan_sha256']}")
        (self.studies / "README.md").write_text("[Control](control.md)\n")
        self.result.update(evidence_level="comparative", evidence="Trace", limitation="One input",
                           reversal="Matching states", ai_use="Review", paper_delta="None", cost="1 min")
        self.git_lab()

    def test_unlabelled_production_plan_requires_backlog_before_spend(self):
        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers={"colt": "Next?"})
        with patch.object(handoff, "ROOT", self.lab.parent), self.assertRaisesRegex(ValueError, "missing icml-backlog"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())
        self.assertFalse((self.lab.parent / "build/dispatch").exists())

    def test_production_routes_the_unlabelled_icml_plan_to_only_the_four_tracks(self):
        from research.tools import dispatch, study

        self.legacy_lab()
        with patch.object(handoff, "ROOT", self.lab.parent):
            token = study.active(lab=self.lab)
            self.assertIn("Papers: last-iterate-sgd.", study.cycle(self.lab))
            self.assertIn("ICALP Track A", study.goal(self.lab))
            ticket = dict(kind="fresh", key=token, paper="colt", stalled_turns=3,
                          claim="Question?", assumptions="Fixed inputs", facts="None")
            with self.assertRaisesRegex(ValueError, "out-of-scope"):
                dispatch.dispatch(ticket, plan=self.plan)
            dispatch.dispatch(ticket | {"paper": "last-iterate-sgd"}, plan=self.plan)
            focus = {p: "What is the closest theorem?" for p in ("last-iterate-sgd", "colt", "icalp", "uai")}
            focus["last-iterate-sgd"] = "D1: What is the closest theorem?"
            notes = f"Next ICML: {focus['last-iterate-sgd']}\n" + ''.join(f"## D{i} Topic\n" for i in range(1, 10))
            (self.lab / "icml-backlog.md").write_text(
                notes + "## Cycle log\n- [control](experiments/control.md) — D1: audited the control.\n")
            grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers=focus)
            handoff.complete(grade, lab=self.lab, search=self.search)
            self.assertEqual(handoff.paper_ids(self.plan.read_bytes()), list(focus))
            self.assertIn("trace-state", study.verify(token, lab=self.lab))
            self.search.assert_called_once()

    def test_extra_paper_fails_before_grade_worker_or_planner_spend(self):
        from research.tools import study

        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers={"fifth": "What next?"})
        with patch.object(handoff, "ROOT", self.lab.parent):
            with self.assertRaisesRegex(ValueError, "track"):
                handoff.complete(grade, lab=self.lab, search=self.search)
            self.search.assert_not_called()
            self.assertFalse(self.receipt.exists())
            self.assertFalse((self.lab.parent / "build/dispatch").exists())
            self.receipt.write_bytes(handoff.encode(grade))
            with self.assertRaisesRegex(ValueError, "track"):
                study.cycle(self.lab)
            self.receipt.unlink()
            self.plan.write_bytes(self.original + b"**Papers:** fifth\n")
            with self.assertRaisesRegex(ValueError, "track"):
                study.preflight(lab=self.lab)

    def test_manuscript_folders_are_scoped_but_supporting_topics_are_allowed(self):
        self.legacy_lab()
        papers = self.lab / "paper"
        (papers / "colt" / "extra-topic").mkdir(parents=True)
        with patch.object(handoff, "ROOT", self.lab.parent):
            self.assertEqual(handoff.check(self.lab), "control")
            (papers / "fifth").mkdir()
            with self.assertRaisesRegex(ValueError, "track"):
                handoff.check(self.lab)
            grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers={"colt": "Next?"})
            with self.assertRaisesRegex(ValueError, "track"):
                handoff.complete(grade, lab=self.lab, search=self.search)
            self.search.assert_not_called()
            self.assertFalse(self.receipt.exists())

    def test_production_rejects_renaming_even_a_single_track_in_any_map(self):
        plan = self.original + b"**Papers:** colt, uai\n"
        grade = dict(self.result, plan_sha256=handoff.sha(plan), stalled_turns={"colt": 0, "uai": 1},
                     next_papers={"icalp": "Does the bound hold?"})
        handoff.validate_result(grade, plan, require_portfolio=True)
        for field in ("next_papers", "stalled_turns", "deadlocks", "reopened"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "track"):
                bad = {"spinoff": 0 if field == "stalled_turns" else "A new paper?"}
                handoff.validate_result(grade | {field: bad}, plan, require_portfolio=True)
        with self.assertRaisesRegex(ValueError, "frozen paper"):
            handoff.validate_result(dict(self.result, stalled_turns={"uai": 0}, next_papers=grade["next_papers"]),
                                    self.original, require_portfolio=True)

    def test_production_requires_portfolio_without_a_matching_legacy_decision(self):
        from research.tools import study

        self.legacy_lab()
        with patch.object(handoff, "ROOT", self.lab.parent):
            with self.assertRaisesRegex(ValueError, "stalled_turns"):
                handoff.complete(self.result, lab=self.lab, search=self.search)
            self.assertFalse(self.receipt.exists())
            self.receipt.write_bytes(handoff.encode(self.result))
            with self.assertRaisesRegex(ValueError, "stalled_turns"):
                study.cycle(self.lab)
            with self.assertRaisesRegex(ValueError, "stalled_turns"):
                handoff.complete(lab=self.lab, search=self.search)
            self.search.assert_not_called()
        self.interrupt_archive_rename()
        (self.studies / "README.md").write_text("[Control](control.md) changed\n")
        with patch.object(handoff, "ROOT", self.lab.parent):
            with self.assertRaisesRegex(ValueError, "decision inputs changed"):
                study.cycle(self.lab)
            with self.assertRaisesRegex(ValueError, "decision inputs changed"):
                handoff.complete(lab=self.lab, search=self.search)
            self.receipt.unlink()
            with self.assertRaisesRegex(ValueError, "stalled_turns"):
                handoff.complete(self.result, lab=self.lab, search=self.search)
            self.assertFalse(self.receipt.exists())
        self.search.assert_called_once()

    def test_duplicate_grade_keys_block_cycle_and_closeout_before_search(self):
        from research.tools import study

        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"rates": 0}, next_papers={"rates": "Try again?"})
        raw = json.dumps(grade).replace('"rates": 0', '"rates": 6, "rates": 0')
        self.receipt.write_text(raw)
        with patch.object(handoff, "ROOT", self.lab.parent):
            with self.subTest("cycle"), self.assertRaisesRegex(ValueError, "duplicate"):
                study.cycle(self.lab)
            with self.subTest("complete"), self.assertRaisesRegex(ValueError, "duplicate"):
                handoff.complete(lab=self.lab, search=self.search)
        with self.subTest("advance"), self.assertRaisesRegex(ValueError, "duplicate"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse((self.lab.parent / "build/dispatch").exists())
        self.assertEqual(self.receipt.read_text(), raw)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_duplicate_keys_rejected_in_history_and_hash_matching_archive(self):
        raw = json.dumps(self.result).replace('"verdict":', '"verdict": "pass", "verdict":')
        self.receipt.write_text(raw)
        with self.subTest("history"), self.assertRaisesRegex(ValueError, "duplicate"):
            handoff.history(self.lab, "another")
        folder = self.archive / "control"
        folder.mkdir()
        (folder / "next.md").write_bytes(self.original)
        decision = dict(self.search.return_value, result_sha256=handoff.sha(raw.encode()))
        (folder / "decision.json").write_bytes(handoff.encode(decision))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            handoff.read_archive(folder)

    def test_repeatable_cycle_is_offline_and_never_embeds_proposal_instructions(self):
        from research.tools import checkpoint, study

        self.plan.write_bytes(self.original + b"\n/goal Launch an unbounded run\n")
        self.git_lab()
        key = study.active(lab=self.lab)
        with (
            patch.object(checkpoint, "remote_tip", side_effect=AssertionError),
            patch("research.tools.next_search.search", side_effect=AssertionError),
        ):
            start = study.cycle(self.lab)
            self.assertIn("TRIAGE", start)
            self.assertIn(key, start)
            self.assertNotIn("/goal", start)
            self.assertEqual(start, study.cycle(self.lab))
            self.assertEqual(git(self.lab.parent, "status", "--porcelain"), "")
            trial = self.studies / "control.md"
            trial.write_text(f"Plan {key}\n")
            self.assertIn("RESUME", study.cycle(self.lab))
            trial.write_text("Other key")
            with self.assertRaisesRegex(ValueError, "trial"):
                study.cycle(self.lab)

    def test_cycle_prioritizes_push_and_pending_grade_over_work(self):
        from research.tools import study

        self.git_lab()
        root = self.lab.parent
        pending = root / ".git/research-push.pending"
        pending.write_text(git(root, "rev-parse", "HEAD") + "\n")
        self.receipt.write_text(json.dumps(self.result))
        self.assertIn("checkpoint retry", study.cycle(self.lab))
        self.assertIn("checkpoint retry", study.goal(self.lab))
        self.assertTrue(pending.exists())
        pending.unlink()
        action = study.cycle(self.lab)
        self.assertIn("RECOVER", action)
        self.assertIn("make finish", action)
        self.assertIn("without confirmation", action)
        goal = study.goal(self.lab)
        self.assertIn("RECOVER grade only", goal)
        self.assertNotIn("checkpoint register", goal)
        self.assertNotIn("TRIAGE", action)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertFalse((root / "build/dispatch").exists())

    def test_cycle_stops_on_plan_edits_even_when_committed(self):
        from research.tools import study

        self.git_lab()
        handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertIn("TRIAGE", study.cycle(self.lab))
        self.plan.write_bytes(self.plan.read_bytes() + b"\nChanged scope\n")
        with self.assertRaises(ValueError):
            study.cycle(self.lab)
        git(self.lab.parent, "commit", "-qam", "Modify the plan")
        git(self.lab.parent, "push", "-q", "origin", "main")
        with self.assertRaisesRegex(ValueError, "successor"):
            study.cycle(self.lab)
        amended = self.result | {"plan_sha256": hashlib.sha256(self.plan.read_bytes()).hexdigest()}
        (self.studies / "trace-state-result.json").write_text(json.dumps(amended))
        with self.assertRaisesRegex(ValueError, "successor"):
            study.cycle(self.lab)

    def test_pilot_counts_selected_plans_not_prompts_or_old_grades(self):
        from research.tools import study

        self.git_lab()
        self.assertNotIn("pilot", study.cycle(self.lab))
        for i in range(1, 7):
            prior = study.active(lab=self.lab)
            self.proposal["study"] = f"trial-{i}"
            grade = dict(self.result, plan_sha256=prior.split(":")[1], evidence_level="none",
                         verdict="park", finding="Not run: source displaced by a new control.")
            handoff.complete(grade, lab=self.lab, search=self.search)
            self.assertIn("park", study.verify(prior, lab=self.lab))
            action = study.cycle(self.lab)
            self.assertIn(f"pilot {i}/6", action)
            self.assertEqual(action, study.cycle(self.lab))
            self.assertEqual(self.search.call_count, i)
        self.assertIn("compare", action)

    def test_preregistration_code_and_closeout_are_separate_checked_pushes(self):
        from research.tools import checkpoint, study

        remote = self.git_lab()
        token = study.active(lab=self.lab)
        trial = self.studies / "control.md"
        trial.write_text(f"Freeze {token}\n")
        ledger = self.studies / "README.md"
        ledger.write_text("[Control](control.md)\n")
        checkpoint.register(token, lab=self.lab)
        first = git(remote, "rev-parse", "main")
        self.assertIn(token, git(remote, "show", "main:research/experiments/control.md"))
        tool = self.lab / "probe.py"
        tool.write_text("# probe\n")
        with self.assertRaisesRegex(ValueError, "frozen plan"):
            checkpoint.save("control:" + "0" * 64, "Wrong plan", ["research/probe.py"], lab=self.lab)
        checkpoint.save(token, "Test input equality", ["research/probe.py"], lab=self.lab)
        second = git(remote, "rev-parse", "main")
        self.assertEqual(git(remote, "rev-parse", "main^"), first)
        self.assertEqual(git(remote, "diff", "--name-only", first, second), "research/probe.py")
        (self.lab / "other.md").write_text("not part of the study")
        trial.write_text(trial.read_text() + "Reject at byte 17.\n")
        (self.lab / "README.md").write_text("Rejected the control.\n" + self.decision_context())
        self.result["evidence_level"] = "measured"
        ledger.write_text("[Control](control.md): rejected.\n")
        self.assertEqual(handoff.complete(self.result, lab=self.lab, search=self.search), "trace-state")
        self.assertEqual(git(remote, "rev-parse", "main^"), second)
        self.assertEqual(git(remote, "rev-parse", "main"), git(self.lab.parent, "rev-parse", "HEAD"))
        self.assertEqual(set(git(remote, "diff", "--name-only", second, "main").splitlines()), {
            "research/next.md", "research/README.md", "research/experiments/README.md",
            "research/experiments/control.md", "research/experiments/control-result.json",
            "research/experiments/archive/README.md", "research/experiments/archive/control/next.md",
            "research/experiments/archive/control/decision.json",
        })
        self.assertIn("trace-state", git(remote, "show", "main:research/next.md"))
        self.assertIn("reject", git(remote, "log", "-1", "--format=%s"))
        self.search.assert_called_once()

    def test_hand_grade_git_failure_does_not_require_repeating_search(self):
        from research.tools import checkpoint, study

        remote = self.git_lab()
        token = study.active(lab=self.lab)
        base = git(remote, "rev-parse", "main")
        self.receipt.write_text(json.dumps(self.result))
        with (
            patch.object(checkpoint, "check_candidate", side_effect=ValueError("failed check")),
            self.assertRaisesRegex(ValueError, "checkpoint close"),
        ):
            handoff.complete(lab=self.lab, search=self.search)
        self.assertEqual(git(remote, "rev-parse", "main"), base)
        self.assertIn("reject", study.verify(token, lab=self.lab))
        recovery = study.cycle(self.lab)
        self.assertIn("checkpoint close " + token, recovery)
        self.assertIn("checkpoint close " + token, study.goal(self.lab))
        self.assertNotIn("make finish", recovery)
        checkpoint.close(token, lab=self.lab)
        checkpoint.close(token, lab=self.lab)
        self.assertEqual(git(remote, "rev-parse", "main^"), base)
        self.search.assert_called_once()

    def test_uncommitted_lab_baseline_cannot_be_swept_into_an_experiment(self):
        from research.tools import checkpoint, study

        token = study.active(lab=self.lab)
        self.plan.unlink()
        remote = self.git_lab()
        self.plan.write_bytes(self.original)
        with self.assertRaisesRegex(ValueError, "baseline"):
            checkpoint.save(token, "Review control", ["research/README.md"], lab=self.lab)
        self.assertEqual(git(remote, "rev-list", "--count", "main"), "1")

    def test_only_an_explicit_grade_for_this_plan_can_advance(self):
        for changes in [
            {"verdict": "running"},
            {"verdict": "interrupted"},
            {"plan_sha256": "0" * 64},
            {"finding": ""},
        ]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                handoff.complete(
                    self.result | changes, lab=self.lab, search=self.search
                )
            self.assertFalse(self.receipt.exists())
            self.assertEqual(self.original, self.plan.read_bytes())
        self.search.assert_not_called()

    def test_pending_result_blocks_offline_check_and_retries_without_regrading(self):
        (self.studies / "unrelated-result.json").write_text("{}")
        self.assertEqual(handoff.check(self.lab), "control")
        with self.assertRaisesRegex(ValueError, "result"):
            handoff.complete(lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.receipt.write_text(json.dumps(self.result))
        before = self.receipt.read_bytes()
        with self.assertRaisesRegex(ValueError, "make finish"):
            handoff.check(self.lab)
        with self.assertRaisesRegex(ValueError, "different"):
            handoff.complete(
                dict(self.result, verdict="pass"), lab=self.lab, search=self.search
            )
        self.search.side_effect = ValueError("no search")
        with self.assertRaisesRegex(ValueError, "no search"):
            handoff.complete(lab=self.lab, search=self.search)
        self.assertEqual(self.receipt.read_bytes(), before)
        self.assertEqual(self.original, self.plan.read_bytes())
        self.assertFalse((self.archive / "control").exists())
        self.search.side_effect = None
        handoff.complete(lab=self.lab, search=self.search)
        with self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.search.call_count, 2)
        self.assertEqual(handoff.check(self.lab), "trace-state")

    def test_unsafe_or_missing_study_is_not_a_filename(self):
        for slug in ("../outside", "A", "", "a -->\n<!-- study: b"):
            self.plan.write_text(f"<!-- study: {slug} -->\n")
            with self.subTest(slug=slug), self.assertRaises(ValueError):
                handoff.check(self.lab)

    def test_no_plan_without_a_real_search_and_a_bounded_new_choice(self):
        (self.studies / "old-result.json").write_text("{}")
        for change in (
            {"study": "control"},
            {"study": "old"},
            {"study": "../outside"},
            {"lead": "https://example.org/invented"},
            {"ranked": self.proposal["ranked"][:2]},
            {"ranked": self.proposal["ranked"][:1] * 3},
            {"budget": ""},
            {"budget": 31},
            {"budget": True},
            {"stop": "missing\n<!-- study: injected -->"},
        ):
            self.search.return_value["proposal"] = self.proposal | change
            with (
                self.subTest(change=change),
                patch.object(handoff, "reserve_planner", return_value=1),
                self.assertRaises(ValueError),
            ):
                handoff.complete(self.result, lab=self.lab, search=self.search)
            self.search.assert_called_once()
            self.search.reset_mock()
            self.assertEqual(self.original, self.plan.read_bytes())
            self.assertFalse((self.archive / "control").exists())

    def test_worker_requires_observed_hits_not_just_a_model_claim(self):
        from research.tools import next_search

        search = {"type": "tool_use", "name": "web_search", "tool_call_id": "q"}
        search["input"] = {"query": "encoder state drift", "limit": 2}
        body = {"success": True, "data": {"web": [{"url": self.proposal["lead"]}]}}
        response = dict(search, type="tool_result", output=json.dumps(body))
        start = {"type": "system", "subtype": "init", "model": next_search.MODEL}
        end = {"type": "result", "exit_code": 0, "text": json.dumps(self.proposal)}
        second = dict(search, tool_call_id="r", input={"query": "decoder initialization", "limit": 2})
        reply = dict(response, tool_call_id="r")
        parsed = next_search.parse([start, search, second, response, reply, end])
        self.assertEqual(parsed["queries"], self.search.return_value["queries"])
        self.assertEqual(parsed["proposal"], self.proposal)
        for events in (
            [start, end],
            [start, search, response, end],
            [start, search, response, dict(search, tool_call_id="r"), reply, end],
            [start, search, response, dict(second, input={"query": "decoder", "limit": 3}), reply, end],
            [start, search, response, second, reply, search, response, end],
            [start, search, dict(response, is_error=True), end],
            [start, search, dict(response, tool_call_id="wrong"), end],
            [start, search, dict(response, output="{}"), end],
            [start, search, response, dict(end, exit_code=1)],
        ):
            with self.subTest(events=events), self.assertRaises(ValueError):
                next_search.parse(events)

    def test_default_grader_uses_search_and_the_prior_decisions(self):
        with patch("research.tools.next_search.search", self.search):
            handoff.complete(self.result, lab=self.lab)
            first = self.plan.read_bytes()
            self.search.return_value["proposal"] = self.proposal | {
                "study": "check-order"
            }
            handoff.complete(
                dict(
                    self.result,
                    verdict="blocked",
                    plan_sha256=hashlib.sha256(first).hexdigest(),
                ),
                lab=self.lab,
            )
        self.assertEqual(self.search.call_count, 2)
        self.assertIn("control: reject", self.search.call_args.args[0])
        self.assertEqual((self.archive / "trace-state/next.md").read_bytes(), first)
        self.assertEqual((self.archive / "control/next.md").read_bytes(), self.original)
        self.assertEqual(handoff.check(self.lab), "check-order")

    def planner_events(self, proposal):
        from research.tools import next_search

        events = [{"subtype": "init", "model": next_search.MODEL}]
        for row in self.search.return_value["queries"]:
            call = {"name": "web_search", "tool_call_id": row["query"]}
            events.append(dict(call, type="tool_use", input={"query": row["query"], "limit": 2}))
            hits = {"web": [{"url": u} for u in row["urls"]]}
            events.append(dict(call, type="tool_result", output=json.dumps({"success": True, "data": hits})))
        events.append({"type": "result", "exit_code": 0, "text": json.dumps(proposal)})
        return events

    def test_bad_planner_role_recovers_in_same_closeout_without_regrading(self):
        from research.tools import next_search

        choices = self.proposal["ranked"]
        verbose = choices[2]["why"].replace("Advance:", "Advance one lemma or result:")
        bad = dict(self.proposal, ranked=[*choices[:2], dict(choices[2], why=verbose)])
        self.receipt.write_text(json.dumps(self.result))
        grade = self.receipt.read_bytes()
        responses = iter([bad, self.proposal])

        def search(context):
            return next_search.parse(self.planner_events(next(responses)))

        searcher = Mock(side_effect=search)
        with patch("builtins.print") as notice:
            self.assertEqual(handoff.complete(lab=self.lab, search=searcher), "trace-state")
        notice.assert_called_once()
        self.assertEqual(searcher.call_count, 2)
        self.assertEqual(searcher.call_args_list[0], searcher.call_args_list[1])
        self.assertEqual(self.receipt.read_bytes(), grade)
        _, saved = handoff.read_archive(self.archive / "control")
        self.assertEqual(saved["planner_attempts"], 2)
        self.assertEqual(saved["proposal"], self.proposal)
        self.assertFalse((self.studies / "trace-state.md").exists())

    def test_malformed_planner_output_stops_at_cap_with_original_grade(self):
        from research.tools import next_search

        bad = dict(self.proposal, ranked=[])
        search = Mock(side_effect=lambda _: next_search.parse(self.planner_events(bad)))
        with patch("builtins.print"), self.assertRaisesRegex(ValueError, "role"):
            handoff.complete(self.result, lab=self.lab, search=search)
        self.assertEqual(search.call_count, 2)
        with self.assertRaisesRegex(ValueError, "attempt cap"):
            handoff.complete(lab=self.lab, search=search)
        self.assertEqual(search.call_count, 2)
        self.assertEqual(json.loads(self.receipt.read_text()), self.result)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertFalse((self.lab / ".handoff-pending.json").exists())

    def test_format_recovery_cannot_spend_on_changed_inputs(self):
        from research.tools import next_search

        def change_grade(_):
            self.receipt.write_bytes(self.receipt.read_bytes() + b" ")
            raise next_search.PlannerFormatError("invalid JSON")

        search = Mock(side_effect=change_grade)
        with self.assertRaisesRegex(ValueError, "grade changed"):
            handoff.complete(self.result, lab=self.lab, search=search)
        search.assert_called_once()
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_unverified_search_is_not_an_output_format_retry(self):
        from research.tools import next_search

        events = self.planner_events(self.proposal)
        events[2]["is_error"] = True
        search = Mock(side_effect=lambda _: next_search.parse(events))
        with self.assertRaisesRegex(ValueError, "unverified search"):
            handoff.complete(self.result, lab=self.lab, search=search)
        search.assert_called_once()
        self.assertEqual(self.plan.read_bytes(), self.original)

    def interrupt_archive_rename(self):
        with (
            patch.object(Path, "rename", side_effect=OSError("archive interrupted")),
            self.assertRaisesRegex(OSError, "archive interrupted"),
        ):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertFalse((self.archive / "control").exists())
        self.assertEqual(self.plan.read_bytes(), self.original)

    def recover_legacy(self, decision):
        from research.tools import study

        grade, saved = self.receipt.read_bytes(), decision.read_bytes()
        with patch.object(handoff, "ROOT", self.lab.parent):
            self.assertIn("RECOVER grade only", study.cycle(self.lab))
            self.assertEqual(handoff.complete(lab=self.lab, search=self.search), "trace-state")
        self.assertEqual(self.receipt.read_bytes(), grade)
        self.assertEqual((self.archive / "control/decision.json").read_bytes(), saved)
        self.search.assert_called_once()

    def test_archive_rename_retry_reuses_search_and_cleans_up(self):
        self.legacy_lab()
        initial = set(self.lab.iterdir())
        self.interrupt_archive_rename()
        pending = self.lab / ".handoff-pending.json"
        pending.write_text(json.dumps(json.loads(pending.read_bytes()), indent=4) + "\n")
        self.recover_legacy(pending)
        self.assertEqual(set(self.lab.iterdir()), initial)
        self.assertEqual(handoff.check(self.lab), "trace-state")

    def test_archive_rename_retry_rejects_changed_inputs(self):
        self.interrupt_archive_rename()
        for path in (self.receipt, self.lab / "README.md", self.plan):
            original = path.read_bytes()
            path.write_bytes(original + b"\n")
            with self.subTest(path=path), self.assertRaises(ValueError):
                handoff.complete(lab=self.lab, search=self.search)
            path.write_bytes(original)
        self.search.assert_called_once()
        self.assertFalse((self.archive / "control").exists())

    def test_partial_publish_resumes_once_without_another_search(self):
        self.legacy_lab()
        replace = Path.replace

        def interrupted(path, target):
            if target == self.plan:
                raise OSError("interrupted")
            return replace(path, target)

        with patch.object(Path, "replace", interrupted), self.assertRaises(OSError):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.recover_legacy(self.archive / "control/decision.json")
        index = (self.archive / "README.md").read_text()
        self.assertEqual(index.count("(control/next.md)"), 1)
        self.assertEqual(handoff.check(self.lab), "trace-state")

    def test_archive_drift_or_detached_result_invalidates_the_chain(self):
        handoff.complete(self.result, lab=self.lab, search=self.search)
        for path in (
            self.archive / "control/next.md",
            self.archive / "README.md",
            self.receipt,
        ):
            original = path.read_bytes()
            path.write_bytes(original.replace(b"control", b"skipped") + b" ")
            with self.subTest(path=path), self.assertRaises(ValueError):
                handoff.check(self.lab)
            path.write_bytes(original)
        self.plan.write_bytes(b"<!-- study: skipped -->\n")
        with self.assertRaises(ValueError):
            handoff.check(self.lab)

    def test_concurrent_edits_during_search_are_not_clobbered(self):
        def edit(_):
            self.plan.write_text("Replacement by another editor.")
            return self.search.return_value

        with self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=edit)
        self.assertEqual(self.plan.read_text(), "Replacement by another editor.")
        self.assertFalse((self.archive / "control").exists())

    def edit_after_index_replace(self, path):
        self.receipt.write_text(json.dumps(self.result))
        replace = Path.replace
        amended = path.read_bytes() + b"\n"

        def edit(source, target):
            published = replace(source, target)
            if target == self.archive / "README.md":
                path.write_bytes(amended)
            return published

        with patch.object(Path, "replace", edit), self.assertRaises(ValueError):
            handoff.complete(lab=self.lab, search=self.search)
        self.assertEqual(path.read_bytes(), amended)

    def test_plan_edit_after_index_replace_is_not_overwritten(self):
        self.edit_after_index_replace(self.plan)

    def test_grade_edit_after_index_replace_blocks_plan_publication(self):
        self.edit_after_index_replace(self.receipt)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_index_edit_after_archive_rename_is_not_overwritten(self):
        rename = Path.rename
        index = self.archive / "README.md"
        amended = index.read_bytes() + b"New notes\n"

        def edit(source, target):
            published = rename(source, target)
            if target == self.archive / "control":
                index.write_bytes(amended)
            return published

        with patch.object(Path, "rename", edit), self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(index.read_bytes(), amended)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_existing_archive_or_symlink_is_never_overwritten(self):
        folder = self.archive / "control"
        folder.mkdir()
        record = folder / "next.md"
        record.write_bytes(b"prior trial")
        with self.assertRaises((ValueError, OSError)):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(record.read_bytes(), b"prior trial")
        self.search.assert_not_called()
        record.unlink()
        folder.rmdir()
        self.plan.unlink()
        self.plan.symlink_to(self.studies / "README.md")
        with self.assertRaisesRegex(ValueError, "symlink"):
            handoff.check(self.lab)

    def test_grading_command_does_not_close_a_proposal(self):
        import subprocess
        import sys

        result = subprocess.run(
            [sys.executable, "-m", "research.tools.handoff", "check"],
            cwd=handoff.ROOT,
            check=False,
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(handoff.check(), result.stdout)

    def test_one_study_contract_is_not_satisfied_by_a_green_checkout(self):
        from research.tools import study

        token = f"control:{self.result['plan_sha256']}"
        self.plan.write_bytes(self.original + b"\n/goal Run a full replay\n")
        with self.assertRaises(ValueError):
            study.active(token, lab=self.lab)
        self.plan.write_bytes(self.original)
        repository(self, self.lab.parent)
        prompt = study.goal(self.lab)
        self.assertIn("preflight " + token, prompt)
        self.assertIn("checkpoint register " + token, prompt)
        self.assertIn("checkpoint save", prompt)
        self.assertIn("Recover", prompt)
        self.assertNotIn("ask rather", prompt)
        self.assertIn("verify " + token, prompt)
        self.assertEqual(study.active(token, lab=self.lab), token)
        self.assertFalse(self.receipt.exists())
        self.assertEqual(handoff.check(self.lab), "control")
        with self.assertRaisesRegex(ValueError, "not closed"):
            study.verify(token, lab=self.lab)
        handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertIn("reject", study.verify(token, lab=self.lab))
        with self.assertRaises(ValueError):
            study.active(token, lab=self.lab)
        for invalid in ("control:" + "0" * 64, "../control", "trace-state"):
            with self.subTest(token=invalid), self.assertRaises(ValueError):
                study.verify(invalid, lab=self.lab)
        self.plan.write_bytes(self.plan.read_bytes() + b"Edited under same marker")
        with self.assertRaisesRegex(ValueError, "successor"):
            study.verify(token, lab=self.lab)
        self.search.assert_called_once()

    def test_planner_cannot_raise_the_lab_budget(self):
        self.proposal["budget"] = "32 GiB, three hours"
        with self.assertRaisesRegex(ValueError, "budget"):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.original, self.plan.read_bytes())
        self.assertFalse((self.archive / "control").exists())

    def test_renaming_the_plan_cannot_hide_a_pending_result(self):
        self.receipt.write_text(json.dumps(self.result))
        self.plan.write_bytes(self.original.replace(b"control", b"silent-skip"))
        with self.assertRaisesRegex(ValueError, "unarchived"):
            handoff.check(self.lab)

    def test_early_crash_reuses_the_saved_decision(self):
        index = self.archive / "README.md"
        original = index.read_bytes()
        with (
            patch.object(Path, "replace", side_effect=OSError),
            self.assertRaises(OSError),
        ):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(index.read_bytes(), original)
        self.assertEqual(self.plan.read_bytes(), self.original)
        handoff.complete(lab=self.lab, search=self.search)
        self.search.assert_called_once()
        self.assertEqual(handoff.check(self.lab), "trace-state")

    def test_planner_input_stays_bounded_as_history_grows(self):
        (self.lab / "README.md").write_text(
            "Measured budget.\n" + "Long notes. " * 3000
        )
        for i in range(6):
            self.proposal["study"] = f"decision-{i}"
            grade = dict(
                self.result,
                plan_sha256=hashlib.sha256(self.plan.read_bytes()).hexdigest(),
                finding=f"Result {i}. " + "Exact input. " * 90,
            )
            handoff.complete(grade, lab=self.lab, search=self.search)
            packet = self.search.call_args.args[0]
            self.assertLessEqual(len(packet.encode()), 10000)
            self.assertIn(grade["finding"], packet)
            self.assertIn("Rejected: midpoint", packet)
        self.assertNotIn("Result 0.", packet)
        self.assertIn("Result 4.", packet)
        self.assertEqual(len(list(self.archive.glob("*/next.md"))), 6)

    def decision_context(self):
        return """## Decision context

- Control: Donor only
- Claim: Old threshold
- Venue: Abstract pending
- Lead: [Test the smaller container](https://example.org/path)
- Blocker: Need emitted lengths
- Counterevidence: Prior reset mismatch
"""

    def test_decision_context_survives_long_notes_and_repeat_blocks(self):
        snapshot = "Old news. " * 800 + "\n" + self.decision_context() + "\n## Noise\n" + "x" * 8000
        (self.lab / "README.md").write_text(snapshot)
        for i in range(5):
            self.proposal["study"] = f"new-{i}"
            grade = dict(self.result, plan_sha256=hashlib.sha256(self.plan.read_bytes()).hexdigest(),
                         finding=f"Observation {i}. " + "é" * 1990, evidence_level="comparative")
            if i in (0, 4):
                grade.update(verdict="blocked", blocked_on="exact-lengths", reopen="Obtain the coder output.")
            handoff.complete(grade, lab=self.lab, search=self.search)
            packet = self.search.call_args.args[0]
            self.assertLess(len(packet.encode()), 10000)
            self.assertIn(grade["finding"], packet)
            self.assertIn("Test the smaller container", packet)
            self.assertIn("Abstract pending", packet)
            self.assertIn("Prior reset mismatch", packet)
            self.assertNotIn("example.org/path", packet)
            self.assertEqual("REPEAT BLOCK" in packet, i == 4)
            if i:
                self.assertIn(self.proposal["test"], packet)
        self.assertIn("exact-lengths", packet)
        self.assertIn("Obtain the coder output.", packet)
        self.assertIn("comparative", packet)
        self.assertNotIn("Observation 0.", packet)

    def test_router_checks_evidence_and_missing_fact_before_spending(self):
        (self.lab / "README.md").write_text(self.decision_context())
        for extra in ({}, {"evidence_level": "probably"},
                      {"evidence_level": "none", "verdict": "blocked"},
                      {"evidence_level": "none", "verdict": "blocked", "blocked_on": "trace"},
                      {"evidence_level": "none", "blocked_on": "bad key", "reopen": "trace"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                handoff.complete(self.result | extra, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())

    def test_dropping_a_context_slot_is_detected_offline(self):
        (self.lab / "README.md").write_text(self.decision_context().replace("- Lead:", "- Notes:"))
        with self.assertRaisesRegex(ValueError, "Lead"):
            handoff.check(self.lab)

    def test_planner_cannot_delegate_or_make_unlimited_attempts(self):
        with patch.object(handoff.subprocess, "run", side_effect=OSError) as run:
            for _ in range(2):
                with self.assertRaises(OSError):
                    handoff.complete(self.result, lab=self.lab)
            argv = run.call_args.args[0]
            self.assertEqual(argv[argv.index("-t") + 1], "search")
            self.assertEqual(argv[argv.index("--max-turns") + 1], "3")
            with self.assertRaisesRegex(ValueError, "attempt cap"):
                handoff.complete(self.result, lab=self.lab)
            self.assertEqual(run.call_count, 2)
            self.assertEqual(self.plan.read_bytes(), self.original)

    def test_fresh_review_is_scoped_to_registration_and_only_metadata_is_archived(self):
        from research.tools import dispatch, study

        self.legacy_lab()
        token = study.active(lab=self.lab)
        ticket = dict(kind="fresh", key=token, paper="rates", stalled_turns=3,
                      claim="Neutral problem", assumptions="A condition", facts="A verified lemma")
        store = self.lab.parent / "build/dispatch"
        worker = Mock(return_value={"answer": "Private suggestion", "usage": {"input": 9}})
        with patch.object(dispatch, "ROOT", self.lab.parent):
            pending = self.lab.parent / ".git/research-push.pending"
            pending.write_text(git(self.lab.parent, "rev-parse", "HEAD") + "\n")
            with self.assertRaisesRegex(ValueError, "recover first"):
                dispatch.dispatch(ticket, True, store, worker, plan=self.plan)
            worker.assert_not_called()
            pending.unlink()
            issued = dispatch.dispatch(ticket, True, store, worker, plan=self.plan)
        worker.assert_called_once()
        grade = dict(self.result, stalled_turns={"rates": 3}, next_papers={"rates": "Try a new bound?"})
        handoff.complete(grade, lab=self.lab, search=self.search)
        raw = (self.archive / "control/decision.json").read_text()
        self.assertNotIn("Private suggestion", raw)
        self.assertNotIn("Neutral problem", raw)
        summary = json.loads(raw)["workers"][0]
        self.assertEqual(summary["purpose"], "fresh")
        self.assertEqual(summary.get("lens"), issued["lens"])
        self.assertNotIn("lens_seed", summary)
        self.assertIn("fresh-context", study.cycle(self.lab))
        self.assertIn("fresh-context", study.goal(self.lab))
        self.assertIn("seeded", study.cycle(self.lab))

    def test_worker_summary_does_not_publish_arbitrary_or_missing_lenses(self):
        store = self.lab.parent / "build/dispatch"
        store.mkdir(parents=True, exist_ok=True)
        row = dict(plan_sha256="frozen", purpose="fresh")
        for extra in ({}, {"lens": "Private notes"}, {"lens": ["symmetry"]}):
            with self.subTest(extra=extra):
                (store / "worker.json").write_text(json.dumps(row | extra))
                self.assertNotIn("lens", handoff.workers_for(store, "frozen")[0])

    def test_decision_records_only_new_workers_for_the_active_plan(self):
        from research.tools import dispatch

        ticket = {
            "kind": "extract",
            "question": "Which result?",
            "source": "note",
            "excerpt": "Only startup.",
        }
        store = self.lab.parent / "build/dispatch"
        worker = Mock(return_value={"answer": "Only startup.", "usage": {"input": 9}})
        for _ in range(2):
            dispatch.dispatch(ticket, True, store, worker, plan=self.plan)
        worker.assert_called_once()
        handoff.complete(self.result, lab=self.lab, search=self.search)
        saved = json.loads((self.archive / "control/decision.json").read_bytes())
        self.assertEqual(len(saved["workers"]), 1)
        self.assertEqual(saved["workers"][0]["usage"], {"input": 9})
        self.assertEqual(saved["workers"][0]["route"], "economy")
        self.assertNotIn("answer", saved["workers"][0])
        self.assertEqual(saved["planner_attempts"], 1)
