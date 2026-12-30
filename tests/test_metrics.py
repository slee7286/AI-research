"""Opt-in numeric diagnostics cannot become a new disclosure surface."""

import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from research.tools import handoff, metrics, study
from research.tools.metrics import Metric


class Metrics(unittest.TestCase):
    def setUp(self) -> None:
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve() / 'metrics'
        self.enterContext(patch.object(metrics, 'DIRECTORY', self.folder))
        self.enterContext(patch.dict(os.environ, AI_RESEARCH_METRICS='0'))

    def test_disabled_by_default(self) -> None:
        os.environ.pop('AI_RESEARCH_METRICS')
        handoff.check()
        self.assertFalse(self.folder.exists())

    def test_private_inputs_do_not_change_output_or_records(self) -> None:
        original = (handoff.LAB / 'next.md').read_bytes()
        identity = study.preflight()
        os.environ['AI_RESEARCH_METRICS'] = '1'
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch('subprocess.run', side_effect=AssertionError):
            self.assertEqual(identity, study.preflight())
        self.assertFalse(output.getvalue())
        self.assertEqual(original, (handoff.LAB / 'next.md').read_bytes())
        [path] = self.folder.glob('*.json')
        data = json.loads(path.read_bytes())
        self.assertEqual(data['counts']['archive'], 2)
        self.assertGreater(data['counts']['records'], 0)
        for section in data.values():
            self.assertLessEqual(section.keys(), {m.value for m in Metric})
            self.assertTrue(all(type(n) in (int, float) for n in section.values()))
        self.assertNotIn(identity['study'], path.read_text())

    def test_unwritable_destination_cannot_mask_real_error(self) -> None:
        self.folder.touch()
        os.environ['AI_RESEARCH_METRICS'] = '1'

        @metrics.measured(Metric.COMMAND)
        def fail(secret: str) -> None:
            raise RuntimeError(secret)

        with self.assertRaisesRegex(RuntimeError, 'original'):
            fail('original')
        self.assertEqual(self.folder.read_bytes(), b'')

    def test_attempt_diagnostics_are_numeric_and_do_not_log_payloads(self) -> None:
        from research.tools import planning
        from unittest.mock import Mock
        os.environ['AI_RESEARCH_METRICS'] = '1'
        folder = self.folder.parent / 'journal'
        failure = planning.Failure('schema_validation', 'invalid shape')
        call = Mock(side_effect=[failure, {'reply': 'private-response'}])
        journal = planning.Journal(folder, {}, Mock())
        with patch('time.sleep'), patch('builtins.print'):
            for _ in range(2):
                journal.run('explorer', 'private-prompt', call, Mock())
        counts = [json.loads(path.read_bytes())['counts'] for path in self.folder.glob('*.json')]
        self.assertEqual(sum(c.get('retry', 0) for c in counts), 1)
        self.assertEqual(sum(c.get('cache_hit', 0) for c in counts), 1)
        self.assertEqual(sum(c.get('explorer', 0) for c in counts), 2)
        for path in self.folder.glob('*.json'):
            self.assertNotIn('private-', path.read_text())

    def test_simulation_has_no_external_transport(self) -> None:
        from research.tools import development
        with patch('subprocess.run', side_effect=AssertionError), \
             patch('research.tools.next_search.search', side_effect=AssertionError), patch('time.sleep') as wait:
            development.simulate(4)
        self.assertEqual(wait.call_count, 4)
