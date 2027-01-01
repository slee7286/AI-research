"""Committee prompt isolation and two-phase acceptance in a disposable lab."""

import json
import unittest
from collections.abc import Callable
from pathlib import Path
from unittest.mock import patch

from research.tools import common, next_search, render, validation
from research.tools.models import Record, decode_object
from tests.handoff_fixture import HandoffFixture


class Committee(unittest.TestCase):
    roles = ('explorer', 'creative', 'adversary', 'literature')

    def setUp(self) -> None:
        self.enterContext(patch.dict('os.environ', AI_RESEARCH_PLANNER_JOBS='1'))
        self.fx = HandoffFixture()
        self.fx.setUp()
        self.addCleanup(self.fx.doCleanups)
        self.fx.result.update(stalled_turns={'last-iterate-sgd': 0},
                              next_papers={'icalp': 'Preferred question?'})
        self.fx.receipt.write_text(json.dumps(self.fx.result))
        self.raw = self.fx.receipt.read_bytes()
        self.pending = self.fx.lab / '.handoff-pending.json'
        self.calls: list[tuple[str, str]] = []
        self.change: Callable[[str, Record], Record] = lambda role, proposal: proposal
        for item in [patch.object(next_search, 'search', side_effect=self.answer),
                     patch('time.sleep'), patch('builtins.print')]:
            item.start()
            self.addCleanup(item.stop)

    focus = 'icalp'

    def answer(self, prompt: str, *, searching: bool = False) -> Record:
        role = prompt.splitlines()[0].removeprefix('Role: ')
        self.assertEqual(searching, role == 'literature')
        self.calls.append((role, prompt))
        if role == 'director':
            self.assertIn('Preferred question?', prompt)
            for member in self.roles:
                self.assertIn('unique-' + member, prompt)
            proposal = dict(self.fx.proposal, papers=[self.focus], budget='unlimited',
                            assessment={r: 'Defer: different question.' for r in self.roles})
        else:
            self.assertIn(role, self.roles)
            self.assertIn(self.focus, prompt)
            for hidden in ['Preferred question?', 'unique-', self.fx.result['finding'], 'midpoint tables']:
                self.assertNotIn(hidden, prompt)
            self.assertEqual('Seeded lens:' in prompt, role == 'creative')
            proposal = dict(question='unique-' + role, approach='test', objection='risk')
            if searching:
                proposal.update(lead=self.fx.proposal['lead'])
        return dict(model=next_search.MODEL, usage=None, proposal=self.change(role, proposal),
                    queries=self.fx.search.return_value['queries'] if searching else [])

    def plan(self) -> Record:
        from research.tools import handoff
        handoff.complete(lab=self.fx.lab, preview=True)
        self.assertEqual(self.fx.receipt.read_bytes(), self.raw)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)
        self.assertFalse((self.fx.archive / 'control').exists())
        return decode_object(self.pending.read_bytes())

    def test_programme_in_director_packet_only_without_private_mathematics(self) -> None:
        self.focus = 'last-iterate-sgd'
        self.fx.result['next_papers'] = {self.focus: 'Preferred question?'}
        self.fx.receipt.write_text(json.dumps(self.fx.result))
        self.raw = self.fx.receipt.read_bytes()
        (self.fx.lab / 'README.md').write_text(
            '## SGD programme\n[Map](proofs/sgd-programme.md)\n## SGD roadmap\n')
        (self.fx.lab / 'proofs').mkdir(exist_ok=True)
        (self.fx.lab / 'proofs/sgd-programme.md').write_text('Hidden proof')
        self.plan()
        for role, prompt in self.calls:
            self.assertNotIn('Hidden proof', prompt)
            self.assertNotIn('sgd-programme.md', prompt)
            self.assertEqual('one SGD programme' in prompt, role == 'director')
            self.assertEqual('L0–L8' in prompt, role == 'director')

    def test_roadmap_requires_new_snapshot_and_selected_sgd_scope(self) -> None:
        legacy = '## SGD programme\n'
        updated = legacy + '## SGD roadmap\n'
        for project in ('adaptive-sgd', 'last-iterate-sgd', 'icalp'):
            result = dict(self.fx.result, next_papers={project: 'One decision?'})
            old = render.packet(legacy, '', self.fx.original, [], result)
            new = render.packet(updated, '', self.fx.original, [], result)
            self.assertNotIn('L0–L8', old)
            self.assertEqual('L0–L8' in new, project != 'icalp')

    def test_new_director_cannot_reintroduce_a_timer(self) -> None:
        self.change = lambda r, p: dict(p, budget=30) if r == 'director' else p
        with self.assertRaisesRegex(ValueError, 'unlimited'):
            self.plan()
        self.assertFalse(self.pending.exists())

    def test_council_must_redirect_stalled_nonfocus_without_unblinding_seats(self) -> None:
        self.fx.result['stalled_turns'] = {'last-iterate-sgd': 3}
        self.fx.receipt.write_text(json.dumps(self.fx.result))
        self.raw = self.fx.receipt.read_bytes()
        routes = {'last-iterate-sgd': 'Check a different hypothesis against the primary proof.'}
        self.change = lambda r, p: dict(p, redirections=routes) if len(self.calls) == 6 else p
        decision = self.plan()
        self.assertEqual([r for r, _ in self.calls], [*self.roles, 'director', 'director'])
        for _, prompt in self.calls[:4]:
            self.assertNotIn('last-iterate-sgd', prompt)
        self.assertIn('redirections', self.calls[4][1])
        self.assertIn('materially different', self.calls[4][1])
        self.assertEqual(self.plan(), decision)
        self.assertEqual(len(self.calls), 6)
        proposal = decision['proposal']
        self.assertIn(routes['last-iterate-sgd'], render.render(self.fx.result, proposal).decode())
        proposal['redirections'] = {'icalp': 'Wrong paper.'}
        with self.assertRaisesRegex(ValueError, 'redirections'):
            validation.validate_decision(decision, self.fx.result)

    def test_preview_retries_only_director_with_exact_control_correction(self) -> None:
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

    def test_partial_resume_reuses_blind_reports_and_never_substitutes_a_lead(self) -> None:
        self.change = lambda r, p: dict(p, lead='https://invented.invalid') if r == 'literature' else p
        with self.assertRaisesRegex(ValueError, 'lead'):
            self.plan()
        self.assertFalse(self.pending.exists())
        self.assertEqual(self.fx.receipt.read_bytes(), self.raw)
        self.change = lambda r, p: p
        self.plan()
        self.assertEqual([r for r, _ in self.calls], [*self.roles, 'literature', 'literature', 'literature', 'director'])

    def test_missing_dissent_and_changed_paper_do_not_publish(self) -> None:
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

    def test_already_run_study_is_a_decision_failure_not_an_automatic_retry(self) -> None:
        (self.fx.studies / 'trace-state.md').write_text('registered')
        with self.assertRaisesRegex(ValueError, 'existing trial'):
            self.plan()
        self.assertFalse(self.pending.exists())
        self.assertEqual(len(self.calls), 5)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)

    def test_valid_looking_rewrite_of_frozen_preview_cannot_ship(self) -> None:
        from research.tools import handoff
        d = self.plan()
        d['proposal']['test'] = 'Substitute a new study after review.'
        self.pending.write_bytes(handoff.encode(d))
        with self.assertRaisesRegex(ValueError, 'preview changed'):
            handoff.complete(lab=self.fx.lab)
        self.assertEqual(self.fx.plan.read_bytes(), self.fx.original)
        self.assertEqual(len(self.calls), 5)

    def test_broken_link_after_selection_reuses_the_exact_seal(self) -> None:
        import os
        link = os.link

        def interrupted(source: str | Path, target: Path) -> None:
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

    def test_real_checkout_needs_preview_before_publication(self) -> None:
        from research.tools import handoff
        with patch.object(common, 'ROOT', self.fx.lab.parent):
            with self.assertRaisesRegex(ValueError, 'fixture'):
                handoff.complete(lab=self.fx.lab, search=self.fx.search)
            with self.assertRaisesRegex(ValueError, 'make plan'):
                handoff.complete(lab=self.fx.lab)
            self.assertFalse(self.pending.exists())
            self.assertFalse(self.calls)
            self.plan()
            self.assertEqual(handoff.complete(lab=self.fx.lab), 'trace-state')

    def test_credentialed_search_hit_blocks_before_director(self) -> None:
        self.fx.search.return_value['queries'][0]['urls'].append('https://someone@example.com')
        with self.assertRaisesRegex(ValueError, 'credentialed'):
            self.plan()
        self.assertEqual(len(self.calls), 4)
        self.assertFalse(self.pending.exists())

    def test_seal_never_resamples_if_attempt_evidence_is_missing(self) -> None:
        self.plan()
        self.pending.unlink()  # crash before linking the already sealed selection
        folder = self.fx.lab.parent / 'build/dispatch/planning' / self.fx.result['plan_sha256']
        for path in folder.iterdir():
            if path.name != 'decision.json':
                path.unlink()
        with self.assertRaisesRegex(ValueError, 'sealed'):
            self.plan()
        self.assertEqual(len(self.calls), 5)
        self.assertFalse(self.pending.exists())

    def test_director_waits_for_four_validated_roles_and_order_is_stable(self) -> None:
        from threading import Barrier, Event, get_ident
        from research.tools import committee
        from unittest.mock import Mock

        owner = get_ident()
        gate = Barrier(4, timeout=5)
        done = Event()
        validated: list[str] = []
        validate = committee.validate_row
        director_prompts = []

        def verify(role: str, row: Record, papers: list[str], stalled: tuple[str, ...] = ()) -> object:
            self.assertEqual(get_ident(), owner)
            report = validate(role, row, papers, stalled)
            if role in self.roles:
                validated.append(role)
                if role == 'literature':
                    done.set()
            return report

        def invoke(prompt: str, *, searching: bool = False) -> Record:
            role = prompt.splitlines()[0].removeprefix('Role: ')
            if role == 'director':
                self.assertEqual(get_ident(), owner)
                self.assertCountEqual(validated, self.roles)
                director_prompts.append(prompt)
            else:
                self.assertNotEqual(get_ident(), owner)
                gate.wait()
                if role == 'explorer':
                    self.assertTrue(done.wait(5))
            return self.answer(prompt, searching=searching)

        with patch.dict('os.environ', AI_RESEARCH_PLANNER_JOBS='4'), \
             patch.object(committee, 'validate_row', side_effect=verify), \
             patch.object(next_search, 'search', side_effect=invoke):
            decision = self.plan()
        self.assertLess(validated.index('literature'), validated.index('explorer'))
        self.assertEqual(decision['planner_attempts'], 5)
        self.assertEqual(len(director_prompts), 1)
        with patch.dict('os.environ', AI_RESEARCH_PLANNER_JOBS='1'):
            self.assertEqual(self.plan(), decision)
        self.assertEqual(len(self.calls), 5)
        # Independent sequential rehearsal of the same prompt, never a production checkout.
        import tempfile
        from research.tools import planning
        with tempfile.TemporaryDirectory() as root:
            journal = planning.Journal(Path(root).resolve(), {}, Mock())
            # This fixture starts from the unlabelled, pre-team ICML plan.
            original = next_search.director_prompt(team=False, previous=True)
            context = director_prompts[0].split(original, 1)[1].split('\nIndependent advice', 1)[0]
            sequential = committee.select(journal, context, decision['plan_sha256'], ['icalp'], Mock(), previous=True)
        self.assertEqual(self.calls[-1][1], director_prompts[0])
        self.assertEqual(tuple(sequential['committee']), self.roles)
        self.assertEqual(sequential['committee'], decision['committee'])

    def test_invalid_jobs_blocks_before_first_reservation(self) -> None:
        with patch.dict('os.environ', AI_RESEARCH_PLANNER_JOBS='0'), self.assertRaisesRegex(ValueError, 'JOBS'):
            self.plan()
        self.assertFalse(self.calls)
        self.assertFalse(self.pending.exists())

    def test_sealed_recovery_keeps_original_calendar_and_calls_nobody(self) -> None:
        from research.tools import publication
        decision = self.plan()
        self.pending.unlink()
        with patch.object(publication, 'stage', return_value='A later conference stage.'):
            self.assertEqual(self.plan(), decision)
        self.assertEqual(len(self.calls), 5)
