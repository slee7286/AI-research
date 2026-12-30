"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import handoff
from research.tools.models import Record

if __package__:
    from .test_checkpoint import repository
else:
    from test_checkpoint import repository


class HandoffFixture(unittest.TestCase):
    def setUp(self) -> None:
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
        self.result: Record = {
            "plan_sha256": hashlib.sha256(self.original).hexdigest(),
            "verdict": "reject",
            "finding": "The control diverged before the last byte.",
            "offset": 17,
        }
        self.proposal: Record = {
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

    def git_lab(self) -> Path:
        self.enterContext(patch.object(handoff, "LAB", self.lab))
        return repository(self, self.lab.parent)

    def legacy_lab(self) -> None:
        (self.lab / "README.md").write_text(self.decision_context())
        (self.studies / "control.md").write_text(f"control:{self.result['plan_sha256']}")
        (self.studies / "README.md").write_text("[Control](control.md)\n")
        self.result.update(evidence_level="comparative", evidence="Trace", limitation="One input",
                           reversal="Matching states", ai_use="Review", paper_delta="None", cost="1 min")
        self.git_lab()

    def planner_events(self, proposal: Record) -> list[Record]:
        from research.tools import next_search

        events: list[Record] = [{"subtype": "init", "model": next_search.MODEL}]
        for row in self.search.return_value["queries"]:
            call = {"name": "web_search", "tool_call_id": row["query"]}
            events.append(dict(call, type="tool_use", input={"query": row["query"], "limit": 2}))
            hits = {"web": [{"url": u} for u in row["urls"]]}
            events.append(dict(call, type="tool_result", output=json.dumps({"success": True, "data": hits})))
        events.append({"type": "result", "exit_code": 0, "text": json.dumps(proposal)})
        return events

    def interrupt_archive_rename(self) -> None:
        with (
            patch.object(Path, "rename", side_effect=OSError("archive interrupted")),
            self.assertRaisesRegex(OSError, "archive interrupted"),
        ):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertFalse((self.archive / "control").exists())
        self.assertEqual(self.plan.read_bytes(), self.original)

    def recover_legacy(self, decision: Path) -> None:
        from research.tools import study

        grade, saved = self.receipt.read_bytes(), decision.read_bytes()
        with patch.object(handoff, "ROOT", self.lab.parent):
            self.assertIn("RECOVER grade only", study.cycle(self.lab))
            self.assertEqual(handoff.complete(lab=self.lab, search=self.search), "trace-state")
        self.assertEqual(self.receipt.read_bytes(), grade)
        self.assertEqual((self.archive / "control/decision.json").read_bytes(), saved)
        self.search.assert_called_once()

    def edit_after_index_replace(self, path: Path) -> None:
        self.receipt.write_text(json.dumps(self.result))
        replace = Path.replace
        amended = path.read_bytes() + b"\n"

        def edit(source: Path, target: Path) -> Path:
            published = replace(source, target)
            if target == self.archive / "README.md":
                path.write_bytes(amended)
            return published

        with patch.object(Path, "replace", edit), self.assertRaises(ValueError):
            handoff.complete(lab=self.lab, search=self.search)
        self.assertEqual(path.read_bytes(), amended)

    def decision_context(self) -> str:
        return """## Decision context

- Control: Donor only
- Claim: Old threshold
- Venue: Abstract pending
- Lead: [Test the smaller container](https://example.org/path)
- Blocker: Need emitted lengths
- Counterevidence: Prior reset mismatch
"""
