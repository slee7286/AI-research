import unittest

from research.tools import models


class Contracts(unittest.TestCase):
    def test_identity_binds_marker_and_exact_input(self) -> None:
        plan = models.Plan.parse(b'<!-- study: abc -->\n')
        self.assertEqual(plan.key, 'abc:' + models.sha(plan.raw))
        with self.assertRaises(ValueError):
            models.Plan.parse(plan.raw * 2)

    def test_rejects_ambiguous_json_without_echoing_private_data(self) -> None:
        for payload in (b'[]', b'{', b'{"password":NaN}', b'{"a":{"x":1,"x":2}}'):
            with self.subTest(payload=payload), self.assertRaises(ValueError) as caught:
                models.decode_object(payload)
            self.assertNotIn('password', str(caught.exception))

    def test_only_supported_routes(self) -> None:
        self.assertIsNone(models.routing({}))
        for version in (1, 2):
            self.assertEqual(models.routing({'routing_version': version}), version)
        for unsupported in (None, True, 1.0, 0, '2', 3):
            with self.assertRaisesRegex(ValueError, 'unknown routing'):
                models.routing({'routing_version': unsupported})

    def test_receipt_state_and_raw_stream_identity(self) -> None:
        row: models.Record = dict(paper='colt', key='k', state='failed', launch_failed=True,
                                  error='spawn', events_sha256=None)
        self.assertEqual(models.worker_receipt(row, 'k', 'colt')['state'], 'failed')
        changes: tuple[models.Record, ...] = ({'paper': 'uai'}, {'key': 'other'}, {'state': 'done'},
                                            {'events_sha256': 'abc'}, {'launch_failed': 1},
                                            {'state': 'timeout'}, {'error': []})
        for change in changes:
            with self.subTest(change=change), self.assertRaises(ValueError):
                models.worker_receipt(row | change, 'k', 'colt')
