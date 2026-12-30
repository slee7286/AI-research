import unittest

from research.tools import formal


class Formal(unittest.TestCase):
    def test_no_maturity_upgrades_without_evidence(self) -> None:
        for record in ({'maturity': 7}, {'maturity': True}, {'maturity': 4},
                       {'maturity': 5, 'formal_claim': 'MissingClaim'},
                       {'maturity': 6, 'formal_claim': 'Square'},
                       {'maturity': 3, 'formal_claim': '../unsafe'}):
            with self.subTest(record=record), self.assertRaises(ValueError):
                formal.maturity(record)
        formal.maturity({'maturity': 0})
        formal.maturity({'maturity': 3, 'formal_claim': 'Square'})

    def test_audit_rejects_unknown_axioms_holes_and_missing_reports(self) -> None:
        for report in ('', "'target' depends on axioms: [sorryAx]", "'target' depends on axioms: [Foo]",
                       "'wrong' does not depend on any axioms", "'target' depends on axioms: [native._axiom]"):
            with self.subTest(report=report), self.assertRaises(ValueError):
                formal.axioms(report, 'target')
        self.assertEqual(formal.axioms("'target' does not depend on any axioms", 'target'), [])
        self.assertEqual(formal.axioms("'target' depends on axioms: [propext, Classical.choice, Quot.sound]", 'target'),
                         ['Classical.choice', 'Quot.sound', 'propext'])

    def test_changed_freeze_or_proof_invalidates_receipt(self) -> None:
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            spec = folder / 'Statement.lean'
            body = folder / 'Proof.lean'
            spec.write_text('def Claim : Prop := False\n')
            body.write_text('theorem result : Claim := by trivial\n')
            frozen = formal.fingerprint(folder, {'fixture': 'test pins'})
            body.write_text('theorem result : Claim := by sorry\n')
            self.assertNotEqual(frozen, formal.fingerprint(folder, {'fixture': 'test pins'}))
            body.write_text('theorem result : Claim := by trivial\n')
            spec.write_text('def Claim : Prop := True\n')
            self.assertNotEqual(frozen, formal.fingerprint(folder, {'fixture': 'test pins'}))
            self.assertNotEqual(formal.fingerprint(folder, {'fixture': 'test pins'}), formal.fingerprint(folder, {'fixture': 'other pins'}))
