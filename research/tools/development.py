"""Offline engineering entry points. No study, provider or remote operations."""

from __future__ import annotations

import argparse
from collections.abc import Callable
import cProfile
import os
from pathlib import Path
import sqlite3
from statistics import median
from time import perf_counter
import unittest

from . import handoff, literature, study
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
    args = parser.parse_args()
    try:
        need(Path.cwd() == ROOT, 'run from the repository root')
        if args.action == 'benchmark':
            benchmark(args.repeat, args.profile)
        elif not tests(args.action == 'test-fast'):
            parser.exit(1)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'Engineering check blocked: {exc}\n')


if __name__ == '__main__':
    main()
