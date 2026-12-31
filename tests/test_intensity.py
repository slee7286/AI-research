"""High-intensity integration: disposable remote and real concurrent fixture clients only."""

import json
import os
from unittest.mock import patch

from research.tools import handoff, parallel, publication, team
from research.tools.common import sha
from tests.test_parallel import WORKER
from tests.test_team import Lifecycle

PAPERS = [*publication.TRACKS, 'reward-blind-rl', 'anytime-memory', 'last-iterate-sgd']
SUPPORT = ['support.' + p for p in PAPERS] + ['audit.credits', 'audit.consistency']

# Keep the normal process barrier and event stream. Support gets only tracked files.
CHECK = '''if '.' in paper:
    assert args[args.index('-t') + 1] == 'file'
    assert paper in brief and 'non-voting' in brief
    assert not Path('data/literature').exists() and not list(Path('data/sources').iterdir())
    drafts = sorted(Path('research/paper').glob('*/draft.md')) + sorted(Path('research/unassigned').glob('*.md'))
    assert len(drafts) == (7 if paper.startswith('audit.') else 1)
    draft = drafts[0]
else:
'''


class Intensity(Lifecycle):
    tracks = publication.TRACKS
    owner = publication.ICML_ID
    marker = '<!-- research-team:v2 -->\nSupport: seven project maps; audit.credits; audit.consistency'
    namespace = 'team'
    focus = 'reward-blind-rl'

    def setUp(self) -> None:
        super().setUp()
        self.active = PAPERS.copy()
        self.select(self.active)
        self.enterContext(patch.dict(os.environ, LANES='16'))
        start, end = WORKER.index('assert paper in brief'), WORKER.index('barrier =')
        self.cli.write_text(WORKER[:start] + CHECK + ''.join('    ' + line for line in
                            WORKER[start:end].splitlines(keepends=True)) + WORKER[end:].replace(
                                'if fault != \'no-read\':', "if paper.startswith('audit.'):\n"
                                "    for d in drafts: tool('read_file', dict(path=str(d)), dict(content=d.read_text()))\n"
                                "elif fault != 'no-read':"))


    def support_notes(self) -> str:
        support = team.evidence(self.key, self.lab)['support']
        return ''.join(f"Support review: {s} {support[s]['state']} checked scope or excluded failure.\n"
                       for s in SUPPORT)

    def test_sixteen_authenticated_sessions_seven_decisions(self) -> None:
        self.prepare()
        team.run(self.key, self.lab)
        data = team.evidence(self.key, self.lab)
        self.assertEqual(set(data['receipts']), set(self.active))
        self.assertEqual(set(data['support']), set(SUPPORT))
        rows = [team.read(self.store / lane / 'receipt.json') for lane in self.active + SUPPORT]
        self.assertEqual({r['state'] for r in rows}, {'candidate'})
        self.assertEqual(len({r['session'] for r in rows}), 16)
        self.assertEqual(len({r['binding'] for r in rows}), 16)
        self.assertEqual(len(list(self.barrier.iterdir())), 16)
        with self.assertRaisesRegex(ValueError, 'reserved'):
            team.run(self.key, self.lab)

    def test_require_support_accounting_and_replay_offline(self) -> None:
        with patch.dict(os.environ, {'FAULT_support.colt': 'outside'}):
            committee, reviewed = self.stage_decision()
        grade = team.read(self.grade)
        proof = grade['team']['evidence']
        self.assertEqual(proof['support']['support.colt']['state'], 'failed')
        self.assertEqual(proof['receipts']['colt']['state'], 'candidate')
        self.assertEqual(set(grade['team']['arms']), set(self.active))
        self.assertEqual(len(committee.calls), 5)
        before = self.plan.read_bytes()
        report = team.finish(self.key, reviewed, self.lab)
        self.store.rename(self.root.parent / 'offline')
        self.select([self.focus, 'colt'])
        self.assertEqual(handoff.check(self.lab), 'trace-state')
        self.assertEqual(team.verify(self.key, self.lab), report)
        del proof['support']['audit.credits']
        with self.assertRaisesRegex(ValueError, 'support'):
            team.check_trial(self.lab, before, grade, live=False)

    def test_no_silent_support_or_unaccounted_attempts(self) -> None:
        with patch.object(self, 'support_notes', return_value=''):
            self.integrate()
        with self.assertRaisesRegex(ValueError, 'support review'):
            team.grade(self.key, self.lab, preview=True)

    def test_support_notes_cannot_replace_scientific_review(self) -> None:
        self.integrate()
        team.grade(self.key, self.lab)
        grade = team.read(self.grade)
        # The fixture appends all support notes under the last paper's review.
        trial = self.trial.read_text().replace(f'Checked {self.active[-1]}.\n', '')
        self.trial.write_text(trial)
        grade['team']['trial_sha256'] = sha(self.trial.read_bytes())
        with self.assertRaisesRegex(ValueError, 'independent review'):
            team.check_trial(self.lab, self.plan.read_bytes(), grade, live=False)

    def test_missing_or_duplicate_role_never_reserves(self) -> None:
        self.prepare()
        for line in ('', self.marker + '\n' + self.marker, '<!-- research-team:v2 -->'):
            with self.subTest(line=line), self.assertRaises(ValueError):
                team.registration(self.registration.replace(self.marker, line).encode(), self.key)
        self.trial.write_text(self.registration.replace('## Arm: colt', '## Arm: foreign'))
        with self.assertRaises(ValueError):
            team.run(self.key, self.lab)
        self.assertFalse(team.reservation(self.lab, self.key).exists())

    def test_changed_role_missing_receipt_and_tampered_events(self) -> None:
        self.prepare()
        team.run(self.key, self.lab)
        path = self.store / 'audit.credits/receipt.json'
        row = path.read_bytes()
        path.unlink()
        with self.assertRaisesRegex(ValueError, 'unknown completion'):
            team.review(self.key, self.lab)
        path.write_text(json.dumps(dict(json.loads(row), binding='0' * 64)))
        with self.assertRaisesRegex(ValueError, 'binding'):
            team.review(self.key, self.lab)
        path.write_bytes(row)
        manifest = self.store / 'manifest.json'
        original = manifest.read_bytes()
        data = json.loads(original)
        data['support']['audit.credits'] = data['support']['audit.consistency']
        manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'support roster'):
            team.review(self.key, self.lab)
        manifest.write_bytes(original)
        with path.with_name('events.jsonl').open('ab') as stream:
            stream.write(b'\n')
        with self.assertRaisesRegex(ValueError, 'events'):
            team.review(self.key, self.lab)

    def test_forbidden_support_operations_do_not_contribute(self) -> None:
        self.prepare()
        with patch.dict(os.environ, {'FAULT_support.uai': 'early', 'FAULT_support.icalp': 'no-read'}):
            team.run(self.key, self.lab)
        proof = team.evidence(self.key, self.lab)
        for project in ('uai', 'icalp'):
            self.assertEqual(proof['support']['support.' + project]['state'], 'failed')
            self.assertEqual(proof['receipts'][project]['state'], 'candidate')
        lane = self.store / 'audit.consistency'
        (lane / 'work/out/extra').touch()
        with self.assertRaisesRegex(ValueError, 'support output'):
            parallel.collect(lane, 'gpt-6.3-astra', registered=self.key)

    def test_duplicate_session_across_primary_and_support(self) -> None:
        self.prepare()
        with patch.dict(os.environ, {'FAULT_audit.credits': 'shared'}), self.assertRaisesRegex(ValueError, 'distinct sessions'):
            team.run(self.key, self.lab)
            team.review(self.key, self.lab)

    def test_support_cannot_replace_primary(self) -> None:
        with patch.dict(os.environ, {'FAULT_colt': 'no-read'}):
            self.integrate()
        with self.assertRaisesRegex(ValueError, 'failed worker'):
            team.grade(self.key, self.lab, preview=True)
