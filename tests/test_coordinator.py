"""Fault injection for the reservation owner. No subprocess or real provider."""

import json
import os
import tempfile
import unittest

from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path
from threading import Barrier, Event, Lock, get_ident
from unittest.mock import Mock, patch

from research.tools import planning
from research.tools.common import sha
from research.tools.models import Invocation, Record


class Coordinator(unittest.TestCase):
    roles = ('explorer', 'creative', 'adversary', 'literature')

    def setUp(self) -> None:
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.owner = get_ident()
        self.bound = {'plan_sha256': 'c' * 64}
        self.guard = Mock(side_effect=self.coordinator_only)
        self.enterContext(patch.dict(os.environ, AI_RESEARCH_ACK_INTERRUPTED=''))
        self.enterContext(patch('builtins.print'))

    def coordinator_only(self, *_: object) -> None:
        self.assertEqual(get_ident(), self.owner)

    def journal(self) -> planning.Journal:
        return planning.Journal(self.folder, self.bound, self.guard)

    def tasks(self, invoke: Invocation) -> list[planning.Task]:
        return [planning.Task(role, role, invoke, self.coordinator_only) for role in self.roles]

    def test_outstanding_reservations_do_not_collide(self) -> None:
        journal = self.journal()
        paths = {journal.reserve(role, role) for role in self.roles}
        self.assertEqual(len(paths), 4)
        self.assertTrue(all(path.is_file() for path in paths))
        self.assertEqual([r['kind'] for r in self.journal().history], ['interrupted'] * 4)

    def test_default_and_invalid_configuration(self) -> None:
        os.environ.pop('AI_RESEARCH_PLANNER_JOBS', None)
        self.assertEqual(planning.jobs(), 1)
        for setting in ('0', '-1', '5', '', '2.0', ' 2', '02'):
            with patch.dict(os.environ, AI_RESEARCH_PLANNER_JOBS=setting), self.assertRaises(ValueError):
                planning.jobs()
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_bounded_overlap_order_and_coordinator_ownership(self) -> None:
        for jobs in (1, 2, 4):
            with self.subTest(jobs=jobs):
                folder = self.folder / str(jobs)
                journal = planning.Journal(folder, self.bound, self.guard)
                gate = Barrier(jobs, timeout=5)
                lock = Lock()
                release = Event()
                active = peak = 0
                completed = []

                def invoke(role: str) -> Record:
                    nonlocal active, peak
                    reservations = [json.loads(p.read_bytes()) for p in folder.iterdir()
                                    if p.is_file() and not p.suffix]
                    self.assertEqual(sum(r['role'] == role for r in reservations), 1)
                    with lock:
                        active += 1
                        peak = max(active, peak)
                    gate.wait()
                    if jobs > 1 and role == self.roles[0]:
                        self.assertTrue(release.wait(5))
                    with lock:
                        active -= 1
                        completed.append(role)
                        if role == self.roles[1]:
                            release.set()
                    return {'role': role}

                result = journal.run_all(self.tasks(invoke), jobs)
                self.assertEqual(tuple(result), self.roles)
                self.assertEqual(peak, jobs)
                self.assertEqual(len({row['attempt'] for row in journal.history}), 4)
                if jobs > 1:
                    self.assertLess(completed.index('creative'), completed.index('explorer'))
                replay = planning.Journal(folder, self.bound, self.guard)
                self.assertEqual(replay.run_all(self.tasks(Mock(side_effect=AssertionError)), 1), result)

    def test_fatal_drains_peer_stops_batch_and_sequential_resume_reuses_it(self) -> None:
        gate = Barrier(2, timeout=5)
        calls = []

        def invoke(role: str) -> Record:
            calls.append(role)
            gate.wait()
            if role == 'explorer':
                raise planning.Failure('research_decision', 'decline')
            return {'valid': True}

        with self.assertRaisesRegex(ValueError, 'decline'):
            self.journal().run_all(self.tasks(invoke), 2)
        self.assertCountEqual(calls, self.roles[:2])
        journal = self.journal()
        self.assertEqual(len(journal.history), 2)
        self.assertEqual(set(journal.cache), {'creative'})
        resume = Mock(return_value={})
        reports = journal.run_all(self.tasks(resume), 1)
        self.assertEqual(reports['creative'], {'valid': True})
        self.assertEqual([c.args[0] for c in resume.call_args_list], ['explorer', 'adversary', 'literature'])

    def test_long_retry_after_survives_later_success_and_reentry(self) -> None:
        gate = Barrier(2, timeout=5)

        def invoke(role: str) -> Record:
            gate.wait()
            if role == 'explorer':
                raise planning.Failure('transient_infrastructure', 'HTTP 429', wait=300)
            return {}

        with self.assertRaisesRegex(ValueError, '429'):
            self.journal().run_all(self.tasks(invoke), 2)
        call = Mock(return_value={})
        with self.assertRaisesRegex(ValueError, 'Retry-After'):
            self.journal().run('literature', 'literature', call, Mock())
        call.assert_not_called()

    def test_provider_delay_blocks_every_new_attempt_and_retries_one_role(self) -> None:
        clock = datetime(2026, 1, 1, tzinfo=UTC)
        times: dict[str, list[datetime]] = {role: [] for role in self.roles}
        gate = Barrier(2, timeout=5)

        def sleep(delay: float) -> None:
            nonlocal clock
            self.coordinator_only()
            clock += timedelta(seconds=delay)

        def invoke(role: str) -> Record:
            times[role].append(clock)
            if role in self.roles[:2] and len(times[role]) == 1:
                gate.wait()
                if role == 'explorer':
                    raise planning.Failure('transient_infrastructure', '429', wait=18)
            return {}

        with patch.object(planning, 'now', side_effect=lambda: clock), patch('time.sleep', side_effect=sleep):
            self.journal().run_all(self.tasks(invoke), 2)
        self.assertEqual([len(times[r]) for r in self.roles], [2, 1, 1, 1])
        for role in ('explorer', 'adversary', 'literature'):
            self.assertGreaterEqual(times[role][-1] - times['explorer'][0], timedelta(seconds=18))

    def test_parallel_burst_exhaustion_does_not_resample_accepted_roles(self) -> None:
        calls: Counter[str] = Counter()
        lock = Lock()

        def invoke(prompt: str) -> Record:
            role = prompt.splitlines()[0]
            with lock:
                calls[role] += 1
            if role == 'literature':
                raise planning.Failure('schema_validation', 'wrong shape')
            return {}

        with patch('time.sleep'), self.assertRaisesRegex(ValueError, 'wrong shape'):
            self.journal().run_all(self.tasks(invoke), 4)
        self.assertEqual([calls[r] for r in self.roles], [1, 1, 1, 3])
        self.assertEqual(set(self.journal().cache), set(self.roles[:3]))

    def test_interruption_before_receipt_requires_explicit_reconciliation(self) -> None:
        journal = self.journal()
        write = planning.write_once

        def interrupt(path: Path, row: object) -> None:
            if path.suffix:
                raise KeyboardInterrupt
            write(path, row)

        with patch.object(planning, 'write_once', side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            journal.run('creative', 'P', Mock(return_value={}), Mock())
        [marker] = self.folder.iterdir()
        call = Mock(return_value={})
        with self.assertRaisesRegex(ValueError, 'interrupted'):
            self.journal().run('creative', 'P', call, Mock())
        call.assert_not_called()
        with patch.dict(os.environ, AI_RESEARCH_ACK_INTERRUPTED=sha(marker.read_bytes())):
            self.journal().run('creative', 'P', call, Mock())
        call.assert_called_once()
        self.assertEqual(len(self.journal().history), 2)

    def test_changed_inputs_stop_new_launches_and_do_not_enter_cache(self) -> None:
        gate = Barrier(2, timeout=5)
        changed = Event()

        def guard() -> None:
            if changed.is_set():
                raise ValueError('inputs changed')

        def invoke(role: str) -> Record:
            gate.wait()
            changed.set()
            return {'role': role}

        journal = planning.Journal(self.folder, self.bound, guard)
        with self.assertRaisesRegex(ValueError, 'inputs changed'):
            journal.run_all(self.tasks(invoke), 2)
        self.assertEqual(len(journal.history), 2)
        self.assertFalse(self.journal().cache)

    def test_midflight_receipt_drift_blocks_acceptance(self) -> None:
        journal = self.journal()
        validated = Event()

        def invoke(role: str) -> Record:
            if role == 'creative':
                self.assertTrue(validated.wait(5))
                [receipt] = self.folder.glob('*.json')
                receipt.write_bytes(receipt.read_bytes() + b' ')
            return {'role': role}

        write = planning.write_once

        def observe(path: Path, row: object) -> None:
            write(path, row)
            if path.suffix == '.json':
                validated.set()

        with patch.object(planning, 'write_once', side_effect=observe), self.assertRaisesRegex(ValueError, 'receipt'):
            journal.run_all(self.tasks(invoke)[:2], 2)

    def test_definite_failure_and_inflight_completion_do_not_start_director(self) -> None:
        gate = Barrier(2, timeout=5)
        journal = self.journal()

        def invoke(role: str) -> Record:
            gate.wait()
            if role == 'explorer':
                raise KeyboardInterrupt
            return {'role': role}

        with self.assertRaises(KeyboardInterrupt):
            journal.run_all(self.tasks(invoke), 2)
        self.assertEqual(set(journal.cache), {'creative'})
        self.assertEqual(len(journal.history), 2)
        with self.assertRaisesRegex(ValueError, 'interrupted'):
            self.journal().run_all(self.tasks(Mock(side_effect=AssertionError)), 1)

    def test_http_date_backoff_is_not_lost_to_clock_rounding(self) -> None:
        instant = datetime(2026, 1, 1, 0, 0, 1, 200000, tzinfo=UTC)
        with patch.object(planning, 'now', return_value=instant):
            failure = planning.transport('HTTP 429\nRetry-After: Thu, 01 Jan 2026 00:01:02 GMT', 'planner')
        self.assertEqual(failure.wait, 61)
        self.assertEqual(failure.kind, 'transient_infrastructure')

    def test_same_owner_cannot_retry_an_unfinished_write(self) -> None:
        journal = self.journal()
        invoke = Mock(return_value={})
        write = planning.write_once

        def stop(path: Path, row: object) -> None:
            if path.suffix:
                raise OSError('disk full')
            write(path, row)

        with patch.object(planning, 'write_once', side_effect=stop), self.assertRaises(OSError):
            journal.run('explorer', 'first', invoke, Mock())
        with self.assertRaisesRegex(ValueError, 'unfinished'):
            journal.run('explorer', 'first', invoke, Mock())
        invoke.assert_called_once()
