"""Replay the tracked evidence in place without a planner or a writable checkout."""

import unittest
import hashlib
import json
from unittest.mock import patch

from research.tools import handoff, planning, study
from research.tools.common import sha


if __package__:
    from .handoff_fixture import HandoffFixture
    from .test_checkpoint import git, repository
else:
    from handoff_fixture import HandoffFixture
    from test_checkpoint import git, repository


class Compatibility(unittest.TestCase):
    def test_every_successor_matches_its_published_bytes(self) -> None:
        lab = handoff.LAB
        archive = lab / 'experiments/archive'
        names = handoff.indexed_names((archive / 'README.md').read_text())
        versions = set()
        with patch('subprocess.run', side_effect=AssertionError('not offline')):
            for i, name in enumerate(names):
                with self.subTest(name=name):
                    result, decision = handoff.read_archive(archive / name)
                    versions.add(decision.get('routing_version'))
                    following = archive / names[i + 1] if i + 1 < len(names) else lab
                    self.assertEqual(handoff.render(result, decision['proposal']),
                                     (following / 'next.md').read_bytes())
            self.assertTrue({1, 2} <= versions)

    def test_frozen_key_includes_line_endings(self) -> None:
        plan = (handoff.LAB / 'next.md').read_bytes()
        self.assertEqual(study.active(), handoff.study(plan) + ':' + sha(plan))
        self.assertNotEqual(sha(plan), sha(plan + b'\n'))

    def test_distinct_wire_encodings(self) -> None:
        row = {'z': 'ø', 'a': True}
        self.assertEqual(handoff.encode(row), b'{\n  "z": "\\u00f8",\n  "a": true\n}\n')
        self.assertEqual(planning.canonical(row), b'{"a":true,"z":"\\u00f8"}')


class History(HandoffFixture):
    def test_duplicate_keys_rejected_in_history_and_hash_matching_archive(self) -> None:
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

    def test_repeatable_cycle_is_offline_and_never_embeds_proposal_instructions(self) -> None:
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

    def test_cycle_prioritizes_push_and_pending_grade_over_work(self) -> None:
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

    def test_cycle_stops_on_plan_edits_even_when_committed(self) -> None:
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

    def test_pilot_counts_selected_plans_not_prompts_or_old_grades(self) -> None:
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

    def test_archive_drift_or_detached_result_invalidates_the_chain(self) -> None:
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

    def test_one_study_contract_is_not_satisfied_by_a_green_checkout(self) -> None:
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

    def test_renaming_the_plan_cannot_hide_a_pending_result(self) -> None:
        self.receipt.write_text(json.dumps(self.result))
        self.plan.write_bytes(self.original.replace(b"control", b"silent-skip"))
        with self.assertRaisesRegex(ValueError, "unarchived"):
            handoff.check(self.lab)

    def test_replay_rejects_symlinked_archive_children(self) -> None:
        handoff.complete(self.result, lab=self.lab, search=self.search)
        folder = self.archive / 'control'
        for path in (folder / 'decision.json', folder / 'next.md', self.receipt, folder):
            saved = self.lab / 'outside'
            path.rename(saved)
            path.symlink_to(saved)
            with self.subTest(path=path), self.assertRaises((ValueError, OSError)):
                handoff.check(self.lab)
            path.unlink()
            saved.rename(path)
