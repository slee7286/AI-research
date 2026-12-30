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
