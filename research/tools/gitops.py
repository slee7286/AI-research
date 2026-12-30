"""Literal-path Git transport shared by evidence readers and checkpoints."""

import os
import subprocess
from pathlib import Path

from .common import need
from .metrics import Metric, measured

LEDGER = "research/experiments/README.md"


@measured(Metric.GIT)
def git(root: Path, *args: str, index: Path | None = None, stdin: bytes | None = None) -> str:
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    if index is not None:
        env["GIT_INDEX_FILE"] = str(index)
    result = subprocess.run(
        ["git", "--literal-pathspecs", *args], cwd=root, env=env,
        capture_output=True, input=stdin, timeout=60, check=False,
    )
    # Git's diagnostics may repeat credentials embedded in a remote URL.
    need(result.returncode == 0, f"git {args[0]} failed; check the repository and origin")
    return result.stdout.decode().rstrip("\n")
