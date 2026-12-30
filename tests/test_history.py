"""Replay the tracked evidence in place without a planner or a writable checkout."""

import unittest
from unittest.mock import patch

from research.tools import handoff, planning, study
from research.tools.common import sha


class Compatibility(unittest.TestCase):
    def test_every_successor_matches_its_published_bytes(self) -> None:
        lab = handoff.LAB
        archive = lab / 'experiments/archive'
        names = handoff.indexed_names((archive / 'README.md').read_text())
        versions = set()
        with patch('subprocess.run', side_effect=AssertionError('not offline')):
            for i, name in enumerate(names):
                with self.subTest(name=name):
                    result, decision = handoff.read_archive(archive / name)
                    versions.add(decision.get('routing_version'))
                    following = archive / names[i + 1] if i + 1 < len(names) else lab
                    self.assertEqual(handoff.render(result, decision['proposal']),
                                     (following / 'next.md').read_bytes())
            self.assertTrue({1, 2} <= versions)

    def test_frozen_key_includes_line_endings(self) -> None:
        plan = (handoff.LAB / 'next.md').read_bytes()
        self.assertEqual(study.active(), handoff.study(plan) + ':' + sha(plan))
        self.assertNotEqual(sha(plan), sha(plan + b'\n'))

    def test_distinct_wire_encodings(self) -> None:
        row = {'z': 'ø', 'a': True}
        self.assertEqual(handoff.encode(row), b'{\n  "z": "\\u00f8",\n  "a": true\n}\n')
        self.assertEqual(planning.canonical(row), b'{"a":true,"z":"\\u00f8"}')
