import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import dispatch as d
from research.tools.models import Record


class DispatchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = Path(self.tmp.name)
        self.plan = self.store / "next.md"
        self.plan.write_text("Frozen plan")
        self.t = {
            "kind": "extract",
            "question": "Which build was tested?",
            "source": "release table, row 2",
            "excerpt": "July build: startup only.",
        }
        self.worker = Mock(
            return_value={
                "answer": "Only startup.",
                "usage": {
                    "input_tokens": 34,
                    "cached_input_tokens": 11,
                    "output_tokens": 4,
                },
            }
        )

    def go(self, t: Record | None = None, live: bool = True) -> Record:
        return d.dispatch(
            self.t if t is None else t, live, self.store, self.worker, plan=self.plan
        )

    def test_no_spend_routes(self) -> None:
        self.assertEqual(
            self.go({"kind": "script", "question": "Hash archive?"})["route"], "script"
        )
        self.assertEqual(
            self.go(
                {
                    "kind": "decision",
                    "question": "Does a size match establish identity?",
                }
            )["route"],
            "premium-parent",
        )
        self.go(live=False)
        self.worker.assert_not_called()

    def fresh_ticket(self) -> Record:
        self.plan.write_text("<!-- study: trial -->\n**Papers:** rates, noise\nParent's preferred proof\n")
        key = "trial:" + d.plan_key(self.plan)
        trial = self.store / "experiments/trial.md"
        trial.parent.mkdir()
        trial.write_text(f"Original key: {key}\nFailed attempts and prior verdicts")
        return dict(kind="fresh", key=key, paper="rates", stalled_turns=3,
                    claim="Does the sum converge?", assumptions="The terms are nonnegative.",
                    facts="The partial sums are bounded.")

    def test_fresh_worker_sees_only_the_mathematical_problem(self) -> None:
        ticket = self.fresh_ticket()
        preview = self.go(ticket, live=False)
        self.worker.assert_not_called()
        issued = self.go(ticket)
        self.assertEqual(issued["key"], preview["key"])
        self.assertEqual(issued["purpose"], "fresh")
        _, prompt = self.worker.call_args.args
        self.assertIn("counterexample", prompt)
        self.assertIn("independent check", prompt)
        self.assertEqual(json.loads(prompt.split("\n", 1)[1]),
                         {k: ticket[k] for k in ("claim", "assumptions", "facts")})
        for hidden in (ticket["key"], "rates", "preferred proof", "prior verdicts", "stalled_turns"):
            self.assertNotIn(hidden, prompt)
        self.assertTrue(self.go(ticket)["reused"])
        self.worker.assert_called_once()

    def test_frozen_plan_assigns_one_lens_without_ticket_rerolls(self) -> None:
        ticket = self.fresh_ticket()
        preview = self.go(ticket, live=False)
        self.assertEqual(preview.get("lens"), "coupling")
        self.assertEqual(preview["lens_seed"], 798606824)
        for changes in ({"paper": "noise"}, {"stalled_turns": 5}, {"claim": "New wording?"}):
            other = self.go(ticket | changes, live=False)
            self.assertEqual((other["lens"], other["lens_seed"]), ("coupling", 798606824))
        for field in ("seed", "lens", "lens_seed"):
            with self.assertRaises(ValueError):
                self.go(ticket | {field: "override"})
        self.worker.assert_not_called()
        issued = self.go(ticket)
        prompt = self.worker.call_args.args[1]
        self.assertIn("independent copy or a coupling", prompt)
        self.assertNotIn(str(preview["lens_seed"]), prompt)
        replay = self.go(dict(ticket, stalled_turns=4))
        for field in ("key", "lens", "lens_seed"):
            self.assertEqual(preview[field], issued[field])
            self.assertEqual(preview[field], replay[field])
        self.assertTrue(replay["reused"])
        with self.assertRaisesRegex(ValueError, "cap|reserved"):
            self.go(dict(ticket, paper="noise"))
        self.worker.assert_called_once()

    def test_completed_pre_pilot_review_is_reused_not_relabelled(self) -> None:
        ticket = self.fresh_ticket()
        with patch.object(d, "fresh_lens", return_value=(0, "neutral", "")):
            old = self.go(ticket)
        receipt = self.store / (old["key"] + ".json")
        receipt.write_text(json.dumps({k: v for k, v in old.items() if k not in ("lens", "lens_seed")}))
        original = receipt.read_bytes()
        replay = self.go(ticket)
        self.assertTrue(replay["reused"])
        self.assertEqual(replay["key"], old["key"])
        self.assertNotIn("lens", replay)
        self.assertEqual(receipt.read_bytes(), original)
        self.worker.assert_called_once()

    def test_fresh_control_keeps_the_original_unhinted_prompt(self) -> None:
        ticket = self.fresh_ticket()
        self.plan.write_text(self.plan.read_text() + "Toy inequality\n")
        ticket["key"] = "trial:" + d.plan_key(self.plan)
        (self.store / "experiments/trial.md").write_text(ticket["key"])
        self.assertEqual(self.go(ticket).get("lens"), "neutral")
        problem = {k: ticket[k] for k in ("claim", "assumptions", "facts")}
        self.assertEqual(self.worker.call_args.args[1], d.FRESH + json.dumps(problem, sort_keys=True))

    def test_fresh_pass_requires_a_current_trial_and_an_open_window(self) -> None:
        ticket = self.fresh_ticket()
        for changes in ({"stalled_turns": 2}, {"stalled_turns": 6}, {"stalled_turns": 3.0},
                        {"paper": "unrelated"}, {"key": "other"}, {"claim": " "},
                        {"assumptions": "é" * 801}, {"excerpt": "Here is my preferred route"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.go(ticket | changes)
        trial = self.store / "experiments/trial.md"
        for path in (self.store / ".handoff-pending.json", trial.with_name("trial-result.json")):
            path.write_text("{}")
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.go(ticket)
            path.unlink()
        trial.write_text("A different study")
        with self.assertRaises(ValueError):
            self.go(ticket)
        self.worker.assert_not_called()

    def test_fresh_trial_requires_exact_key_in_worktree_and_head_before_spend(self) -> None:
        root = self.store
        self.store = root / "research"
        self.store.mkdir()
        self.plan = self.store / "next.md"
        ticket = self.fresh_ticket()
        key = ticket["key"]
        trial = self.store / "experiments/trial.md"
        valid = trial.read_text()
        with (patch.object(d, "ROOT", root),
              patch("research.tools.study.cycle", return_value="RESUME:"),
              patch("research.tools.checkpoint.git") as git):
            for bad in (f"another-{key}", f"{key}0", f"Original key: another-{key}",
                        f"Original key: {key}0", f"Original key: other\nPlan {key}",
                        f"Original key: {key}\nOriginal key: other"):
                for source in ("worktree", "HEAD"):
                    with self.subTest(source=source, bad=bad):
                        trial.write_text(bad if source == "worktree" else valid)
                        git.return_value = bad if source == "HEAD" else valid
                        with self.assertRaisesRegex(ValueError, "matching trial" if source == "worktree" else "register"):
                            self.go(ticket)
                        self.worker.assert_not_called()
                        self.assertFalse(list(self.store.glob("*.json")))

    def test_fresh_trial_accepts_exact_plain_and_markdown_keys(self) -> None:
        ticket = self.fresh_ticket()
        key = ticket["key"]
        for text in (key, f"Plan {key}", f"Freeze {key}", f"`{key}`", f"Original key: `{key}`"):
            with self.subTest(text=text):
                (self.store / "experiments/trial.md").write_text(text)
                self.go(ticket)

    def test_cli_rejects_conflicting_turn_counts_before_dispatch(self) -> None:
        ticket = self.store / "request.json"
        ticket.write_text('{"kind":"fresh","stalled_turns":6,"stalled_turns":3}')
        with (patch("sys.argv", ["dispatch", str(ticket), "--run"]),
              patch.object(d, "dispatch", return_value={}) as send):
            with patch("sys.stderr"), self.assertRaises(SystemExit):
                d.main()
            send.assert_not_called()

    def test_fresh_pass_shares_the_challenge_budget_even_on_failure(self) -> None:
        ticket = self.fresh_ticket()
        self.worker.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            self.go(ticket)
        with self.assertRaisesRegex(ValueError, "prior failed"):
            self.go(ticket)
        with self.assertRaisesRegex(ValueError, "reserved"):
            self.go(dict(self.t, kind="challenge", stakes="Test an implication"))
        self.worker.assert_called_once()

    def test_worker_rejects_tool_events_even_on_success(self) -> None:
        model = d.ROUTES["challenge"][1]
        assert model is not None
        events = [{"type": "system", "subtype": "init", "model": model},
                  {"type": "tool_use", "name": "todo"},
                  {"type": "result", "exit_code": 0, "text": "Untrusted reply"}]
        result = subprocess.CompletedProcess([], 0, stdout="\n".join(map(json.dumps, events)))
        with patch.object(subprocess, "run", return_value=result) as run, self.assertRaises(ValueError):
            d.worker(model, "claim")
        argv = run.call_args.args[0]
        self.assertIn("--oneshot", argv)
        self.assertIn("--safe-mode", argv)
        self.assertNotIn("--resume", argv)

    def test_different_plans_can_seek_review_on_the_same_day(self) -> None:
        self.go(dict(self.t, kind="challenge", stakes="Review lemma"))
        self.plan.write_text("Next frozen plan")
        self.go(dict(self.t, kind="challenge", stakes="Review different lemma"))
        self.assertEqual(self.worker.call_count, 2)

    def test_review_has_no_turn_or_wall_time_budget(self) -> None:
        with (
            patch.object(subprocess, "run", side_effect=OSError) as run,
            self.assertRaises(OSError),
        ):
            model = d.ROUTES["extract"][1]
            assert model is not None
            d.worker(model, "excerpt")
        argv = run.call_args.args[0]
        self.assertNotIn("--run-budget", argv)
        self.assertIsNone(run.call_args.kwargs.get("timeout"))
        self.assertEqual(argv[argv.index("--max-turns") + 1], "0")
        self.assertEqual(argv[argv.index("--reasoning") + 1], "max")
        self.assertEqual(argv[argv.index("-t") + 1], "todo")

    def test_reuse_instead_of_second_dispatch(self) -> None:
        a = self.go()
        b = self.go()
        self.assertEqual(b["answer"], a["answer"])
        self.assertTrue(b["reused"])
        self.worker.assert_called_once()

    def test_fail_closed_on_worker_failure(self) -> None:
        self.worker.side_effect = ValueError("Unavailable")
        with self.assertRaises(ValueError):
            self.go()
        with self.assertRaises(ValueError):
            self.go()
        self.worker.assert_called_once()

    def test_no_unjustified_premium_worker(self) -> None:
        with self.assertRaises(ValueError):
            self.go(dict(self.t, kind="challenge"))
        self.worker.assert_not_called()

    def test_reserve_premium_separately(self) -> None:
        for i in range(3):
            self.plan.write_text(f"Plan {i}")
            self.go(dict(self.t, question=str(i)))
        self.plan.write_text("Fourth plan")
        self.assertEqual(self.go()["route"], "economy")
        premium = dict(
            self.t,
            kind="challenge",
            stakes="Committing days of compute to the wrong build",
        )
        self.assertEqual(self.go(premium)["route"], "premium-review")
        with self.assertRaises(ValueError):
            self.go(dict(premium, question="Another?"))

    def test_long_verified_worker_response_is_not_discarded(self) -> None:
        model = "gpt-6-luna"
        answer = "Detailed derivation. " * 200
        stream = "\n".join(json.dumps(e) for e in [dict(type="system", subtype="init", model=model),
                                                    dict(type="result", exit_code=0, text=answer)])
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 0, stdout=stream)):
            self.assertEqual(d.worker(model, "excerpt")["answer"], answer.strip())

    def test_new_extractions_allowed_but_existing_receipts_reused(self) -> None:
        first = self.go()
        self.assertEqual(first["plan_sha256"], d.plan_key(self.plan))
        extra = dict(self.t, source="Table 3", excerpt="Independent source.")
        self.assertTrue(self.go(extra)["new_child"])
        self.assertTrue(self.go(extra)["reused"])
        self.assertTrue(self.go()["reused"])
        self.plan.write_text("Next frozen plan")
        self.assertTrue(self.go()["reused"])
        later = self.go(dict(self.t, question="Which version?"))
        self.assertNotEqual(first["plan_sha256"], later["plan_sha256"])
        self.assertEqual(self.worker.call_count, 3)

    def test_failed_attempt_still_blocks_reroll(self) -> None:
        self.worker.side_effect = ValueError("failed")
        with self.assertRaisesRegex(ValueError, "failed"):
            self.go()
        with self.assertRaisesRegex(ValueError, "plan"):
            self.go(dict(self.t, question="Different wording"))
        self.worker.assert_called_once()

    def test_context_bound(self) -> None:
        with self.assertRaises(ValueError):
            self.go(dict(self.t, excerpt="X" * 13000))
        self.worker.assert_not_called()

    def test_usage_unknown_not_zero(self) -> None:
        self.assertIsNone(d.usage({}))
        self.assertIsNone(d.usage({"tokens": {"input": 0, "output": 0}}))
        buckets = {"input": 14, "cache_read": 4, "output": 2}
        self.assertEqual(d.usage({"tokens": buckets}), buckets)
