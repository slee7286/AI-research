"""High-intensity integration: disposable remote and real concurrent fixture clients only."""

import json
import os
from unittest.mock import patch

from research.tools import evidence, handoff, parallel, planning, publication, team
from research.tools.common import sha
from tests import test_committee
from tests.test_checkpoint import git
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

    def test_broken_ledger_target_stops_before_write_once_grade(self) -> None:
        self.integrate()
        for entry in ('[frozen](frozen.md#outcomes)', '[frozen](other.md)', '[frozen](frozen.md#missing)',
                      '[Frozen](frozen.md#outcomes) ](frozen.md)'):
            self.ledger.write_text(entry + '\n')
            git(self.root, 'commit', '-qm', 'Update ledger target', '--', 'research/experiments/README.md')
            git(self.root, 'push', '-q', 'origin', 'main')
            for preview in (True, False):
                with self.subTest(entry=entry, preview=preview), self.assertRaisesRegex(ValueError, 'ledger link'):
                    team.grade(self.key, self.lab, preview=preview)
                self.assertFalse(self.grade.exists())

    def test_sealed_outcomes_grade_requires_exact_tooling_merge(self) -> None:
        self.integrate()
        # Simulate an already saved pre-fix grade in the disposable lab, not a new submission.
        self.ledger.write_text('[frozen](frozen.md#outcomes)\n')
        git(self.root, 'commit', '-qm', 'Link outcomes', '--', 'research/experiments/README.md')
        git(self.root, 'push', '-q', 'origin', 'main')
        original = git(self.root, 'rev-parse', 'HEAD')
        record = dict(evidence=team.evidence(self.key, self.lab), integrated=original,
                      trial_sha256=sha(self.trial.read_bytes()), focus=self.focus, arms=self.record['arms'])
        grade = planning.canonical(team.compose(self.plan.read_bytes(), record)) + b'\n'
        self.grade.write_bytes(grade)
        backlog, ledger = self.backlog.read_bytes(), self.ledger.read_bytes()
        pins = (self.key, original, sha(grade), sha(backlog), sha(ledger))
        self.enterContext(patch.object(evidence, 'OUTCOMES_PINS', pins))
        committee = test_committee.Committee()
        self.addCleanup(committee.doCleanups)
        committee.setUp()
        committee.focus = self.focus
        with self.assertRaisesRegex(ValueError, 'ledger link'):
            handoff.complete(lab=self.lab, preview=True)
        git(self.root, 'switch', '-qc', 'tooling')
        files = ('research/tools/evidence.py', 'research/tools/handoff.py', 'tests/test_intensity.py')
        for path in files:
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text('# offline fixture\n')
        git(self.root, 'add', '--', *files)
        git(self.root, 'commit', '-qm', 'Fixture tooling')
        with self.assertRaisesRegex(ValueError, 'checkpoint'):
            team.check_trial(self.lab, self.plan.read_bytes(), team.read(self.grade), live=True)
        git(self.root, 'switch', '-qc', 'mixed', original)
        git(self.root, 'restore', '--staged', '--worktree', '--source=tooling', '--', *files)
        self.overview.write_text(self.overview.read_text() + 'Altered portfolio.\n')
        git(self.root, 'add', '--', 'research/README.md')
        git(self.root, 'commit', '-qm', 'Fixture tooling plus research changes')
        git(self.root, 'switch', '-qc', 'bad-deployment', original)
        git(self.root, 'merge', '--no-ff', '-qm', 'Mixed fixture', 'mixed')
        with self.assertRaisesRegex(ValueError, 'checkpoint'):
            team.check_trial(self.lab, self.plan.read_bytes(), team.read(self.grade), live=True)
        git(self.root, 'switch', '-q', 'main')
        git(self.root, 'merge', '--no-ff', '-qm', 'Deploy fixture tooling', 'tooling')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.assertFalse(evidence.outcomes_merge(self.lab, 'other:' + self.key.split(':')[1]))
        with patch.object(evidence, 'OUTCOMES_PINS', (self.key, original, '0' * 64, sha(backlog), sha(ledger))):
            with self.assertRaisesRegex(ValueError, 'ledger link'):
                handoff.complete(lab=self.lab, preview=True)
        for file in (self.grade, self.ledger, self.backlog, self.root / files[0]):
            data = file.read_bytes()
            file.write_bytes(data + b'\n')
            with self.subTest(path=file.name), self.assertRaises(ValueError):
                handoff.complete(lab=self.lab, preview=True)
            file.write_bytes(data)
        self.assertFalse((self.root / 'build/dispatch/planning' / self.key.split(':')[1]).exists())
        self.assertEqual(committee.calls, [])
        self.assertIn('RECOVER grade', team.cycle(self.lab))
        handoff.complete(lab=self.lab, preview=True)
        reviewed = sha((self.lab / '.handoff-pending.json').read_bytes())
        team.finish(self.key, reviewed, self.lab)
        self.assertEqual(len(committee.calls), 5)
        self.assertEqual((self.grade.read_bytes(), self.backlog.read_bytes(), self.ledger.read_bytes()),
                         (grade, backlog, ledger))
        self.store.rename(self.root.parent / 'offline')
        self.assertIn('Team decisions verified', team.verify(self.key, self.lab))

    def test_sixteen_authenticated_sessions_seven_decisions(self) -> None:
        self.programme()
        self.select(self.active)
        self.enterContext(patch.dict(os.environ, LANES='16'))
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
        for name in self.active + SUPPORT:
            lane = self.store / name
            shared = name in ('adaptive-sgd', 'last-iterate-sgd')
            self.assertEqual((lane / 'work/research/proofs/sgd-programme.md').exists(), shared)
            brief = (lane / 'brief.txt').read_text()
            self.assertEqual('sgd-programme.md' in brief, shared)
            if shared:
                self.assertIn(f'Question: Test {name}?', brief)
                self.assertIn('paper/adaptive-sgd/' if name == 'adaptive-sgd'
                              else 'unassigned/last-iterate-sgd.md', brief)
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
