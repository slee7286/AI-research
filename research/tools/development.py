"""Offline engineering entry points. No study, provider or remote operations."""

from __future__ import annotations

import argparse
from collections.abc import Callable
import cProfile
from functools import partial
import os
from pathlib import Path
import sqlite3
from statistics import median
import subprocess
import tempfile
import time
from time import perf_counter
from typing import ParamSpec, TypeVar
import unittest
from unittest.mock import patch

from . import committee, handoff, literature, planning, study
from .models import Record
from .common import ROOT, need
from .metrics import Metric, Sample

FAST = ('architecture', 'models', 'formal', 'literature', 'publication', 'render',
        'planning', 'coordinator', 'committee', 'metrics')


def tests(fast: bool) -> bool:
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    patterns = [f'test_{module}.py' for module in FAST] if fast else ['test*.py']
    for pattern in patterns:
        group = loader.discover('tests', pattern=pattern)
        need(group.countTestCases(), f'empty test group: {pattern}')
        suite.addTests(group)
    start = perf_counter()
    result = unittest.TextTestRunner().run(suite)
    if os.environ.get('AI_RESEARCH_METRICS') == '1':
        sample = Sample()
        sample.counts[Metric.TESTS] = result.testsRun
        sample.seconds[Metric.TESTS] = perf_counter() - start
        sample.save()
    return result.wasSuccessful()


P = ParamSpec('P')
T = TypeVar('T')


def suite_cost() -> bool:
    """Count parent-Python Git calls and fsync time, never arguments or output."""
    git: list[float] = []
    sync: list[float] = []

    def instrument(fn: Callable[P, T], durations: list[float]) -> Callable[P, T]:
        def timed(*args: P.args, **kwargs: P.kwargs) -> T:
            start = perf_counter()
            try:
                return fn(*args, **kwargs)
            finally:
                command = args[0] if args else None
                if durations is sync or (isinstance(command, (list, tuple)) and command and command[0] == 'git'):
                    durations.append(perf_counter() - start)
        return timed

    with patch.object(subprocess, 'run', instrument(subprocess.run, git)), \
         patch.object(os, 'fsync', instrument(os.fsync, sync)):
        start = perf_counter()
        ok = tests(False)
        print(f'suite={perf_counter() - start:.3f}s git={len(git)} {sum(git):.3f}s '
              f'fsync={len(sync)} {sum(sync):.3f}s')
        return ok


def simulate(limit: int) -> None:
    """Journal overhead plus four fixed, artificial I/O intervals; no Director."""
    def invoke(role: str) -> Record:
        time.sleep(0.05)
        return {'role': role}

    def validate(role: str, row: Record) -> None:
        need(row == {'role': role}, 'simulation identity mismatch')

    with tempfile.TemporaryDirectory() as tmp:
        journal = planning.Journal(Path(tmp).resolve(), {}, lambda: None)
        tasks = [planning.Task(role, role, invoke, partial(validate, role)) for role in committee.ROLES]
        need(list(journal.run_all(tasks, limit)) == list(committee.ROLES), 'unexpected role order')


def measure(label: str, operation: Callable[[], object], repeat: int) -> None:
    times = []
    for _ in range(repeat + 1):
        start = perf_counter()
        operation()
        times.append((perf_counter() - start) * 1000)
    print(f'{label}: first={times[0]:.3f} ms warm_median={median(times[1:]):.3f} ms n={repeat}')


def benchmark(repeat: int, profile: bool) -> None:
    need(repeat > 0, 'repeat must be positive')
    print('In-process calls; OS cache not flushed. No model, index build or remote.')
    measure('archive', handoff.check, repeat)
    measure('preflight', study.preflight, repeat)
    if (literature.STORE / 'index.sqlite3').is_file():
        measure('fts5', lambda: literature.search(literature.STORE, 'stability AND generalization', 5), repeat)
    else:
        print('fts5: no local index; not measured')
    if profile:
        profiler = cProfile.Profile()
        profiler.runcall(study.preflight)
        rows = sorted(profiler.getstats(), key=lambda row: row.inlinetime, reverse=True)
        # No raw profiles, paths or arguments. Only implementation function names.
        for row in rows:
            if not isinstance(row.code, str) and Path(row.code.co_filename).parent == Path(__file__).parent:
                print(f'{row.code.co_name}: calls={row.callcount} self={row.inlinetime:.6f} s')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('test', 'test-fast', 'benchmark'))
    parser.add_argument('--repeat', type=int, default=7)
    parser.add_argument('--profile', action='store_true')
    parser.add_argument('--simulate', action='store_true', help='time synthetic 50 ms advisory roles')
    parser.add_argument('--suite-cost', action='store_true', help='run and instrument the offline test suite')
    args = parser.parse_args()
    try:
        need(Path.cwd() == ROOT, 'run from the repository root')
        if args.action == 'benchmark':
            benchmark(args.repeat, args.profile)
            if args.simulate:
                for limit in (1, 2, 4):
                    measure(f'simulated 4 x 50 ms, jobs={limit}', partial(simulate, limit), args.repeat)
            if args.suite_cost and not suite_cost():
                parser.exit(1)
        elif not tests(args.action == 'test-fast'):
            parser.exit(1)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'Engineering check blocked: {exc}\n')


if __name__ == '__main__':
    main()
