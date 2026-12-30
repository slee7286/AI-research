"""Resource policy changes must not alter the scientific registration."""

import unittest
from unittest.mock import patch

from research.tools import parallel, resources
from research.tools.common import sha


class Resources(unittest.TestCase):
    def test_only_explicit_open_budget_disables_deadline(self) -> None:
        plan = '**Budget:** ' + resources.OPEN_BUDGET
        self.assertIsNone(resources.minutes(plan, 'new', b''))
        self.assertIsNone(parallel.worker_deadline(None))
        with patch('time.monotonic', return_value=10):
            self.assertEqual(parallel.worker_deadline(resources.minutes('**Budget:** 7 min', 'old', b'')), 430)
        for bad in ['', '0 min', '31 min', 'unlimited?', '1 hour', '7 min\n' + plan]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                resources.minutes('**Budget:** ' + bad, 'new', b'')

    def test_review_default_requires_an_absent_budget_and_no_amendment(self) -> None:
        for bad in ['**Budget:**', '**Budget:** unknown', '**Budget**: 7 min',
                    ' **Budget:** 7 min', '**Budget:** 7 min\n**Budget:** 7 min']:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                resources.minutes(bad, 'old', b'', review=True)
        with self.assertRaises(ValueError):
            resources.minutes('', 'old', resources.AMENDMENT.encode(), review=True)

    def test_only_exact_approved_draft_can_override_a_legacy_plan(self) -> None:
        plan = '**Budget:** 30 min total'
        marker = '<!-- four-paper:v1 -->\n\n'
        tail = '## Arm: a\nQuestion: Original?\n'
        old = (marker + tail).encode()
        added = resources.AMENDMENT + '\n\n'
        amended = (marker + added + tail).encode()
        with patch.dict(resources.APPROVED_DRAFTS, {'frozen': sha(old)}):
            self.assertIsNone(resources.minutes(plan, 'frozen', amended))
            for raw in (old, amended):
                with self.subTest(raw=raw), self.assertRaises(ValueError):
                    resources.minutes('', 'frozen', raw, review=True)
            for key, raw in [('other', amended), ('frozen', old), ('frozen', amended + b'X'),
                             ('frozen', (marker + added * 2 + tail).encode()),
                             ('frozen', (added + marker + tail).encode())]:
                with self.subTest(key=key, raw=raw), self.assertRaises(ValueError):
                    resources.minutes(plan, key, raw)
