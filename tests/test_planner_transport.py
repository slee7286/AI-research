"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import json
import subprocess
from unittest.mock import Mock, patch

from research.tools import handoff
from research.tools.models import Record

from tests.handoff_fixture import HandoffFixture
from tests.test_checkpoint import git


class PlannerTransport(HandoffFixture):
    def test_bad_planner_role_recovers_in_same_closeout_without_regrading(self) -> None:
        from research.tools import next_search

        choices = self.proposal["ranked"]
        verbose = choices[2]["why"].replace("Advance:", "Advance one lemma or result:")
        bad: Record = dict(self.proposal, ranked=[*choices[:2], dict(choices[2], why=verbose)])
        self.receipt.write_text(json.dumps(self.result))
        grade = self.receipt.read_bytes()
        responses = iter([bad, self.proposal])

        def search(context: str) -> Record:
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

    def test_malformed_planner_output_pauses_burst_not_same_day_recovery(self) -> None:
        from research.tools import next_search

        bad: Record = dict(self.proposal, ranked=[])
        search = Mock(side_effect=lambda _: next_search.parse(self.planner_events(bad)))
        with patch("time.sleep"), patch("builtins.print"), self.assertRaisesRegex(ValueError, "role"):
            handoff.complete(self.result, lab=self.lab, search=search)
        self.assertEqual(search.call_count, 3)
        self.assertEqual(json.loads(self.receipt.read_text()), self.result)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertFalse((self.lab / ".handoff-pending.json").exists())

        grade = self.receipt.read_bytes()
        handoff.complete(lab=self.lab, search=self.search)
        self.search.assert_called_once()
        self.assertEqual(handoff.read_archive(self.archive / "control")[1]["planner_attempts"], 4)
        self.assertEqual(grade, self.receipt.read_bytes())

    def test_format_recovery_cannot_spend_on_changed_inputs(self) -> None:
        from research.tools import next_search

        def change_grade(_: str) -> None:
            self.receipt.write_bytes(self.receipt.read_bytes() + b" ")
            raise next_search.PlannerFormatError("invalid JSON")

        search = Mock(side_effect=change_grade)
        with self.assertRaisesRegex(ValueError, "grade changed"):
            handoff.complete(self.result, lab=self.lab, search=search)
        search.assert_called_once()
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_unverified_search_is_not_an_output_format_retry(self) -> None:
        from research.tools import next_search

        events = self.planner_events(self.proposal)
        events[2]["is_error"] = True
        search = Mock(side_effect=lambda _: next_search.parse(events))
        with self.assertRaisesRegex(ValueError, "unverified search"):
            handoff.complete(self.result, lab=self.lab, search=search)
        search.assert_called_once()
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_isolated_sessions_never_enable_delegation(self) -> None:
        with patch.object(subprocess, "run", side_effect=OSError) as run:
            for searching in (False, True, False, True):
                with self.assertRaises(OSError):
                    handoff.next_search.search("packet", searching=searching)
                argv = run.call_args.args[0]
                self.assertIn("--oneshot", argv)
                self.assertIn("--ignore-rules" if searching else "--safe-mode", argv)
                self.assertEqual(argv[argv.index("-t") + 1], "search" if searching else "todo")
                self.assertEqual(argv[argv.index("--max-turns") + 1], "0")
                self.assertEqual(argv[argv.index("--reasoning") + 1], "xhigh")
                self.assertIsNone(run.call_args.kwargs.get("timeout"))
            self.assertEqual(run.call_count, 4)
            self.assertEqual(self.plan.read_bytes(), self.original)

    def test_fresh_review_is_scoped_to_registration_and_only_metadata_is_archived(self) -> None:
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

    def test_worker_summary_does_not_publish_arbitrary_or_missing_lenses(self) -> None:
        store = self.lab.parent / "build/dispatch"
        store.mkdir(parents=True, exist_ok=True)
        row = dict(plan_sha256="frozen", purpose="fresh")
        for extra in ({}, {"lens": "Private notes"}, {"lens": ["symmetry"]}):
            with self.subTest(extra=extra):
                (store / "worker.json").write_text(json.dumps(row | extra))
                self.assertNotIn("lens", handoff.workers_for(store, "frozen")[0])

    def test_decision_records_only_new_workers_for_the_active_plan(self) -> None:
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
