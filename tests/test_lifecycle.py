"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import json
from unittest.mock import patch

from research.tools import handoff

if __package__:
    from .handoff_fixture import HandoffFixture
    from .test_checkpoint import git
else:
    from handoff_fixture import HandoffFixture
    from test_checkpoint import git


class Lifecycle(HandoffFixture):
    def test_preregistration_code_and_closeout_are_separate_checked_pushes(self) -> None:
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

    def test_hand_grade_git_failure_does_not_require_repeating_search(self) -> None:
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

    def test_uncommitted_lab_baseline_cannot_be_swept_into_an_experiment(self) -> None:
        from research.tools import checkpoint, study

        token = study.active(lab=self.lab)
        self.plan.unlink()
        remote = self.git_lab()
        self.plan.write_bytes(self.original)
        with self.assertRaisesRegex(ValueError, "baseline"):
            checkpoint.save(token, "Review control", ["research/README.md"], lab=self.lab)
        self.assertEqual(git(remote, "rev-list", "--count", "main"), "1")

    def test_grading_command_does_not_close_a_proposal(self) -> None:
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
