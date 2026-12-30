"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import json
from pathlib import Path
from unittest.mock import patch

from research.tools import handoff
from research.tools.models import Record

if __package__:
    from .handoff_fixture import HandoffFixture
else:
    from handoff_fixture import HandoffFixture


class Handoff(HandoffFixture):
    def test_grade_searches_and_publishes_one_successor(self) -> None:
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

    def test_pending_result_blocks_offline_check_and_retries_without_regrading(self) -> None:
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

    def test_archive_rename_retry_reuses_search_and_cleans_up(self) -> None:
        self.legacy_lab()
        initial = set(self.lab.iterdir())
        self.interrupt_archive_rename()
        pending = self.lab / ".handoff-pending.json"
        pending.write_text(json.dumps(json.loads(pending.read_bytes()), indent=4) + "\n")
        self.recover_legacy(pending)
        self.assertEqual(set(self.lab.iterdir()), initial)
        self.assertEqual(handoff.check(self.lab), "trace-state")

    def test_archive_rename_retry_rejects_changed_inputs(self) -> None:
        self.interrupt_archive_rename()
        for path in (self.receipt, self.lab / "README.md", self.plan):
            original = path.read_bytes()
            path.write_bytes(original + b"\n")
            with self.subTest(path=path), self.assertRaises(ValueError):
                handoff.complete(lab=self.lab, search=self.search)
            path.write_bytes(original)
        self.search.assert_called_once()
        self.assertFalse((self.archive / "control").exists())

    def test_partial_publish_resumes_once_without_another_search(self) -> None:
        self.legacy_lab()
        replace = Path.replace

        def interrupted(path: Path, target: Path) -> Path:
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

    def test_concurrent_edits_during_search_are_not_clobbered(self) -> None:
        def edit(_: str) -> Record:
            self.plan.write_text("Replacement by another editor.")
            return self.search.return_value

        with self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=edit)
        self.assertEqual(self.plan.read_text(), "Replacement by another editor.")
        self.assertFalse((self.archive / "control").exists())

    def test_plan_edit_after_index_replace_is_not_overwritten(self) -> None:
        self.edit_after_index_replace(self.plan)

    def test_grade_edit_after_index_replace_blocks_plan_publication(self) -> None:
        self.edit_after_index_replace(self.receipt)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_index_edit_after_archive_rename_is_not_overwritten(self) -> None:
        rename = Path.rename
        index = self.archive / "README.md"
        amended = index.read_bytes() + b"New notes\n"

        def edit(source: Path, target: Path) -> Path:
            published = rename(source, target)
            if target == self.archive / "control":
                index.write_bytes(amended)
            return published

        with patch.object(Path, "rename", edit), self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(index.read_bytes(), amended)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_existing_archive_or_symlink_is_never_overwritten(self) -> None:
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

    def test_early_crash_reuses_the_saved_decision(self) -> None:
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

    def test_edited_pending_is_not_published_or_removed(self) -> None:
        import os
        pending = self.lab / '.handoff-pending.json'
        link = os.link

        def change(source: Path, target: Path) -> None:
            link(source, target)
            if target == pending:
                pending.write_bytes(b'{"altered":true}')

        with patch('os.link', side_effect=change), self.assertRaises(ValueError):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertEqual(pending.read_bytes(), b'{"altered":true}')
        self.assertFalse((self.archive / 'control').exists())
