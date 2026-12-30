import unittest
from datetime import datetime
from research.tools import publication as pub
from research.tools import handoff, next_search
from research.tools.common import sha


class Publication(unittest.TestCase):
    def test_proof_and_counterexample_grades_need_a_checkable_argument(self) -> None:
        plan = b'theory question'
        grade = dict(verdict='pass', plan_sha256=sha(plan), finding='Fixture only',
                     evidence='proof.tex', limitation='conditional', reversal='failed lemma',
                     paper_delta='narrow claim', ai_use='derivation', cost='not measured')
        details = dict(statement='forall x', assumptions='x real', prior_result='prior lemma',
                       argument='direct', independent_check='separate derivation')
        for kind in ('proof', 'counterexample'):
            result = dict(grade, **details, evidence_level=kind)
            for field in details:
                with self.subTest(kind=kind, field=field), self.assertRaisesRegex(ValueError, field):
                    pub.audit(result | {field: ' '})
            pub.audit(result)
            handoff.validate_result(result, plan, require_level=True)
            packet = handoff.packet('', '', plan, [], result)
            self.assertIn(details['statement'], packet)
            self.assertIn(details['assumptions'], packet)

    def test_planner_preserves_scope_even_after_context_rotation(self) -> None:
        for term in ('theoretical machine learning', 'optimization', 'statistical learning theory',
                     'counterexample', 'quantifiers'):
            self.assertIn(term, next_search.PROMPT.lower())

    def test_planner_examples_use_the_exact_role_labels(self) -> None:
        import json

        prompt = next_search.PROMPT
        example, _ = json.JSONDecoder().raw_decode(prompt[prompt.index('{"study"'):])
        labels = [item['why'].partition(':')[0].lower() for item in example['ranked']]
        self.assertCountEqual(labels, next_search.ROLES)

    def test_icml_reminder_keeps_profile_check_without_reopening_eligibility(self) -> None:
        reminder = pub.stage(datetime.fromisoformat('2026-12-31T18:00:00+00:00')).splitlines()[0]
        self.assertTrue(reminder.startswith('ABSTRACT: ICML'))
        self.assertNotIn('reviewer', reminder.lower())
        self.assertIn('profile activation and completeness', reminder.lower())

    def test_aoe_boundaries_keep_later_papers_open(self) -> None:
        for day, before, after in [('01-15', 'ABSTRACT: ICML', 'PAPER: ICML'),
                                   ('01-23', 'PAPER: ICML', 'PAPER: COLT'),
                                   ('01-30', 'PAPER: COLT', 'PAPER: ICALP Track A'),
                                   ('02-11', 'PAPER: ICALP Track A', 'PAPER: UAI'),
                                   ('02-27', 'PAPER: UAI', 'CLOSED:')]:
            with self.subTest(day=day):
                last = pub.stage(datetime.fromisoformat(f'2027-{day}T11:59:59+00:00'))
                following = pub.stage(datetime.fromisoformat(f'2027-{day}T12:00:00+00:00'))
                self.assertTrue(last.startswith(before), last)
                self.assertTrue(following.startswith(after), following)
                self.assertNotIn(before, following)
        self.assertIn('receipt', pub.stage(datetime.fromisoformat('2027-01-16T12:00:00+00:00')))
        self.assertNotIn('PAPER:', following)

    def test_four_tracks_reach_the_agent_planner_and_public_calendar(self) -> None:
        import re
        from research.tools import study

        calendar = pub.stage(datetime.fromisoformat('2026-12-25T18:00:00+00:00'))
        expected = {'last-iterate-sgd': ('ICML', '2027-01-22'), 'colt': ('COLT', '2027-01-29'),
                    'icalp': ('ICALP Track A', '2027-02-10'), 'uai': ('UAI', '2027-02-26')}
        for prompt in (study.PORTFOLIO, next_search.PROMPT, calendar):
            for paper, (venue, due) in expected.items():
                self.assertIn(venue, prompt)
                self.assertIn(due, prompt)
            self.assertIn('2027-01-14', prompt)
        for prompt in (study.PORTFOLIO, next_search.PROMPT):
            self.assertIn('exactly four', prompt)
            self.assertNotIn('no paper quota', prompt)
            for paper in expected:
                self.assertIn(paper, prompt)
        self.assertEqual(pub.TRACKS, expected)
        overview = (handoff.LAB / 'README.md').read_text().split('## Decision context')[0]
        self.assertCountEqual(re.findall(r'^\|\[([^]]+)\]', overview, re.M), expected)

    def test_icml_agenda_is_discoverable_without_issuing_a_new_plan(self) -> None:
        from research.tools import study

        notes = (handoff.LAB / handoff.BACKLOG).read_text()
        handoff.backlog_question(notes)
        for text in (study.PORTFOLIO, (handoff.LAB / 'agent-lab.md').read_text()):
            self.assertIn(handoff.BACKLOG, text)
        self.assertIn('backlog', next_search.PROMPT)

    def test_grade_requires_audit_trail(self) -> None:
        grade = dict(evidence='table 2', limitation='one population', reversal='new split',
                     ai_use='code, checked manually', paper_delta='narrow claim',
                     evidence_level='comparative', verdict='reject', cost='CPU time unknown')
        pub.audit(grade)
        for field in grade:
            with self.subTest(field=field), self.assertRaises(ValueError):
                pub.audit(grade | {field: ''})
        with self.assertRaises(ValueError):
            pub.audit(grade | {'evidence_level': 'measured'})
