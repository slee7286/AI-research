"""Offline planner failure, replay and isolation checks. No live agents."""

import json
import subprocess
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import next_search


class Attempts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.day = datetime.now(UTC).date().isoformat()
        self.guard = Mock()
        self.inputs = {"plan_sha256": "d" * 64, "result_sha256": "a" * 64}

    def journal(self):
        from research.tools import planning
        return planning.Journal(self.folder, self.inputs, self.guard)

    def test_third_attempt_does_not_reset_or_replace_consumed_slots(self):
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
    def test_timeout_then_rate_limit_are_distinct_and_back_off(self, sleep):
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
    def test_research_failure_is_not_retried_or_graded(self, sleep):
        from research.tools.planning import Failure
        call = Mock(side_effect=Failure('research_decision', 'No valid comparison'))
        with self.assertRaisesRegex(ValueError, 'No valid comparison'):
            self.journal().run('director', 'prompt', call, Mock())
        call.assert_called_once()
        sleep.assert_not_called()
        self.assertEqual(self.journal().history[0]['kind'], 'research_decision')

    @patch("time.sleep")
    def test_json_then_schema_diagnostic_is_field_specific_and_recoverable(self, sleep):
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
    def test_large_retry_after_is_not_silently_ignored_on_reentry(self, sleep):
        error = subprocess.CalledProcessError(1, 'job', stderr='HTTP 429 Retry-After: 1200')
        call = Mock(side_effect=error)
        with self.assertRaises(subprocess.CalledProcessError):
            self.journal().run('director', 'P', call, Mock())
        with self.assertRaisesRegex(ValueError, 'Retry-After'):
            self.journal().run('director', 'P', call, Mock())
        call.assert_called_once()
        sleep.assert_not_called()

    def test_accepted_reports_cannot_move_to_another_seat(self):
        j = self.journal()
        for role in ('explorer', 'creative'):
            j.run(role, 'brief ' + role, lambda p: {'question': p}, Mock())
        a, b = sorted(self.folder.glob('*.json'))
        first, second = a.read_bytes(), b.read_bytes()
        a.write_bytes(second)
        b.write_bytes(first)
        with self.assertRaisesRegex(ValueError, 'reservation'):
            self.journal()

    def test_corrupt_or_missing_reservation_does_not_reopen_a_seat(self):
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
    def test_terminal_usage_survives_parse_and_research_failure(self, sleep):
        def invoke(prompt):
            reply = '{"decline":"No valid research decision"}' if 'Correction' in prompt else 'bad JSON'
            start, end = Output().events(reply)
            return next_search.unpack([start, dict(end, tokens={'input': 5, 'output': 7, 'notes': 'private'})],
                                      searching=False)

        with self.assertRaisesRegex(ValueError, 'No valid research decision'):
            self.journal().run('director', 'packet', invoke, Mock())
        rows = self.journal().history
        self.assertEqual([r['kind'] for r in rows], ['malformed_output', 'research_decision'])
        self.assertEqual([r['usage'] for r in rows], [{'input': 5, 'output': 7}] * 2)

    def test_interruption_is_diagnosed_and_corruption_blocks(self):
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
    def events(self, text):
        return [{"subtype": "init", "model": next_search.MODEL},
                {"type": "result", "exit_code": 0, "text": text}]

    def test_schema_failure_is_not_a_failed_scientific_decision(self):
        from research.tools.planning import Failure
        for text, kind in [('not JSON', 'malformed_output'), ('{"x":0,"x":1}', 'malformed_output'),
                           ('[1,2]', 'schema_validation'),
                           ('{"decline":"No actionable hypothesis remains"}', 'research_decision')]:
            with self.subTest(text=text), self.assertRaises(Failure) as e:
                next_search.unpack(self.events(text), searching=False)
            self.assertEqual(e.exception.kind, kind)

    def test_no_tools_for_blind_sessions_and_no_silent_model_switch(self):
        for event in [{"type":"tool_use", "name":"web_search"}, {"type":"tool_result"}]:
            start, end = self.events('{}')
            with self.assertRaisesRegex(ValueError, 'unexpected planner tool'):
                next_search.unpack([start, event, end], searching=False)
            with self.assertRaisesRegex(ValueError, 'wrong planner'):
                next_search.unpack([dict(start,model='other'),end], searching=False)

    def test_failed_tool_keeps_http_diagnosis(self):
        from research.tools.planning import Failure
        start, end = self.events('{}')
        q = dict(name='web_search', tool_call_id='one')
        events = [start,dict(q,type='tool_use',input={'limit':2,'query':'a'}),
                  dict(q,type='tool_result',is_error=True,output='HTTP 503'),end]
        with self.assertRaisesRegex(Failure, '503') as e:
            next_search.unpack(events, searching=True)
        self.assertEqual(e.exception.kind, 'transient_infrastructure')

class Committee(unittest.TestCase):
    roles = ('explorer', 'creative', 'adversary', 'literature')

    def setUp(self):
        if __package__:
            from . import test_handoff
        else:
            import test_handoff
        self.fx = test_handoff.Handoff()
        self.fx.setUp()
        self.addCleanup(self.fx.doCleanups)
        self.fx.result.update(stalled_turns={'last-iterate-sgd': 0},
                              next_papers={'icalp': 'Preferred question?'})
        self.fx.receipt.write_text(json.dumps(self.fx.result))
        self.raw = self.fx.receipt.read_bytes()
        self.pending = self.fx.lab / '.handoff-pending.json'
        self.calls = []
        self.change = lambda role, proposal: proposal
        for item in [patch.object(next_search, 'search', side_effect=self.answer),
                     patch('time.sleep'), patch('builtins.print')]:
            item.start()
            self.addCleanup(item.stop)

    def answer(self, prompt, *, searching=False):
        role = prompt.splitlines()[0].removeprefix('Role: ')
        self.assertEqual(searching, role == 'literature')
        self.calls.append((role, prompt))
        if role == 'director':
            self.assertIn('Preferred question?', prompt)
            for member in self.roles:
                self.assertIn('unique-' + member, prompt)
            proposal = dict(self.fx.proposal, papers=['icalp'],
                            assessment={r: 'Defer: different question.' for r in self.roles})
        else:
            self.assertIn(role, self.roles)
            self.assertIn('icalp', prompt)
            for hidden in ['Preferred question?', 'unique-', self.fx.result['finding'], 'midpoint tables']:
                self.assertNotIn(hidden, prompt)
            self.assertEqual('Seeded lens:' in prompt, role == 'creative')
            proposal = dict(question='unique-' + role, approach='test', objection='risk')
            if searching:
                proposal.update(lead=self.fx.proposal['lead'])
        return dict(model=next_search.MODEL, usage=None, proposal=self.change(role, proposal),
                    queries=self.fx.search.return_value['queries'] if searching else [])

    def plan(self):
        from research.tools import handoff
        handoff.complete(lab=self.fx.lab, preview=True)
        self.assertEqual(self.fx.receipt.read_bytes(), self.raw)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)
        self.assertFalse((self.fx.archive / 'control').exists())
        return json.loads(self.pending.read_bytes())

    def test_preview_retries_only_director_with_exact_control_correction(self):
        from research.tools import handoff
        self.change = lambda r, p: dict(p, control='0 < x') if len(self.calls) == 5 else p
        d = self.plan()
        self.assertEqual([r for r, _ in self.calls], [*self.roles, 'director', 'director'])
        self.assertIn('proposal.control', self.calls[-1][1])
        self.assertIn('less than', self.calls[-1][1])
        self.assertEqual(d['planner_attempts'], 6)
        self.assertEqual(d['routing_version'], 2)
        self.assertEqual(self.plan(), d)
        self.assertEqual(handoff.complete(lab=self.fx.lab), 'trace-state')
        self.assertEqual(handoff.read_archive(self.fx.archive / 'control')[1], d)
        self.assertEqual(len(self.calls), 6)
        self.assertFalse((self.fx.studies / 'trace-state.md').exists())

    def test_partial_resume_reuses_blind_reports_and_never_substitutes_a_lead(self):
        self.change = lambda r, p: dict(p, lead='https://invented.invalid') if r == 'literature' else p
        with self.assertRaisesRegex(ValueError, 'lead'):
            self.plan()
        self.assertFalse(self.pending.exists())
        self.assertEqual(self.fx.receipt.read_bytes(), self.raw)
        self.change = lambda r, p: p
        self.plan()
        self.assertEqual([r for r, _ in self.calls], [*self.roles, 'literature', 'literature', 'literature', 'director'])

    def test_missing_dissent_and_changed_paper_do_not_publish(self):
        self.change = lambda r, p: dict(p, assessment={}) if r == 'director' else p
        with self.assertRaisesRegex(ValueError, 'assessment'):
            self.plan()
        self.assertFalse(self.pending.exists())
        self.change = lambda r, p: p
        d = self.plan()
        d['proposal']['papers'] = ['uai']
        self.pending.write_text(json.dumps(d))
        with self.assertRaisesRegex(ValueError, 'papers'):
            self.plan()
        self.assertEqual(len(self.calls), 8)

    def test_already_run_study_is_a_decision_failure_not_an_automatic_retry(self):
        (self.fx.studies / 'trace-state.md').write_text('registered')
        with self.assertRaisesRegex(ValueError, 'existing trial'):
            self.plan()
        self.assertFalse(self.pending.exists())
        self.assertEqual(len(self.calls), 5)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)

    def test_valid_looking_rewrite_of_frozen_preview_cannot_ship(self):
        from research.tools import handoff
        d = self.plan()
        d['proposal']['test'] = 'Substitute a new study after review.'
        self.pending.write_bytes(handoff.encode(d))
        with self.assertRaisesRegex(ValueError, 'preview changed'):
            handoff.complete(lab=self.fx.lab)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)
        self.assertEqual(len(self.calls), 5)

    def test_broken_link_after_selection_reuses_the_exact_seal(self):
        import os
        link = os.link

        def interrupted(source, target):
            if target == self.pending:
                raise OSError('stopped at pending link')
            link(source, target)

        with patch('os.link', side_effect=interrupted), self.assertRaises(OSError):
            self.plan()
        seal = self.fx.lab.parent / 'build/dispatch/planning' / self.fx.result['plan_sha256'] / 'decision.json'
        data = seal.read_bytes()
        self.assertFalse(self.pending.exists())
        self.assertEqual(self.plan(), json.loads(data))
        self.assertEqual(self.pending.read_bytes(), data)
        self.assertEqual(len(self.calls), 5)

    def test_real_checkout_needs_preview_before_publication(self):
        from research.tools import handoff
        with patch.object(handoff.common, 'ROOT', self.fx.lab.parent):
            with self.assertRaisesRegex(ValueError, 'fixture'):
                handoff.complete(lab=self.fx.lab, search=self.fx.search)
            with self.assertRaisesRegex(ValueError, 'make plan'):
                handoff.complete(lab=self.fx.lab)
            self.assertFalse(self.pending.exists())
            self.assertFalse(self.calls)
            self.plan()
            self.assertEqual(handoff.complete(lab=self.fx.lab), 'trace-state')

    def test_credentialed_search_hit_blocks_before_director(self):
        self.fx.search.return_value['queries'][0]['urls'].append('https://someone@example.com')
        with self.assertRaisesRegex(ValueError, 'credentialed'):
            self.plan()
        self.assertEqual(len(self.calls), 4)
        self.assertFalse(self.pending.exists())


class SearchFailures(unittest.TestCase):
    def test_correctable_search_contract_and_malformed_reply(self):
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

    def test_usage_is_allowlisted_not_a_free_text_channel(self):
        start, end = Output().events('{}')
        row = next_search.unpack([start, dict(end, tokens={'input': 5, 'output': 7, 'notes': 'hidden'})],
                                 searching=False)
        self.assertEqual(row['usage'], {'input': 5, 'output': 7})
