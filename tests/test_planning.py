"""Offline planner failure, replay and isolation checks. No live agents."""

import json
import subprocess
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import next_search, planning
from research.tools.models import Record


class Attempts(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.day = datetime.now(UTC).date().isoformat()
        self.guard = Mock()
        self.inputs = {"plan_sha256": "d" * 64, "result_sha256": "a" * 64}

    def journal(self) -> planning.Journal:
        from research.tools import planning
        return planning.Journal(self.folder, self.inputs, self.guard)

    def test_third_attempt_does_not_reset_or_replace_consumed_slots(self) -> None:
        for n in (1, 2):
            (self.folder / f"{self.day}-{n}").write_bytes(b"old model\n")
        j = self.journal()
        invoke = Mock(return_value={"value": 7})
        check = Mock()
        self.assertEqual(j.run("explorer", "P", invoke, check), {"value": 7})
        self.assertEqual(len(j.history), 3)
        self.assertEqual(j.history[-1]["attempt"], self.day + "-3")
        for n in (1, 2):
            self.assertEqual((self.folder / f"{self.day}-{n}").read_bytes(), b"old model\n")
        self.assertEqual(self.journal().run("explorer", "P", invoke, check), {"value": 7})
        invoke.assert_called_once()
        self.assertEqual(check.call_count, 2)
        self.inputs["result_sha256"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "inputs changed"):
            self.journal().run("explorer", "P", invoke, check)
        invoke.assert_called_once()

    @patch("time.sleep")
    def test_timeout_then_rate_limit_are_distinct_and_back_off(self, sleep: Mock) -> None:
        tracer = subprocess.CalledProcessError(1, 'x', stderr='HTTP 429 private diagnostic')
        call = Mock(side_effect=[subprocess.TimeoutExpired('x', 180), tracer, {}])
        j = self.journal()
        self.assertEqual(j.run('creative', 'start', call, Mock()), {})
        self.assertEqual([r.get('kind') for r in j.history], ['timeout','transient_infrastructure',None])
        self.assertNotIn('private diagnostic', str(j.history))
        self.assertIn('180', j.history[0]['reason'])
        self.assertIn('429', j.history[1]['reason'])
        self.assertEqual([e.args[0] for e in sleep.call_args_list], [3, 6])

    @patch("time.sleep")
    def test_research_failure_is_not_retried_or_graded(self, sleep: Mock) -> None:
        from research.tools.planning import Failure
        call = Mock(side_effect=Failure('research_decision', 'No valid comparison'))
        with self.assertRaisesRegex(ValueError, 'No valid comparison'):
            self.journal().run('director', 'prompt', call, Mock())
        call.assert_called_once()
        sleep.assert_not_called()
        self.assertEqual(self.journal().history[0]['kind'], 'research_decision')

    @patch("time.sleep")
    def test_json_then_schema_diagnostic_is_field_specific_and_recoverable(self, sleep: Mock) -> None:
        from research.tools.planning import Failure
        call = Mock(side_effect=[json.JSONDecodeError('Expected delimiter', 'x', 1),
                                 Failure('schema_validation', 'control: spell out less than'), {}])
        j = self.journal()
        j.run('director', 'packet', call, Mock())
        self.assertEqual([r.get('kind') for r in j.history], ['malformed_output','schema_validation',None])
        self.assertIn('column 2', call.call_args_list[1].args[0])
        self.assertIn('control: spell out less than', call.call_args_list[2].args[0])
        self.assertEqual([e.args[0] for e in sleep.call_args_list], [1, 2])

    @patch('time.sleep')
    def test_large_retry_after_is_not_silently_ignored_on_reentry(self, sleep: Mock) -> None:
        error = subprocess.CalledProcessError(1, 'job', stderr='HTTP 429 Retry-After: 1200')
        call = Mock(side_effect=error)
        with self.assertRaises(subprocess.CalledProcessError):
            self.journal().run('director', 'P', call, Mock())
        with self.assertRaisesRegex(ValueError, 'Retry-After'):
            self.journal().run('director', 'P', call, Mock())
        call.assert_called_once()
        sleep.assert_not_called()

    def test_accepted_reports_cannot_move_to_another_seat(self) -> None:
        j = self.journal()
        for role in ('explorer', 'creative'):
            j.run(role, 'brief ' + role, lambda p: {'question': p}, Mock())
        a, b = sorted(self.folder.glob('*.json'))
        first, second = a.read_bytes(), b.read_bytes()
        a.write_bytes(second)
        b.write_bytes(first)
        with self.assertRaisesRegex(ValueError, 'reservation'):
            self.journal()

    def test_corrupt_or_missing_reservation_does_not_reopen_a_seat(self) -> None:
        j = self.journal()
        call = Mock(return_value={'question': 'fixed'})
        j.run('explorer', 'P', call, Mock())
        marker = self.folder / j.history[0]['attempt']
        original = json.loads(marker.read_bytes())
        for damage in (b'', b'old model\n', json.dumps(dict(original, role='creative')).encode(), None):
            if damage is not None:
                marker.write_bytes(damage)
            else:
                marker.unlink()
            with self.subTest(damage=damage), self.assertRaisesRegex(ValueError, 'reservation'):
                self.journal()
        call.assert_called_once()

    @patch('time.sleep')
    def test_terminal_usage_survives_parse_and_research_failure(self, sleep: Mock) -> None:
        def invoke(prompt: str) -> Record:
            reply = '{"decline":"No valid research decision"}' if 'Correction' in prompt else 'bad JSON'
            start, end = Output().events(reply)
            return next_search.unpack([start, dict(end, tokens={'input': 5, 'output': 7, 'notes': 'private'})],
                                      searching=False)

        with self.assertRaisesRegex(ValueError, 'No valid research decision'):
            self.journal().run('director', 'packet', invoke, Mock())
        rows = self.journal().history
        self.assertEqual([r['kind'] for r in rows], ['malformed_output', 'research_decision'])
        self.assertEqual([r['usage'] for r in rows], [{'input': 5, 'output': 7}] * 2)

    def test_interruption_is_diagnosed_and_corruption_blocks(self) -> None:
        j = self.journal()
        j.reserve('explorer', 'packet')
        self.assertEqual(self.journal().history[-1]['kind'], 'interrupted')
        j = self.journal()
        j.run('creative', 'P', lambda _: {}, Mock())
        outcome = self.folder / (j.history[-1]['attempt'] + '.json')
        row = json.loads(outcome.read_bytes())
        row['result']['other'] = 42
        outcome.write_text(json.dumps(row))
        with self.assertRaisesRegex(ValueError, 'changed planner receipt'):
            self.journal()

class Output(unittest.TestCase):
    def events(self, text: str) -> list[Record]:
        return [{"subtype": "init", "model": next_search.MODEL},
                {"type": "result", "exit_code": 0, "text": text}]

    def test_schema_failure_is_not_a_failed_scientific_decision(self) -> None:
        from research.tools.planning import Failure
        for text, kind in [('not JSON', 'malformed_output'), ('{"x":0,"x":1}', 'malformed_output'),
                           ('[1,2]', 'schema_validation'),
                           ('{"decline":"No actionable hypothesis remains"}', 'research_decision')]:
            with self.subTest(text=text), self.assertRaises(Failure) as e:
                next_search.unpack(self.events(text), searching=False)
            self.assertEqual(e.exception.kind, kind)

    def test_no_tools_for_blind_sessions_and_no_silent_model_switch(self) -> None:
        for event in [{"type":"tool_use", "name":"web_search"}, {"type":"tool_result"}]:
            start, end = self.events('{}')
            with self.assertRaisesRegex(ValueError, 'unexpected planner tool'):
                next_search.unpack([start, event, end], searching=False)
            with self.assertRaisesRegex(ValueError, 'wrong planner'):
                next_search.unpack([dict(start,model='other'),end], searching=False)

    def test_failed_tool_keeps_http_diagnosis(self) -> None:
        from research.tools.planning import Failure
        start, end = self.events('{}')
        q = dict(name='web_search', tool_call_id='one')
        events = [start,dict(q,type='tool_use',input={'limit':2,'query':'a'}),
                  dict(q,type='tool_result',is_error=True,output='HTTP 503'),end]
        with self.assertRaisesRegex(Failure, '503') as e:
            next_search.unpack(events, searching=True)
        self.assertEqual(e.exception.kind, 'transient_infrastructure')

class SearchFailures(unittest.TestCase):
    def test_correctable_search_contract_and_malformed_reply(self) -> None:
        from research.tools.planning import Failure
        start, end = Output().events('{}')
        query = dict(name='web_search', tool_call_id='one', type='tool_use', input={'query':'a'})
        with self.assertRaisesRegex(Failure, 'limit') as e:
            next_search.unpack([start, query, end], searching=True)
        self.assertEqual(e.exception.kind, 'schema_validation')
        for reply in ['{"budget":NaN}', 17]:
            with self.assertRaises(Failure) as e:
                next_search.unpack([start, dict(end, text=reply)], searching=False)
            self.assertEqual(e.exception.kind, 'malformed_output')

    def test_usage_is_allowlisted_not_a_free_text_channel(self) -> None:
        start, end = Output().events('{}')
        row = next_search.unpack([start, dict(end, tokens={'input': 5, 'output': 7, 'notes': 'hidden'})],
                                 searching=False)
        self.assertEqual(row['usage'], {'input': 5, 'output': 7})
