"""Exercise team and legacy lifecycles against a disposable main and bare origin."""

import json
import os
import subprocess
import time
from pathlib import Path
from unittest.mock import patch

from research.tools import checkpoint, dispatch, handoff, parallel, publication, resources, study, team
from research.tools.common import sha
from research.tools.models import Record
from tests import test_committee
from tests import test_parallel as fixture
from tests.test_checkpoint import git

PAPERS = publication.LEGACY_TRACKS


class Lifecycle(fixture.PaperLab):
    tracks = PAPERS
    owner = publication.PREVIOUS_ICML_ID
    marker = '<!-- four-paper:v1 -->'
    namespace = 'four'
    focus = 'icalp'

    def setUp(self) -> None:
        super().setUp()
        self.active = list(self.tracks)
        self.store = self.root / 'build' / self.namespace / self.key.split(':')[1]
        self.trial = self.studies / 'frozen.md'
        self.ledger = self.studies / 'README.md'
        self.backlog = self.lab / handoff.BACKLOG
        self.backlog.write_text('Next ICML: D1: Original?\n' + ''.join(
            f'## D{i} Topic\n' for i in range(1, 10)) + '\n## Cycle log\n')
        self.overview = self.lab / 'README.md'
        self.overview.write_text(self.overview.read_text() + '\n## Decision context\n' + ''.join(
            f'- {slot}: Original.\n' for slot in handoff.SLOTS))
        git(self.root, 'add', 'research')
        git(self.root, 'commit', '-qm', 'Start with backlog and decision context')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.tip = git(self.root, 'rev-parse', 'HEAD')
        self.enterContext(patch.object(handoff, 'ROOT', self.root))
        self.enterContext(patch.object(handoff, 'LAB', self.lab))

    def prepare(self) -> None:
        self.registration = f'Original key: {self.key}\n{self.marker}\n'
        for paper in self.active:
            self.registration += (f'\n## Arm: {paper}\nQuestion: Test {paper}?\n'
                                  'Control: Fixed control.\nTest: Check the implication.\n'
                                  'Pass: Follows.\nFail: Counterexample.\nStop: Missing text.\n')
        self.registration += '\n## Outcomes\n'
        self.trial.write_text(self.registration)
        self.ledger.write_text(self.ledger.read_text() + '[Frozen](frozen.md)\n')

    def integrate(self) -> None:
        self.prepare()
        team.run(self.key, self.lab)
        self.grade = self.studies / 'frozen-result.json'
        self.draft = self.store / 'grade.json'
        self.record: Record = dict(reviewed=team.review(self.key, self.lab), focus=self.focus, arms={})
        paths = ['research/experiments/frozen.md', checkpoint.LEDGER, 'research/README.md']
        self.ledger.write_text(self.ledger.read_text() + 'Negative findings retained.\n')
        self.overview.write_text(self.overview.read_text().replace('written|', 'reviewed|'))
        for paper in self.active:
            self.trial.write_text(self.trial.read_text() + f'\n## Review: {paper}\nChecked {paper}.\n')
            path = (f'research/paper/{paper}/draft.md' if paper in self.tracks
                    else f'research/unassigned/{paper}.md')
            (self.root / path).write_text(f'Qualified statement for {paper}.\n')
            paths.append(path)
            question = 'D1: New result?' if paper == self.owner else f'New {paper} question?'
            if paper == self.focus:
                question = 'Preferred question?'
            self.record['arms'][paper] = dict(
                grade=dict(verdict='reject', finding=f'{paper} implication fails.', evidence_level='comparative',
                           evidence='Trial section for ' + paper, limitation='One case', reversal='Stronger result',
                           independent_check='Recomputed ' + paper, ai_use='Worker plus review',
                           paper_delta='Narrowed scope', cost='One minute'),
                stalled_turns=0, next=dict(question=question, control='Control', test='Check',
                                           **{'pass': 'Holds', 'fail': 'Does not hold', 'stop': 'Missing data'}))
        if notes := self.support_notes():
            self.trial.write_text(self.trial.read_text() + notes)
        checkpoint.save(self.key, 'Integrate evidence', paths, lab=self.lab)
        tag = 'D1' if self.owner in self.active else 'deferred'
        self.backlog.write_text(self.backlog.read_text().replace('D1: Original?', 'D1: New result?') +
                                f'- [frozen](experiments/frozen.md) — {tag}: Check logged.\n')
        self.draft.write_text(json.dumps(self.record))

    def support_notes(self) -> str:
        return ''

    def stage_decision(self) -> tuple[test_committee.Committee, str]:
        self.integrate()
        team.grade(self.key, self.lab)
        committee = test_committee.Committee()
        self.addCleanup(committee.doCleanups)
        committee.setUp()
        committee.focus = self.focus
        handoff.complete(lab=self.lab, preview=True)
        self.assertEqual(len(committee.calls), 5)
        self.assertIn('team-finish', team.cycle(self.lab))
        return committee, sha((self.lab / '.handoff-pending.json').read_bytes())


class Legacy(Lifecycle):
    def test_integrator_has_no_turn_ceiling(self) -> None:
        with patch.object(subprocess, 'run') as invoke:
            team.launch_integrator(self.lab, 'fixture')
        args = invoke.call_args.args[0]
        self.assertEqual(args[args.index('--max-turns') + 1], '0')
        self.assertEqual(args[args.index('--reasoning') + 1], 'xhigh')
        self.assertIsNone(invoke.call_args.kwargs.get('timeout'))

    def test_single_prompt_and_registration_before_dispatch(self) -> None:
        self.assertIn('make team-run', team.prompt(self.lab))
        self.assertIn('TRIAGE', team.cycle(self.lab))
        self.assertFalse(self.store.exists())
        self.prepare()
        team.run(self.key, self.lab)
        manifest = json.loads((self.store / 'manifest.json').read_bytes())
        self.assertIsNone(manifest['minutes'])
        self.assertEqual(manifest['revision'], git(self.remote, 'rev-parse', 'main'))
        self.assertEqual(self.registration.rstrip(), git(self.remote, 'show', 'main:research/experiments/frozen.md'))
        for paper in self.active:
            lane = self.store / paper
            brief = (lane / 'brief.txt').read_text()
            self.assertIn(f'Test {paper}?', brief)
            self.assertIn('3 stagnant turns', brief)
            self.assertIn('council', brief)
            self.assertNotIn('1 GB scratch', brief)
            self.assertIn('binding' if paper == 'colt' else 'out of scope', brief)
            self.assertNotIn('Local candidate work only', brief)
            self.assertEqual((lane / 'work/research/experiments/frozen.md').read_text(), self.registration)
            self.assertEqual(json.loads((lane / 'receipt.json').read_bytes())['state'], 'candidate')
        self.assertIn('team-review', study.cycle(self.lab))
        with self.assertRaisesRegex(ValueError, 'registered|reserved'):
            team.run(self.key, self.lab)

    def test_review_requires_exact_resource_terms_of_published_plan(self) -> None:
        self.prepare()
        team.run(self.key, self.lab)
        path = self.store / 'manifest.json'
        manifest = json.loads(path.read_bytes())
        manifest['minutes'] = 30
        path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, 'resource policy'):
            team.review(self.key, self.lab)

    def test_legacy_plan_keeps_deadline_without_amendment(self) -> None:
        self.plan.write_text('<!-- study: frozen -->\n**Papers:** colt\n**Budget:** 5 min total\n')
        git(self.root, 'commit', '-qam', 'Legacy finite plan')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.key = 'frozen:' + sha(self.plan.read_bytes())
        self.store = self.store.parent / self.key.split(':')[1]
        self.prepare()
        team.run(self.key, self.lab)
        self.assertEqual(team.read(self.store / 'manifest.json')['minutes'], 5)
        self.assertIn('within 5 minutes', (self.store / 'icalp/brief.txt').read_text())
        team.review(self.key, self.lab)

    def test_missing_budget_keeps_old_default_for_review_only(self) -> None:
        self.plan.write_text('<!-- study: frozen -->\n**Papers:** colt\n')
        git(self.root, 'commit', '-qam', 'Legacy plan without a budget')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.key = 'frozen:' + sha(self.plan.read_bytes())
        self.store = self.store.parent / self.key.split(':')[1]
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'explicit resource budget'):
            team.run(self.key, self.lab)
        self.assertFalse(self.store.exists())

        # Reproduce only the old launcher's default, not the review path.
        with patch.object(resources, 'minutes', return_value=30):
            team.run(self.key, self.lab)
        path = self.store / 'manifest.json'
        manifest = team.read(path)
        self.assertEqual(manifest['minutes'], 30)
        team.review(self.key, self.lab)
        manifest['minutes'] = None
        path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, 'resource policy'):
            team.review(self.key, self.lab)

    def test_workspace_failure_preserves_the_original_dispatch_right(self) -> None:
        self.prepare()
        ready = team.reservation(self.lab, self.key)
        prepare = parallel.prepare
        launch = parallel.launch

        def fail_setup(root: Path, lane: Path, paper: str, spec: Record) -> None:
            prepare(root, lane, paper, spec)
            raise OSError('workspace full')

        with patch.object(parallel, 'prepare', side_effect=fail_setup), \
                patch.object(parallel, 'launch') as start:
            with self.assertRaisesRegex(OSError, 'workspace full'):
                team.run(self.key, self.lab)
            start.assert_not_called()
        self.assertFalse(self.store.exists())
        self.assertEqual(list(self.store.parent.iterdir()), [ready])
        self.assertIn('team-run', team.cycle(self.lab))
        original = ready.stat().st_ino

        def start_once(lane: Path, model: str) -> subprocess.Popen[bytes]:
            self.assertFalse(ready.exists())
            self.assertEqual((self.store / 'reservation.json').stat().st_ino, original)
            self.assertEqual(team.read(self.store / 'manifest.json')['inputs'].keys(), PAPERS.keys())
            return launch(lane, model)

        with patch.object(parallel, 'launch', side_effect=start_once):
            team.run(self.key, self.lab)
        team.review(self.key, self.lab)

    def test_failed_reservation_move_withdraws_only_the_unstarted_batch(self) -> None:
        self.prepare()
        ready = team.reservation(self.lab, self.key)
        rename = Path.rename

        def fail_move(path: Path, target: Path) -> Path:
            if path == ready:
                self.assertTrue((self.store / 'manifest.json').is_file())
                raise OSError('cannot consume reservation')
            return rename(path, target)

        with patch.object(Path, 'rename', fail_move), patch.object(parallel, 'launch') as start:
            with self.assertRaisesRegex(OSError, 'cannot consume reservation'):
                team.run(self.key, self.lab)
            start.assert_not_called()
        self.assertTrue(ready.is_file())
        self.assertFalse(self.store.exists())

    def test_partial_startup_records_failure_and_reviews_remaining_workers_once(self) -> None:
        self.prepare()
        failed = list(PAPERS)[1]
        launch = parallel.launch
        attempts = []

        def start(lane: Path, model: str) -> subprocess.Popen[bytes]:
            attempts.append(lane.name)
            if lane.name == failed:
                (self.barrier / failed).touch()  # Release the three fixture processes.
                raise OSError('spawn refused')
            return launch(lane, model)

        with patch.object(parallel, 'launch', side_effect=start):
            team.run(self.key, self.lab)
            team.review(self.key, self.lab)
            with self.assertRaisesRegex(ValueError, 'registered|reserved'):
                team.run(self.key, self.lab)
        self.assertEqual(attempts, list(PAPERS))
        for paper in self.active:
            row = team.read(self.store / paper / 'receipt.json')
            self.assertEqual(row['state'], 'failed' if paper == failed else 'candidate')
            if paper == failed:
                self.assertIn('spawn refused', row['error'])
                self.assertIsNone(row['events_sha256'])
        (self.store / failed / 'events.jsonl').touch()
        with self.assertRaisesRegex(ValueError, 'changed'):
            team.review(self.key, self.lab)

    def test_review_binds_raw_events_for_every_worker_state(self) -> None:
        self.prepare()
        with patch.dict(os.environ, FAULT_colt='partial', FAULT_uai='hang'), \
                patch.object(parallel, 'worker_deadline', side_effect=lambda _: time.monotonic() + 1):
            team.run(self.key, self.lab)
        team.review(self.key, self.lab)
        for paper, state in [('icalp', 'candidate'), ('colt', 'failed'), ('uai', 'timeout')]:
            lane = self.store / paper
            events = lane / 'events.jsonl'
            raw = events.read_bytes()
            with self.subTest(state=state):
                row = team.read(lane / 'receipt.json')
                self.assertEqual(row['state'], state)
                self.assertEqual(row['events_sha256'], sha(raw))
                events.write_bytes(raw + b'\n')  # No change to the parsed result.
                with self.assertRaisesRegex(ValueError, 'changed'):
                    team.review(self.key, self.lab)
            events.write_bytes(raw)

    def test_missing_arm_or_different_key_never_publishes(self) -> None:
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'frozen plan'):
            team.run('other:' + '0' * 64, self.lab)
        self.trial.write_text(self.registration.replace('## Arm: uai', '## Arm: fifth'))
        with self.assertRaisesRegex(ValueError, 'four'):
            team.run(self.key, self.lab)
        self.assertEqual(self.tip, git(self.remote, 'rev-parse', 'main'))
        self.assertFalse(self.store.exists())

    def test_read_frozen_plan_and_arm_before_work_and_pin_local_sources(self) -> None:
        papers = self.root / 'data/four/colt'
        papers.mkdir(parents=True)
        (papers / 'source.pdf').write_bytes(b'%PDF-1.4\nFixture only')
        self.prepare()
        with patch.dict(os.environ, FAULT_uai='no-registration'):
            team.run(self.key, self.lab)
        row = json.loads((self.store / 'uai/receipt.json').read_bytes())
        self.assertEqual(row['state'], 'failed')
        self.assertIn('registration', row['error'])
        self.assertFalse((self.store / 'uai/work/data/sources/source.pdf').exists())
        source = self.store / 'colt/work/data/sources/source.pdf'
        self.assertEqual(source.read_bytes(), (papers / 'source.pdf').read_bytes())
        team.review(self.key, self.lab)
        source.write_bytes(b'drift')
        with self.assertRaisesRegex(ValueError, 'sources'):
            team.review(self.key, self.lab)

    def test_shell_entry_requires_verified_closeout_even_if_hermes_exits_zero(self) -> None:
        with patch.object(team, 'launch_integrator') as launch:
            with self.assertRaisesRegex(ValueError, 'not closed'):
                team.auto(self.lab)
            launch.assert_called_once()
            self.assertIn(self.key, launch.call_args.args[1])
            self.assertFalse(self.store.exists())

    def test_shell_entry_rechecks_the_original_key(self) -> None:
        def integrate(lab: Path, prompt: str) -> None:
            self.assertEqual(lab, self.lab)
            self.assertIn('make team-grade', prompt)
            _, reviewed = self.stage_decision()
            team.finish(self.key, reviewed, self.lab)

        with patch.object(team, 'launch_integrator', side_effect=integrate) as launch:
            self.assertIn('Four decisions verified', team.auto(self.lab))
            launch.assert_called_once()
        self.assertFalse((self.studies / 'trace-state.md').exists())

    def test_registration_push_recovery_consumes_only_an_unused_local_reservation(self) -> None:
        self.prepare()
        hook = self.remote / 'hooks/pre-receive'
        hook.parent.mkdir(exist_ok=True)
        hook.write_text('#!/bin/sh\nexit 1\n')
        hook.chmod(0o755)
        with self.assertRaisesRegex(ValueError, 'retry'):
            team.run(self.key, self.lab)
        self.assertIn('RECOVER push', team.cycle(self.lab))
        hook.unlink()
        with patch.object(team, 'launch_integrator', side_effect=lambda *_: checkpoint.retry(self.root)):
            self.assertIn('push only', team.auto(self.lab))
        self.assertFalse(self.store.exists())
        self.assertIn('team-run', team.cycle(self.lab))
        team.run(self.key, self.lab)
        team.review(self.key, self.lab)
        self.store.rename(self.root.parent / 'lost')
        self.assertIn('team-review', team.cycle(self.lab))
        with self.assertRaisesRegex(ValueError, 'registered'):
            team.run(self.key, self.lab)

    def test_four_grades_share_one_handoff_not_one_verdict(self) -> None:
        self.integrate()
        self.record['arms']['uai']['grade']['verdict'] = 'keep'
        self.draft.write_text(json.dumps(self.record))
        team.grade(self.key, self.lab)
        saved = json.loads(self.grade.read_bytes())
        self.assertEqual(saved['verdict'], 'reject')
        self.assertEqual(saved['four']['arms']['uai']['grade']['verdict'], 'keep')
        self.assertEqual(set(saved['stalled_turns']), set(PAPERS))
        self.assertEqual(saved['next_papers'], {'icalp': 'Preferred question?'})
        context = handoff.packet(self.overview.read_text(), self.ledger.read_text(),
                                 self.plan.read_bytes(), [], saved)
        self.assertIn('icalp implication fails.', context)
        self.assertIn('uai: keep', context)
        self.assertIn('RECOVER grade', study.cycle(self.lab))
        with self.assertRaises(ValueError):
            team.grade(self.key, self.lab)
        self.assertFalse((self.studies / 'archive/frozen').exists())

    def test_incomplete_grades_and_report_drift_cannot_be_published(self) -> None:
        self.integrate()
        self.record['arms']['colt']['grade'].pop('independent_check')
        self.draft.write_text(json.dumps(self.record))
        with self.assertRaisesRegex(ValueError, 'independent_check'):
            team.grade(self.key, self.lab)
        self.assertFalse(self.grade.exists())
        (self.store / 'uai/work/out/report.md').write_text('silently changed')
        with self.assertRaisesRegex(ValueError, 'changed'):
            team.review(self.key, self.lab)

    def test_preview_is_read_only_and_post_grade_manuscript_drift_stops_planning(self) -> None:
        self.integrate()
        packet = team.grade(self.key, self.lab, preview=True)
        assert packet is not None
        self.assertIn('Selected arm: icalp', packet)
        self.assertFalse(self.grade.exists())
        team.grade(self.key, self.lab)
        snapshot = handoff.closeout_state(self.lab)
        _, _, sent, _, _ = handoff.review_grade(self.lab, self.plan.read_bytes(), self.grade.read_bytes(), snapshot)
        self.assertEqual(packet, sent)
        (self.lab / 'paper/uai/draft.md').write_text('Unreviewed conclusion.\n')
        with self.assertRaisesRegex(ValueError, 'checkpoint'):
            study.cycle(self.lab)

    def test_failed_worker_can_only_be_blocked_or_parked(self) -> None:
        with patch.dict(os.environ, FAULT_uai='partial'):
            self.integrate()
        with self.assertRaisesRegex(ValueError, 'failed worker'):
            team.grade(self.key, self.lab)
        self.record['arms']['uai']['grade'].update(verdict='blocked', evidence_level='none',
                                                   blocked_on='incomplete-stream', reopen='Recovered records')
        self.draft.write_text(json.dumps(self.record))
        team.grade(self.key, self.lab)
        self.assertEqual(json.loads(self.grade.read_bytes())['four']['arms']['uai']['grade']['verdict'], 'blocked')

    def test_publish_checked_tree_and_verify_before_stopping(self) -> None:
        committee, reviewed = self.stage_decision()
        tip = git(self.remote, 'rev-parse', 'main')
        with self.assertRaisesRegex(ValueError, 'review'):
            team.finish(self.key, '0' * 64, self.lab)
        with self.assertRaisesRegex(ValueError, 'review'):
            handoff.complete(lab=self.lab)
        self.assertEqual(tip, git(self.remote, 'rev-parse', 'main'))
        report = team.finish(self.key, reviewed, self.lab)
        self.assertIn('**Budget:** unlimited', self.plan.read_text())
        self.assertIn('trace-state', report)
        for paper in self.active:
            self.assertIn(f'{paper}: reject', report)
        self.assertEqual(len(committee.calls), 5)
        self.assertNotEqual(tip, git(self.remote, 'rev-parse', 'main'))
        self.assertEqual(git(self.root, 'rev-parse', 'HEAD'), git(self.remote, 'rev-parse', 'main'))
        self.assertEqual(git(self.root, 'status', '--porcelain', '-uno'), '')
        published = json.loads(git(self.remote, 'show', 'main:research/experiments/frozen-result.json'))
        self.assertEqual(published['four']['arms'], self.record['arms'])
        self.assertIn('icalp implication fails.', self.plan.read_text())
        self.assertFalse((self.studies / 'trace-state.md').exists())
        self.assertFalse((self.studies / 'trace-state-result.json').exists())
        self.store.rename(self.root.parent / 'offline')
        self.assertIn('TRIAGE', study.cycle(self.lab))
        self.assertIn('trace-state', team.verify(self.key, self.lab))
        self.trial.write_text(self.trial.read_text() + 'Revised after closeout.\n')
        with self.assertRaisesRegex(ValueError, 'changed team trial'):
            study.cycle(self.lab)

    def test_interrupted_rollover_closes_without_rerunning_any_agent(self) -> None:
        committee, reviewed = self.stage_decision()
        with patch.object(checkpoint, 'close', side_effect=ValueError('interrupted')):
            with self.assertRaisesRegex(ValueError, 'advanced'):
                team.finish(self.key, reviewed, self.lab)
        self.assertIn('RECOVER rollover', team.cycle(self.lab))
        checkpoint.close(self.key, lab=self.lab)
        self.assertIn('trace-state', team.verify(self.key, self.lab))
        self.assertEqual(len(committee.calls), 5)

    def test_ordinary_result_cannot_bypass_four_paper_registration(self) -> None:
        self.integrate()
        ordinary = dict(self.record['arms']['colt']['grade'], plan_sha256=self.key.split(':')[1],
                        stalled_turns={'colt': 0}, next_papers={'colt': 'What now?'})
        self.grade.write_text(json.dumps(ordinary))
        with self.assertRaisesRegex(ValueError, 'requires one matching team grade'):
            study.cycle(self.lab)


class PriorTeam(Lifecycle):
    marker = '<!-- research-team:v1 -->'
    namespace = 'team'

    def test_old_team_keeps_its_original_material_backlog_and_director(self) -> None:
        self.active.append('adaptive-sgd')
        self.select(self.active)
        committee, reviewed = self.stage_decision()
        self.assertNotIn('icml', team.read(self.grade)['team']['evidence'])
        self.assertIn('ICML (last-iterate-sgd)', dict(committee.calls)['director'])
        self.assertIn('venue-unassigned researcher', (self.store / 'adaptive-sgd/brief.txt').read_text())
        self.assertIn('ICML manuscript researcher', (self.store / 'last-iterate-sgd/brief.txt').read_text())
        team.finish(self.key, reviewed, self.lab)


class Team(Lifecycle):
    tracks = publication.TRACKS
    owner = publication.ICML_ID
    marker = '<!-- research-team:v1 -->'
    namespace = 'team'
    focus = 'rl'

    def choose(self, *projects: str) -> None:
        self.active = list(projects)
        self.select(self.active)

    def test_programme_prompts_respect_selection_and_read_only_review(self) -> None:
        self.programme()
        self.choose('colt', 'adaptive-sgd', 'last-iterate-sgd')
        parallel.run(self.lab)
        review = parallel.review(self.lab)
        self.assertIn('research/proofs/sgd-programme.md', review)
        self.assertIn('propose map updates', review)
        self.assertNotIn('update the map', review)
        self.assertIn('last-iterate-sgd is venue-free when selected', team.prompt(self.lab))

    def test_map_advance_before_registration_preserves_reservation(self) -> None:
        self.programme()
        self.choose('colt', 'adaptive-sgd', 'last-iterate-sgd')
        self.prepare()
        base = git(self.root, 'rev-parse', 'HEAD')
        ready = team.reservation(self.lab, self.key)
        register = checkpoint.register
        original = b''

        def advance(key: str, *, lab: Path) -> str:
            nonlocal original
            original = ready.read_bytes()
            (lab / 'proofs/sgd-programme.md').write_text('Concurrent update')
            git(self.root, 'commit', '-qm', 'Advance map', '--', 'research/proofs/sgd-programme.md')
            git(self.root, 'push', '-q', 'origin', 'main')
            return register(key, lab=lab)

        with patch.object(checkpoint, 'register', side_effect=advance), \
                patch.object(parallel, 'launch', side_effect=AssertionError('worker launched')) as start:
            for attempt in ('initial', 'retry'):
                with self.subTest(attempt=attempt):
                    with self.assertRaisesRegex(ValueError, 'registration parent|changed reservation'):
                        team.run(self.key, self.lab)
                    start.assert_not_called()
                    self.assertFalse(self.store.exists())
                    self.assertEqual(team.read(ready)['base'], base)
                    self.assertEqual(ready.read_bytes(), original)

    def test_map_change_in_registration_is_blocked_even_on_retry(self) -> None:
        self.programme()
        self.choose('colt', 'adaptive-sgd', 'last-iterate-sgd')
        self.prepare()
        ready = team.reservation(self.lab, self.key)

        def register(key: str, *, lab: Path) -> str:
            # The parent is correct, but the registration itself changed the map.
            (lab / 'proofs/sgd-programme.md').write_text('Unexpected update')
            return checkpoint.publish(self.root, 'Register with changed map', [
                'research/experiments/frozen.md', checkpoint.LEDGER, 'research/proofs/sgd-programme.md'])

        with patch.object(checkpoint, 'register', side_effect=register), \
                patch.object(parallel, 'dispatch') as dispatch_batch:
            for attempt in ('initial', 'retry'):
                with self.subTest(attempt=attempt):
                    with self.assertRaisesRegex(ValueError, 'changed SGD programme'):
                        team.run(self.key, self.lab)
                    dispatch_batch.assert_not_called()
                    self.assertEqual(team.read(ready)['base'], git(self.root, 'rev-parse', 'HEAD^'))

    def test_programme_receipt_replay_uses_registration_not_present_day_map(self) -> None:
        self.programme()
        self.choose('colt', 'adaptive-sgd', 'last-iterate-sgd')
        self.prepare()
        with patch.dict(os.environ, {'FAULT_last-iterate-sgd': 'skip-map'}):
            team.run(self.key, self.lab)
        self.assertEqual(team.read(self.store / 'last-iterate-sgd/receipt.json')['state'], 'failed')
        digest = team.review(self.key, self.lab)
        (self.lab / 'proofs/sgd-programme.md').write_text('Next knowledge')
        git(self.root, 'commit', '-qm', 'Reviewed knowledge', '--', 'research/proofs/sgd-programme.md')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.assertEqual(team.review(self.key, self.lab), digest)
        path = self.store / 'manifest.json'
        spec = team.read(path)
        del spec['sgd_programme']
        path.write_text(json.dumps(spec))
        with self.assertRaisesRegex(ValueError, 'SGD'):
            team.review(self.key, self.lab)

    def test_fresh_review_scope_is_the_registered_team_not_the_live_roster(self) -> None:
        self.choose('colt', 'rl')
        self.prepare()
        ticket = dict(kind='fresh', key=self.key, paper='rl', stalled_turns=3,
                      claim='Question?', assumptions='Fixed inputs', facts='None')
        self.assertNotIn('Check rl milestone.', dispatch.fresh_prompt(ticket, self.plan))
        with self.assertRaisesRegex(ValueError, 'out-of-scope'):
            dispatch.fresh_prompt(dict(ticket, paper='uai'), self.plan)

    def test_reject_rewriting_frozen_assignment_even_with_modified_briefs(self) -> None:
        self.choose('colt', 'rl')
        self.prepare()
        team.run(self.key, self.lab)
        manifest = self.store / 'manifest.json'
        spec = team.read(manifest)
        spec['reserved'] = ['rl']
        manifest.write_text(json.dumps(spec))
        for project in self.active:
            (self.store / project / 'brief.txt').write_text(parallel.brief(spec, project))
        with self.assertRaisesRegex(ValueError, 'frozen'):
            team.review(self.key, self.lab)

    def test_owner_is_bound_to_committed_roster_not_editable_manifest(self) -> None:
        self.choose('colt', 'last-iterate-sgd', 'adaptive-sgd')
        self.prepare()
        team.run(self.key, self.lab)
        manifest = self.store / 'manifest.json'
        spec = team.read(manifest)
        del spec['icml']
        manifest.write_text(json.dumps(spec))
        with self.assertRaisesRegex(ValueError, 'ICML'):
            team.review(self.key, self.lab)

    def test_ideation_only_defers_icml_without_requiring_a_direction(self) -> None:
        self.choose('colt', 'last-iterate-sgd')
        self.focus = 'last-iterate-sgd'
        self.integrate()
        team.grade(self.key, self.lab)
        self.assertIn('— deferred:', self.backlog.read_text())
        self.assertEqual(team.read(self.grade)['next_papers'], {'last-iterate-sgd': 'Preferred question?'})

    def test_missing_grade_does_not_discard_completed_workers(self) -> None:
        self.choose('colt', 'rl', 'other')
        self.integrate()
        del self.record['arms']['other']
        self.draft.write_text(json.dumps(self.record))
        with self.assertRaisesRegex(ValueError, 'reviewed grade'):
            team.grade(self.key, self.lab)
        self.assertFalse(self.grade.exists())
        self.assertEqual(team.review(self.key, self.lab), self.record['reviewed'])

    def test_reject_config_change_during_integration_before_any_planning(self) -> None:
        self.choose('colt', 'rl')
        self.integrate()
        self.configure(['colt'])
        git(self.root, 'commit', '-qm', 'Unexpected roster change', '--', 'research/team.json')
        git(self.root, 'push', '-q', 'origin', 'main')
        with self.assertRaisesRegex(ValueError, 'roster'):
            team.grade(self.key, self.lab)
        self.assertFalse(self.grade.exists())

    def test_venue_free_frozen_primary_runs_alone(self) -> None:
        self.choose('rl')
        self.plan.write_text(self.plan.read_text().replace('**Papers:** colt', '**Papers:** rl'))
        git(self.root, 'commit', '-qam', 'Freeze exploratory decision')
        git(self.root, 'push', '-q', 'origin', 'main')
        self.key = 'frozen:' + sha(self.plan.read_bytes())
        self.store = team.folder(self.lab, self.key)
        self.assertIn('team-run', team.cycle(self.lab))
        _, reviewed = self.stage_decision()
        self.assertIn('rl: reject', team.finish(self.key, reviewed, self.lab))

    def test_one_worker_without_icml(self) -> None:
        self.choose('colt')
        self.focus = 'colt'
        self.integrate()
        team.grade(self.key, self.lab)
        self.assertEqual(list(team.read(self.grade)['team']['arms']), ['colt'])

    def test_seven_independent_workers_one_verified_closeout_and_replay(self) -> None:
        self.choose(*self.tracks, 'rl', 'memory', 'last-iterate-sgd')
        committee, reviewed = self.stage_decision()
        self.assertEqual(team.read(self.grade)['team']['evidence']['icml'], 'adaptive-sgd')
        self.assertIn('ICML (adaptive-sgd)', dict(committee.calls)['director'])
        self.assertIn('ICML manuscript researcher', (self.store / 'adaptive-sgd/brief.txt').read_text())
        self.assertIn('venue-unassigned researcher', (self.store / 'last-iterate-sgd/brief.txt').read_text())
        report = team.finish(self.key, reviewed, self.lab)
        self.assertEqual(len(committee.calls), 5)
        for role, prompt in committee.calls:
            if role != 'director':
                self.assertIn('Check rl milestone.', prompt)
                self.assertNotIn('Check memory milestone.', prompt)
        for p in self.active:
            self.assertIn(f'{p}: reject', report)
        self.assertIn('**Papers:** rl', self.plan.read_text())
        self.assertIn('rl implication fails.', self.plan.read_text())
        self.assertEqual(set(team.read(self.grade)['team']['arms']), set(self.active))
        self.store.rename(self.root.parent / 'offline')
        self.select(['rl', 'new-project'])
        self.assertEqual(handoff.check(self.lab), 'trace-state')
        self.assertEqual(team.verify(self.key, self.lab), report)

    def test_registration_cannot_omit_frozen_or_configured_id(self) -> None:
        self.choose('colt', 'rl')
        self.active.remove('rl')
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'project'):
            team.run(self.key, self.lab)
        self.assertFalse(self.store.exists())
        self.assertFalse(team.reservation(self.lab, self.key).exists())

    def test_duplicate_questions_and_conflicting_protocols_rejected(self) -> None:
        self.choose('colt', 'rl')
        self.prepare()
        for before, after in [('Test rl?', 'TEST COLT?'), ('## Arm: rl', '## Arm: colt'),
                              (self.marker, self.marker + '\n<!-- four-paper:v1 -->'),
                              (self.marker, '<!-- research-team:v2 -->')]:
            with self.subTest(after=after), self.assertRaises(ValueError):
                team.registration(self.registration.replace(before, after).encode(), self.key)

    def test_missing_dossier_does_not_reserve(self) -> None:
        self.choose('colt', 'rl')
        self.prepare()
        self.assertIn('team-run', team.cycle(self.lab))
        (self.lab / 'unassigned/rl.md').unlink()
        with self.assertRaisesRegex(ValueError, 'material'):
            team.run(self.key, self.lab)
        self.assertFalse(team.reservation(self.lab, self.key).exists())
        self.assertFalse(self.store.exists())

    def test_no_frozen_lane_no_dispatch(self) -> None:
        self.choose('rl')
        with self.assertRaisesRegex(ValueError, 'frozen'):
            team.cycle(self.lab)

    def test_team_over_seven_cannot_be_rerun_or_partially_reviewed(self) -> None:
        self.choose('colt', *(f'new-{n}' for n in range(9)))
        self.prepare()
        team.run(self.key, self.lab)
        receipts = team.evidence(self.key, self.lab)['receipts']
        self.assertEqual(set(receipts), set(self.active))
        self.assertEqual({row['state'] for row in receipts.values()}, {'candidate'})
        with self.assertRaisesRegex(ValueError, 'registered|reserved'):
            team.run(self.key, self.lab)
        path = self.store / 'manifest.json'
        record = team.read(path)
        record['inputs']['extra'] = 'unregistered'
        path.write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError, 'roster'):
            team.review(self.key, self.lab)
