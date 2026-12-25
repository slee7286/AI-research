import unittest
from datetime import datetime
from research.tools import publication as pub
from research.tools import handoff, next_search
from research.tools.common import sha


class Publication(unittest.TestCase):
    def test_proof_and_counterexample_grades_need_a_checkable_argument(self):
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

    def test_planner_preserves_scope_even_after_context_rotation(self):
        for term in ('theoretical machine learning', 'optimization', 'statistical learning theory',
                     'counterexample', 'quantifiers'):
            self.assertIn(term, next_search.PROMPT.lower())

    def test_planner_examples_use_the_exact_role_labels(self):
        import json

        prompt = next_search.PROMPT
        example, _ = json.JSONDecoder().raw_decode(prompt[prompt.index('{"study"'):])
        labels = [item['why'].partition(':')[0].lower() for item in example['ranked']]
        self.assertCountEqual(labels, next_search.ROLES)

    def test_aoe_boundaries(self):
        for instant, stage in [('2027-01-15T11:59:00+00:00', 'ABSTRACT'),
                               ('2027-01-15T12:00:00+00:00', 'PAPER'),
                               ('2027-01-23T12:00:00+00:00', 'RETARGET')]:
            self.assertTrue(pub.stage(datetime.fromisoformat(instant)).startswith(stage))
        self.assertIn('receipt', pub.stage(datetime.fromisoformat('2027-01-16T12:00:00+00:00')))

    def test_grade_requires_audit_trail(self):
        grade = dict(evidence='table 2', limitation='one population', reversal='new split',
                     ai_use='code, checked manually', paper_delta='narrow claim',
                     evidence_level='comparative', verdict='reject', cost='CPU time unknown')
        pub.audit(grade)
        for field in grade:
            with self.subTest(field=field), self.assertRaises(ValueError):
                pub.audit(grade | {field: ''})
        with self.assertRaises(ValueError):
            pub.audit(grade | {'evidence_level': 'measured'})
