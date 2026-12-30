"""Run the experiment lifecycle in a disposable research tree, never the lab."""

from unittest.mock import patch

from research.tools import handoff

if __package__:
    from .handoff_fixture import HandoffFixture
    from .test_checkpoint import git
else:
    from handoff_fixture import HandoffFixture
    from test_checkpoint import git


class Portfolio(HandoffFixture):
    def test_backlog_routes_only_the_reviewed_question_and_travels_with_closeout(self) -> None:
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

    def test_production_backlog_only_appends_the_current_cycle_to_committed_log(self) -> None:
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

    def test_backlog_records_frozen_direction_not_new_question(self) -> None:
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

    def test_backlog_deferral_survives_interrupted_publication_without_replanning(self) -> None:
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

    def test_deadlock_rotates_to_parallel_papers_and_preserves_one_key(self) -> None:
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

    def test_stalled_or_malformed_routes_stop_before_receipt_or_search(self) -> None:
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

    def test_cycle_carries_stagnation_across_interleaved_papers(self) -> None:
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

    def test_early_deadlock_keeps_good_arm_and_requires_evidence_to_return(self) -> None:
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

    def test_unlabelled_production_plan_requires_backlog_before_spend(self) -> None:
        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"last-iterate-sgd": 0}, next_papers={"colt": "Next?"})
        with patch.object(handoff, "ROOT", self.lab.parent), self.assertRaisesRegex(ValueError, "missing icml-backlog"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())
        self.assertFalse((self.lab.parent / "build/dispatch").exists())

    def test_production_routes_the_unlabelled_icml_plan_to_only_the_four_tracks(self) -> None:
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

    def test_extra_paper_fails_before_grade_worker_or_planner_spend(self) -> None:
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

    def test_manuscript_folders_are_scoped_but_supporting_topics_are_allowed(self) -> None:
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

    def test_production_rejects_renaming_even_a_single_track_in_any_map(self) -> None:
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

    def test_production_requires_portfolio_without_a_matching_legacy_decision(self) -> None:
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
