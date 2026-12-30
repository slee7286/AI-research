"""Test, commit and push one reviewed experiment milestone, never the whole checkout."""

from __future__ import annotations

from collections.abc import Iterator

import argparse
import fcntl
import os
import re
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

from .metrics import Metric, measured
from .common import ROOT, need, sha, trial_matches

MAIN = "refs/heads/main"
LAB = ROOT / "research"
PLAN = "research/next.md"
from .gitops import LEDGER as LEDGER, git as git
from . import history
from .common import install, local, sync_directory
from .models import encode
from .portfolio import BACKLOG
from .render import entry
INDEX = "research/experiments/archive/README.md"


@contextmanager
def locked(root: Path) -> Iterator[Path]:
    need(not any(os.getenv(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")),
         "use the checkout's own Git directory and index")
    paths = git(root, "rev-parse", "--show-toplevel", "--absolute-git-dir").split("\n")
    need(len(paths) == 2 and paths[0] == str(root), "not the lab checkout")
    directory = Path(paths[1])
    fd = os.open(directory, os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            refs = git(root, "rev-parse", "--symbolic-full-name", "HEAD", "@{upstream}")
        except ValueError as exc:
            raise ValueError("expected main tracking origin/main") from exc
        need(refs == MAIN + "\nrefs/remotes/origin/main", "expected main tracking origin/main")
        url = git(root, "remote", "get-url", "--push", "--all", "origin")
        need("\n" not in url and url == git(root, "remote", "get-url", "origin"),
             "expected one matching fetch and push destination")
        need(not any((directory / name).exists() for name in (
            "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-apply", "rebase-merge",
        )), "finish the existing Git operation first")
        yield local(directory / "research-push.pending")
    finally:
        os.close(fd)


def remote_tip(root: Path) -> str:
    row = git(root, "ls-remote", "--exit-code", "origin", MAIN)
    return row.split("\t")[0]


def require_public_origin(url: str) -> None:
    # Offline rehearsals use only an absolute local bare repository.
    if os.environ.get("GIT_ALLOW_PROTOCOL") == "file" and Path(url).is_absolute():
        return
    repo = "slee7286/AI-research"
    need(url in (f"https://github.com/{repo}.git", f"git@github.com:{repo}.git"),
         "unexpected research origin; refusing to publish")
    visibility = subprocess.check_output(
        ["gh", "repo", "view", f"github.com/{repo}", "--json", "visibility", "--jq", ".visibility"],
        text=True, timeout=25,
    )
    need(visibility.strip() == "PUBLIC", "research origin must be public")


def push(root: Path, pending: Path) -> str:
    tip = pending.read_text().strip()
    need(re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", tip), "invalid pending checkpoint identity")
    need(tip == git(root, "rev-parse", "HEAD"), "HEAD changed since the pending checkpoint")
    try:
        remote = remote_tip(root)
        if remote != tip:
            need(remote == git(root, "rev-parse", "HEAD^"), "origin/main moved; reconcile manually")
            require_public_origin(git(root, "remote", "get-url", "--push", "--all", "origin"))
            git(root, "push", "--no-follow-tags", "--recurse-submodules=no", "origin", f"{tip}:{MAIN}")
            need(remote_tip(root) == tip, "origin/main did not confirm this checkpoint")
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f"{exc}; checkpoint saved locally, run python3 -m research.tools.checkpoint retry") from exc
    pending.unlink()
    sync_directory(pending.parent)
    return tip


@measured(Metric.COMMAND)
def retry(root: Path) -> str:
    with locked(root) as pending:
        need(pending.is_file(), "no pending checkpoint push")
        return push(root, pending)


def review_path(root: Path, path: str) -> None:
    need(re.fullmatch(r"(?:research|tests)/(?:[a-zA-Z0-9_][\w.-]*/)*[a-zA-Z0-9_][\w.-]*|README\.md|Makefile", path),
         f"expected a literal project file: {path}")
    file = root / path
    need(not re.search(r"credential|secret|password|private[-_]?key|\.env\b", path, re.IGNORECASE)
         and (path == "Makefile" or file.suffix in {
             ".md", ".py", ".tex", ".bib", ".lean", ".cpp", ".hpp", ".inc", ".sh", ".patch", ".json", ".tsv", ".bin",
         }), f"not a research source or receipt: {path}")
    need(file.resolve() == file, f"unexpected symlink: {path}")
    if file.exists():
        need(file.is_file() and file.stat().st_size <= 1_048_576, f"not a small file: {path}")
    else:
        need(git(root, "ls-files", "--", path) == path, f"not a tracked deletion: {path}")


def check_candidate(root: Path, index: Path, folder: Path) -> None:
    # A green dirty worktree can hide an unstaged dependency. Test exactly what will ship.
    folder.mkdir()
    git(root, "checkout-index", "--all", f"--prefix={folder}/", index=index)
    result = subprocess.run(
        ["make", "--no-print-directory", "check"], cwd=folder, capture_output=True, check=False,
    )
    if result.returncode:
        log = (result.stdout + result.stderr).decode(errors="replace")
        raise ValueError("candidate failed make check:\n" + log[-2000:])


@measured(Metric.COMMAND)
def publish(root: Path, subject: str, paths: list[str]) -> str:
    """Leave unrelated files and the user's index intact. Never push an existing local lead."""
    need(paths and subject.strip() and subject.isprintable() and len(subject) <= 120,
         "supply a short subject and the exact files for one checkpoint")
    for path in paths:
        review_path(root, path)
    with locked(root) as pending, tempfile.TemporaryDirectory() as tmp:
        need(not pending.exists(), "run python3 -m research.tools.checkpoint retry first")
        base = git(root, "rev-parse", "HEAD")
        need(not git(root, "diff", "--cached", "--name-only", "--", *paths),
             "selected files have staged work; reconcile it first")
        need(remote_tip(root) == base, "HEAD differs from origin/main; reconcile before checkpointing")
        index = Path(tmp) / "index"
        git(root, "read-tree", base, index=index)
        git(root, "add", "-A", "--", *paths, index=index)
        changed = git(root, "diff", "--cached", "--name-only", "--no-renames", base, index=index)
        if not changed:
            return base
        files = changed.splitlines()
        need(set(files) <= set(paths), "unreviewed files in checkpoint")
        for path in files:
            if re.fullmatch(r'research/proofs/[A-Z][A-Za-z0-9]*/(?:Statement\.lean|Proof\.lean|freeze\.json|audit\.json)', path):
                need(not git(root, 'ls-tree', '--name-only', base, '--', path),
                     'frozen formal record: create a new claim instead')
        # Frozen plans may have CRLF; unified diffs require blank context lines with a space.
        editable = [p for p in files if not p.endswith(".patch")
                    and not re.fullmatch(r"research/experiments/archive/[^/]+/next\.md", p)]
        if editable:
            git(root, "diff", "--cached", "--check", base, "--", *editable, index=index)
        tree = git(root, "write-tree", index=index)
        check_candidate(root, index, Path(tmp) / "candidate")
        need(not git(root, "diff", "--name-only", "--", *paths, index=index), "files changed during check")
        need(git(root, "rev-parse", "HEAD") == base and git(root, "branch", "--show-current") == "main",
             "checkout changed during check")
        git(root, "commit", "-qm", subject, index=index)
        tip, _, identity = git(root, "show", "-s", "--format=%H %P %T", "HEAD").partition(" ")
        need(identity == f"{base} {tree}",
             "commit does not match the checked tree; inspect locally")
        need(not git(root, "diff", "--cached", "--name-only", base, "--", *paths),
             "index changed during commit; inspect locally")
        git(root, "restore", "--staged", f"--source={tip}", "--", *files)
        install(pending, (tip + "\n").encode())
        return push(root, pending)


def head_matches(root: Path, path: str, content: bytes) -> bool:
    row = git(root, "ls-tree", "-z", "HEAD", "--", path)
    metadata, _, name = row.partition("\t")
    need(name == path + "\0" and metadata.startswith(("100644 blob ", "100755 blob ")),
         f"{path} is missing from the committed baseline; review prior work separately")
    return metadata.split()[-1] == git(root, "hash-object", "--stdin", stdin=content)


def save(token: str, subject: str, paths: list[str], *, lab: Path=LAB) -> str:
    history.active(token, lab=lab)
    need(head_matches(lab.parent, PLAN, (lab / "next.md").read_bytes()),
         "commit the frozen plan baseline before checkpointing")
    need(all(p != PLAN and not p.startswith("research/experiments/archive/") for p in paths),
         "only closeout may publish the plan or archive")
    return publish(lab.parent, subject, paths)


def register(token: str, *, lab: Path=LAB) -> str:
    name = history.active(token, lab=lab).split(":")[0]
    trial = f"research/experiments/{name}.md"
    need(trial_matches((lab.parent / trial).read_text(), token), "record the frozen key in the trial")
    need(f"]({name}.md)" in (lab.parent / LEDGER).read_text(), "link the trial in the ledger")
    need(not git(lab.parent, "status", "--porcelain", "--", "research/README.md", INDEX),
         "the handoff or archive already has edits; reconcile before registering")
    return save(token, f"Preregister {name}", [trial, LEDGER], lab=lab)


def close(token: str, *, lab: Path=LAB) -> str:
    """Publish an already validated rollover. Never measure, grade or search here."""
    history.verify(token, lab=lab)
    root = lab.parent
    name = token.split(":")[0]
    trial = f"research/experiments/{name}.md"
    folder = f"research/experiments/archive/{name}"
    result, decision = history.read_archive(root / folder)
    files = [PLAN, INDEX, f"{folder}/next.md", f"{folder}/decision.json",
             f"research/experiments/{name}-result.json", LEDGER, "research/README.md"]
    if "backlog_sha256" in decision:
        backlog = local(lab / BACKLOG)
        need(sha(backlog.read_bytes()) == decision["backlog_sha256"], "backlog changed after grading")
        files.append(str(backlog.relative_to(root)))
    if (root / trial).exists():
        files.append(trial)
    if not head_matches(root, PLAN, (root / PLAN).read_bytes()):
        need(head_matches(root, PLAN, (root / folder / "next.md").read_bytes()),
             "the archived plan is not the committed baseline")
        line = entry(name, result, decision).encode()
        index = (root / INDEX).read_bytes()
        need(index.endswith(line) and head_matches(root, INDEX, index[:-len(line)]),
             "unexpected archive index edits")
        if not git(root, "ls-files", "--", trial):
            need(not git(root, "status", "--porcelain", "--", trial, LEDGER, "research/README.md"),
                 "unregistered study has additional edits; review them separately")
        grades, _, _ = history.history(lab, decision["proposal"]["study"])
        sources = [(lab / "README.md").read_text(), (root / LEDGER).read_text(), grades[:-1]]
        need(sha(encode(sources)) == decision["sources_sha256"], "handoff changed after grading")
    else:
        need(not git(root, "status", "--porcelain", "--", *files), "already committed; unexpected edits")
    return publish(root, f"Record {name}: {result['verdict']} and advance the plan", files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("register").add_argument("key")
    milestone = commands.add_parser("save")
    milestone.add_argument("key")
    milestone.add_argument("subject")
    milestone.add_argument("paths", nargs="+")
    commands.add_parser("close").add_argument("key")
    commands.add_parser("retry")
    args = parser.parse_args()
    try:
        if args.action == "register":
            register(args.key)
        elif args.action == "save":
            save(args.key, args.subject, args.paths)
        elif args.action == "close":
            close(args.key)
        else:
            retry(ROOT)
        print("Checkpoint verified on origin/main.")
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"Checkpoint blocked: {exc}\n")
