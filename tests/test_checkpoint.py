"""Exercise real commits, hooks and pushes against an isolated bare repository."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research.tools import checkpoint


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def repository(case: unittest.TestCase, root: Path) -> Path:
    clean = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    clean.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="file")
    for actor in ('AUTHOR', 'COMMITTER'):
        clean[f'GIT_{actor}_NAME'] = 'Lab test'
        clean[f'GIT_{actor}_EMAIL'] = 'lab@example.invalid'
    case.enterContext(patch.dict(os.environ, clean, clear=True))
    remote = root.parent / (root.name + ".git")
    git(root, "init", "-q", "-b", "main", "--template=")
    git(root, "init", "-q", "-b", "main", "--bare", "--template=", str(remote))
    git(root, "remote", "add", "origin", str(remote))
    (root / "Makefile").write_text("check:\n\t@test -f research/next.md\n")
    git(root, "add", "--", "Makefile", "research")
    git(root, "commit", "-qm", "Start a study")
    git(root, "push", "-qu", "origin", "main")
    return remote


class Checkpoint(unittest.TestCase):
    def setUp(self) -> None:
        temp = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(temp).resolve() / "work"
        self.tools = self.root / "research/tools"
        self.tools.mkdir(parents=True)
        self.plan = self.root / "research/next.md"
        self.plan.write_text("<!-- study: probe -->\n")
        self.remote = repository(self, self.root)
        self.base = git(self.root, "rev-parse", "HEAD")
        self.file = self.tools / "measure.py"
        self.file.write_text("# Independent measurement\n")
        self.name = "research/tools/measure.py"

    def publish(self, *paths: str) -> str:
        return checkpoint.publish(self.root, "Measure the frozen input", list(paths) or [self.name])

    def test_remote_check_requires_public_lab_origin(self) -> None:
        url = 'https://github.com/slee7286/AI-research.git'
        with patch.object(checkpoint.subprocess, 'check_output', return_value='PUBLIC\n') as gh:
            checkpoint.require_public_origin(url)
            with self.assertRaisesRegex(ValueError, 'origin'):
                checkpoint.require_public_origin('https://github.com/slee7286/unrelated.git')
            for visibility in ('PRIVATE', 'INTERNAL', ''):
                gh.return_value = visibility + '\n'
                with self.subTest(visibility=visibility), self.assertRaisesRegex(ValueError, 'public'):
                    checkpoint.require_public_origin(url)

    def test_only_reviewed_files_reach_origin_and_repeating_is_a_noop(self) -> None:
        (self.root / "notes").write_text("user index\n")
        git(self.root, "add", "notes")
        (self.root / "notes").write_text("user worktree\n")
        (self.tools / "other.py").write_text("# unrelated\n")
        self.publish()
        tip = git(self.remote, "rev-parse", "main")
        self.assertNotEqual(tip, self.base)
        self.assertEqual(tip, git(self.root, "rev-parse", "HEAD"))
        self.assertEqual(git(self.remote, "diff", "--name-only", self.base, tip), self.name)
        self.assertEqual(git(self.root, "show", ":notes"), "user index")
        self.assertEqual((self.root / "notes").read_text(), "user worktree\n")
        self.assertFalse(git(self.root, "status", "--short", "--", self.name))
        self.publish()
        self.assertEqual(git(self.root, "rev-parse", "HEAD"), tip)
        self.file.unlink()
        self.publish()
        self.assertEqual(git(self.remote, "diff", "--name-status", tip, "main"), "D\t" + self.name)

    def test_wrong_branch_foreign_commit_or_overlapping_index_stops_before_commit(self) -> None:
        git(self.root, "switch", "-qc", "work")
        with self.assertRaisesRegex(ValueError, "main"):
            self.publish()
        git(self.root, "switch", "-q", "main")
        git(self.root, "add", self.name)
        self.file.write_text("# additional edit\n")
        with self.assertRaisesRegex(ValueError, "staged"):
            self.publish()
        self.assertEqual(git(self.root, "show", ":" + self.name), "# Independent measurement")
        git(self.root, "commit", "-qm", "Unpublished change")
        with self.assertRaisesRegex(ValueError, "origin/main"):
            self.publish()
        self.assertEqual(git(self.remote, "rev-parse", "main"), self.base)

    def test_theory_source_not_downloaded_papers(self) -> None:
        for name in ('proof.tex', 'sources.bib', 'Lemma.lean'):
            (self.tools / name).write_text('test\n')
            checkpoint.review_path(self.root, 'research/tools/' + name)
        for name in ('paper.pdf', 'library.sqlite3'):
            (self.tools / name).write_bytes(b'test')
            with self.assertRaises(ValueError):
                checkpoint.review_path(self.root, 'research/tools/' + name)

    def test_unsafe_paths_are_never_pathspecs(self) -> None:
        (self.tools / "link.py").symlink_to(self.file)
        (self.tools / "large.bin").write_bytes(bytes(2_000_000))
        for path in (".", ":(glob)**", "research/tools", "research/tools/link.py", "research/tools/large.bin",
                     "research/../Makefile", "research/tools/.env", "research/tools/credentials.json",
                     "build/phase.json", "data/enwik9", str(self.file)):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.publish(path)
        self.assertFalse(git(self.root, "diff", "--cached", "--name-only"))
        self.assertEqual(git(self.root, "rev-parse", "HEAD"), self.base)

    def test_checks_run_against_only_the_candidate_tree(self) -> None:
        (self.root / "Makefile").write_text("check:\n\t@test -f research/tools/measure.py\n")
        with self.assertRaisesRegex(ValueError, "make check"):
            self.publish("Makefile")
        self.assertFalse(git(self.root, "diff", "--cached", "--name-only"))
        self.assertEqual(git(self.root, "rev-parse", "HEAD"), self.base)
        self.publish("Makefile", self.name)
        self.assertNotEqual(git(self.remote, "rev-parse", "main"), self.base)

    def test_lost_remote_confirmation_does_not_duplicate_or_repush(self) -> None:
        with (
            patch.object(checkpoint, "remote_tip", return_value=self.base),
            self.assertRaisesRegex(ValueError, "did not confirm"),
        ):
            self.publish()
        tip = git(self.remote, "rev-parse", "main")
        self.assertNotEqual(tip, self.base)
        hook = self.root / ".git/hooks/pre-push"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        self.assertEqual(checkpoint.retry(self.root), tip)
        self.assertEqual(git(self.remote, "rev-parse", "main^"), self.base)

    def test_rejected_push_retries_only_the_recorded_commit(self) -> None:
        hook = self.remote / "hooks/pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        with self.assertRaisesRegex(ValueError, "retry"):
            self.publish()
        rejected = git(self.root, "rev-parse", "HEAD")
        self.assertNotEqual(rejected, self.base)
        self.assertEqual(git(self.remote, "rev-parse", "main"), self.base)
        hook.unlink()
        self.file.write_text("# newer work\n")
        checkpoint.retry(self.root)
        self.assertEqual(git(self.remote, "rev-parse", "main"), rejected)
        self.assertEqual(git(self.remote, "show", "main:" + self.name), "# Independent measurement")
        self.assertEqual(git(self.root, "diff", "--name-only"), self.name)
        with self.assertRaisesRegex(ValueError, "no pending"):
            checkpoint.retry(self.root)

    def test_pending_marker_cannot_be_a_link(self) -> None:
        pending = self.root / '.git/research-push.pending'
        external = self.root / 'untrusted'
        external.write_text(self.base + '\n')
        pending.symlink_to(external)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            checkpoint.retry(self.root)
        self.assertTrue(pending.is_symlink())

    def test_concurrent_checkpoint_is_excluded(self) -> None:
        with checkpoint.locked(self.root), self.assertRaises(BlockingIOError):
            checkpoint.retry(self.root)

    def test_head_match_uses_one_tree_snapshot_and_exact_blob(self) -> None:
        name = 'research/next.md'
        with patch.object(checkpoint, 'git', wraps=checkpoint.git) as run:
            self.assertTrue(checkpoint.head_matches(self.root, name, self.plan.read_bytes()))
            self.assertEqual(run.call_count, 2)
        self.assertFalse(checkpoint.head_matches(self.root, name, self.plan.read_bytes() + b' '))
        with self.assertRaisesRegex(ValueError, 'missing'):
            checkpoint.head_matches(self.root, 'research/absent.md', b'')
