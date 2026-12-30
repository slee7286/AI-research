"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import hashlib

from research.tools import handoff

if __package__:
    from .handoff_fixture import HandoffFixture
else:
    from handoff_fixture import HandoffFixture


class Render(HandoffFixture):
    def test_planner_input_stays_bounded_as_history_grows(self) -> None:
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

    def test_decision_context_survives_long_notes_and_repeat_blocks(self) -> None:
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

    def test_dropping_a_context_slot_is_detected_offline(self) -> None:
        (self.lab / "README.md").write_text(self.decision_context().replace("- Lead:", "- Notes:"))
        with self.assertRaisesRegex(ValueError, "Lead"):
            handoff.check(self.lab)
