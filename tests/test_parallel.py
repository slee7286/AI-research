"""Team workbench. All studies, remotes and workers here are disposable."""

import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from research.tools import parallel, publication, resources
from research.tools.common import sha

from tests.test_checkpoint import git, repository


# A real process barrier: serial execution cannot pass this fixture.
WORKER = r'''#!/usr/bin/env python3
import json, os, subprocess, sys, time
from pathlib import Path
cwd = Path.cwd()
paper = cwd.parent.name
args = sys.argv[1:]
assert args[args.index('--reasoning')+1] == 'xhigh'
assert args[args.index('--max-turns')+1] == '0'
assert args[args.index('-m')+1] == 'gpt-6.3-astra'
assert '--oneshot' in args and '--yolo' not in args
brief = sys.stdin.read()
assert paper in brief and 'Check ' + paper + ' milestone.' in brief
draft = Path(f'research/paper/{paper}/draft.md')
programme = Path('research/proofs/sgd-programme.md')
if programme.exists():
    assert paper in ('adaptive-sgd', 'last-iterate-sgd') and str(programme) in brief
    if paper == 'last-iterate-sgd': draft = Path(f'research/unassigned/{paper}.md')
elif draft.exists():
    assert [p.name for p in Path('research/paper').iterdir()] == [paper]
    assert not Path('research/unassigned').exists()
else:
    draft = Path(f'research/unassigned/{paper}.md')
    assert list(Path('research/unassigned').iterdir()) == [draft]
    assert not Path('research/paper').exists()
assert not Path('private').exists() and not Path('research/untracked.md').exists()
assert not subprocess.check_output(['git', 'remote'])
assert Path('data/literature/index.sqlite3').read_bytes() == b'local cache'
barrier = Path(os.environ['BARRIER'])
(barrier / paper).touch(exist_ok=False)
until = time.monotonic() + 4
while len(list(barrier.iterdir())) != int(os.environ['LANES']):
    assert time.monotonic() < until
    time.sleep(.01)
def emit(**kw): print(json.dumps(kw), flush=True)
fault = os.environ.get('FAULT_' + paper, '')
if fault == 'hang': time.sleep(10)
if fault == 'slow':
    # A slow first lane must not hide completed work from parallel-status.
    while not (cwd.parent.parent / 'uai/receipt.json').exists():
        assert time.monotonic() < until
        time.sleep(.01)
emit(type='system', subtype='init', model='other' if fault == 'fallback' else 'gpt-6.3-astra')
if fault == 'partial': sys.exit(0)
def tool(name, data, output):
    emit(type='tool_use', name=name, input=data, tool_call_id=name)
    raw = json.dumps(output)
    emit(type='tool_result', name=name, output=raw if len(raw) <= 5000 else raw[:5000] + '...',
         is_error=False, tool_call_id=name)
def write(name, body):
    path = Path('out') / name
    path.write_text(body)
    if fault == 'unverified' and name == 'report.md': return
    tool('write_file', dict(path=str(path), content=body), dict(verified=True, resolved_path=str(path.resolve())))
if paper in ('adaptive-sgd', 'last-iterate-sgd') and programme.exists() and fault != 'skip-map':
    data = dict(error='read failed') if fault == 'bad-map' else dict(content=programme.read_text())
    tool('read_file', dict(path=str(programme)), data)
if fault == 'peer':
    other = 'adaptive-sgd' if paper == 'last-iterate-sgd' else 'last-iterate-sgd'
    draft = Path(f'research/paper/{other}/draft.md')
if fault != 'no-read':
    data = dict(error='failed' * 1000) if fault == 'read-error' else dict(content=draft.read_text())
    tool('read_file', dict(path=str(draft)), data)
if Path('research/experiments/frozen.md').exists() and fault != 'no-registration':
    for source in ('research/next.md', 'research/experiments/frozen.md'):
        tool('read_file', dict(path=source), dict(content=Path(source).read_text()))
if fault == 'early': tool('web_search', dict(query='unplanned'), {})
write('plan.md', 'Check the fixture against its baseline and falsifier.\n')
if fault == 'outside': tool('read_file', dict(path='../brief.txt'), dict(content='outside'))
if fault == 'rewrite': Path('out/plan.md').write_text('New plan')
if fault == 'edit': Path('research/README.md').write_text('Altered')
sections = ['Claim', 'Evidence', 'Independent check', 'Limitations', 'Manuscript', 'Handoff']
if fault == 'no-check': sections.remove('Independent check')
write('report.md', f'# {paper}\n' + ''.join(f'## {s}\nFixture for {s}.\n' for s in sections))
if fault == 'swap': Path('out/report.md').write_text(Path('out/report.md').read_text() + 'Changed.')
emit(type='result', exit_code=0, session_id='session-'+('colt' if fault == 'shared' else paper),
     text=' ' if fault == 'blank' else 'Ready', replay_gap=fault == 'gap', tokens=dict(input=90, output=30))
'''


class PaperLab(unittest.TestCase):
    tracks = publication.TRACKS

    def setUp(self) -> None:
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(tmp).resolve() / 'work'
        self.lab = self.root / 'research'
        self.studies = self.lab / 'experiments'
        (self.studies / 'archive').mkdir(parents=True)
        (self.studies / 'archive/README.md').write_text('# History\n')
        (self.studies / 'README.md').write_text('Prior negatives.\n')
        self.plan = self.lab / 'next.md'
        self.plan.write_text('<!-- study: frozen -->\n**Papers:** colt\n'
                             f'**Budget:** {resources.OPEN_BUDGET}\n\nReserved comparison.\n')
        self.key = 'frozen:' + sha(self.plan.read_bytes())
        overview = []
        for paper in self.tracks:
            overview.append(f'|[{paper}](#{paper})|active|written|Check {paper} milestone.|')
            folder = self.lab / 'paper' / paper
            folder.mkdir(parents=True)
            (folder / 'draft.md').write_text(f'Text of {paper}.\n')
        (self.lab / 'README.md').write_text('\n'.join(overview) + '\n')
        self.configure(list(self.tracks))
        self.remote = repository(self, self.root)
        self.tip = git(self.root, 'rev-parse', 'HEAD')
        self.store = self.root / 'build/parallel' / self.key.split(':')[1]
        self.bin = self.root.parent / 'bin'
        self.bin.mkdir()
        self.barrier = self.root.parent / 'barrier'
        self.barrier.mkdir()
        self.enterContext(patch.dict(os.environ, PATH=f"{self.bin}:{os.environ['PATH']}", BARRIER=str(self.barrier),
                                          LANES=str(len(self.tracks))))
        self.cli = self.bin / 'hermes'
        self.cli.write_text(WORKER)
        self.cli.chmod(0o700)
        local = self.root / 'data/literature'
        local.mkdir(parents=True)
        (local / 'index.sqlite3').write_bytes(b'local cache')


    def configure(self, active: list[str]) -> None:
        topics = {p: f'Check {p} milestone.' for p in active}
        config: dict[str, object] = dict(active=active, projects=topics)
        if self.tracks == publication.TRACKS:
            config['icml'] = publication.ICML_ID
        (self.lab / 'team.json').write_text(json.dumps(config))
        for name in set(active).difference(self.tracks):
            draft = self.lab / f'unassigned/{name}.md'
            draft.parent.mkdir(exist_ok=True)
            draft.write_text(f'Agenda for {name}.')

    def select(self, active: list[str]) -> None:
        self.configure(active)
        self.enterContext(patch.dict(os.environ, LANES=str(len(active))))
        git(self.root, 'add', 'research')
        git(self.root, 'commit', '-qm', 'Select research projects')
        git(self.root, 'push', '-q', 'origin', 'main')

    def programme(self) -> None:
        archive = 'research/paper/last-iterate-sgd'
        shutil.copytree(Path(__file__).resolve().parents[1] / archive, self.root / archive, symlinks=True)
        for name in ('proofs/sgd-programme.md', 'paper/adaptive-sgd/README.md',
                     'unassigned/adaptive-sgd.md', 'proofs/shared-proof.md'):
            path = self.lab / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('Committed ' + name)


class Parallel(PaperLab):
    def test_legacy_sgd_inputs_include_only_their_own_current_and_historical_material(self) -> None:
        current = 'adaptive-sgd'
        former = 'last-iterate-sgd'
        (self.lab / 'unassigned').mkdir(exist_ok=True)
        historical = self.lab / 'paper' / former
        historical.mkdir()
        (historical / 'draft.md').write_text('Previous manuscript.')
        (self.lab / f'unassigned/{current}.md').write_text('Completed allocation.')
        self.select(['colt', current, former])
        spec = parallel.preview(self.lab)
        for project, other, required in ((current, former, 'paper/adaptive-sgd/'),
                                         (former, current, 'unassigned/last-iterate-sgd.md')):
            lane = self.store / project
            parallel.prepare(self.root, lane, project, spec)
            inputs = lane / 'work/research'
            self.assertTrue((inputs / f'paper/{project}/draft.md').is_file())
            self.assertTrue((inputs / f'unassigned/{project}.md').is_file())
            self.assertFalse((inputs / 'paper' / other).exists())
            self.assertFalse((inputs / f'unassigned/{other}.md').exists())
            self.assertIn(required, (lane / 'brief.txt').read_text())

    def test_sgd_snapshot_uses_revision_not_index_or_live_work(self) -> None:
        self.programme()
        self.select(['colt', 'adaptive-sgd', 'last-iterate-sgd'])
        spec = parallel.preview(self.lab)
        (self.lab / 'paper/adaptive-sgd/README.md').write_text('Not yet reviewed')
        git(self.root, 'add', 'research')
        (self.lab / 'paper/last-iterate-sgd/private.md').write_text('Private')
        for name in ('adaptive-sgd', 'last-iterate-sgd'):
            lane = self.store / name
            parallel.prepare(self.root, lane, name, spec)
            inputs = lane / 'work/research'
            for path in ('proofs/sgd-programme.md', 'proofs/shared-proof.md', 'paper/adaptive-sgd/README.md',
                         'unassigned/adaptive-sgd.md'):
                self.assertEqual((inputs / path).read_text(), 'Committed ' + path)
            archive = 'paper/last-iterate-sgd/README.md'
            self.assertEqual((inputs / archive).read_bytes(), (self.lab / archive).read_bytes())
            self.assertTrue((inputs / 'unassigned/last-iterate-sgd.md').is_file())
            self.assertFalse((inputs / 'paper/last-iterate-sgd/private.md').exists())
            self.assertFalse((inputs / 'paper/colt').exists())
            (inputs / 'proofs/shared-proof.md').write_text('Local edit')
            self.assertIn('research/proofs/sgd-programme.md', (lane / 'brief.txt').read_text())
        self.assertEqual((self.lab / 'proofs/shared-proof.md').read_text(), 'Committed proofs/shared-proof.md')

    def test_missing_sgd_peer_blocks_before_launch_even_if_inactive(self) -> None:
        self.programme()
        self.select(['colt', 'adaptive-sgd'])
        with self.assertRaisesRegex(ValueError, 'SGD'):
            parallel.preview(self.lab)

    def test_sgd_map_must_be_read_before_freeze_without_replacing_own_material(self) -> None:
        self.programme()
        self.select(['colt', 'adaptive-sgd', 'last-iterate-sgd'])
        with patch.dict(os.environ, {'FAULT_adaptive-sgd': 'bad-map', 'FAULT_last-iterate-sgd': 'peer'}):
            parallel.run(self.lab)
        self.assertEqual(parallel.status(self.lab), {'colt': 'candidate', 'adaptive-sgd': 'failed',
                                                    'last-iterate-sgd': 'failed'})
        for name, message in [('adaptive-sgd', 'programme'), ('last-iterate-sgd', 'manuscript')]:
            self.assertIn(message, json.loads((self.store / name / 'receipt.json').read_bytes())['error'])

    def test_legacy_sgd_brief_bytes(self) -> None:
        paper = 'adaptive-sgd'
        old = dict(key='old:1', revision='pinned', icml=paper, assignments={paper: 'Original'},
                   calendar='fixed', minutes=None, registration='proof', reserved=[paper])
        self.assertEqual(sha(parallel.brief(old, paper).encode()),
                         '92b83f6e88cacf8098a992490ac2f449abf64814638fa0404ecbc9a56def104a')

    def test_former_icml_folder_cannot_be_used_as_an_active_manuscript(self) -> None:
        from research.tools import portfolio

        former = self.lab / 'paper/last-iterate-sgd'
        former.mkdir()
        (former / 'new.md').write_text('Unregistered manuscript.')
        with self.assertRaisesRegex(ValueError, 'changed historical manuscript'):
            portfolio.check_manuscripts(self.lab, root=self.root)

    def test_legacy_candidate_rejects_spurious_programme_marker(self) -> None:
        parallel.run(self.lab)
        path = self.store / 'manifest.json'
        manifest = json.loads(path.read_bytes())
        self.assertNotIn('sgd_programme', manifest)
        path.write_text(json.dumps(dict(manifest, sgd_programme=None)))
        with self.assertRaisesRegex(ValueError, 'SGD'):
            parallel.review(self.lab)

    def test_custom_team_overlaps_and_keeps_inputs_separate(self) -> None:
        active = ['colt', 'new-idea', 'more']
        self.select(active)
        self.assertEqual(list(parallel.preview(self.lab)['assignments']), active)
        parallel.run(self.lab)
        self.assertEqual(parallel.status(self.lab), dict.fromkeys(active, 'candidate'))
        self.assertIn('new-idea/work/out/report.md', parallel.review(self.lab))
        self.configure(['colt'])
        self.assertEqual(set(parallel.status(self.lab)), set(active))
        with self.assertRaises(ValueError):
            parallel.review(self.lab)

    def test_preview_is_local_read_only_and_distinguishes_the_frozen_study(self) -> None:
        spec = parallel.preview(self.lab)
        self.assertEqual(spec['key'], self.key)
        self.assertEqual(spec['revision'], self.tip)
        self.assertEqual(set(spec['assignments']), set(publication.TRACKS))
        self.assertEqual(spec['reserved'], ['colt'])
        for paper, task in spec['assignments'].items():
            self.assertIn(f'Check {paper} milestone.', task)
        self.assertFalse((self.root / 'build').exists())
        self.assertEqual(git(self.root, 'status', '--porcelain', '-uno'), '')

    def test_overlapping_sessions_one_read_only_checkout(self) -> None:
        (self.root / 'private').mkdir()
        (self.lab / 'untracked.md').write_text('unrelated')
        first = next(iter(publication.TRACKS))
        self.assertNotEqual(first, 'uai')
        with patch.dict(os.environ, {'FAULT_' + first: 'slow'}):
            parallel.run(self.lab)
        states = parallel.status(self.lab)
        self.assertEqual(set(states), set(publication.TRACKS))
        for paper, state in states.items():
            self.assertEqual(state, 'candidate')
            receipt = json.loads((self.store / paper / 'receipt.json').read_bytes())
            self.assertEqual(receipt['session'], 'session-' + paper)
            self.assertEqual(receipt['usage']['input'], 90)
        self.assertEqual(git(self.root, 'rev-parse', 'HEAD'), self.tip)
        self.assertEqual(git(self.remote, 'rev-parse', 'main'), self.tip)
        self.assertEqual(git(self.root, 'status', '--porcelain', '-uno'), '')
        self.assertFalse((self.studies / 'frozen.md').exists())

    def test_rejects_incomplete_stream_fallback_or_missing_check_without_reroll(self) -> None:
        with patch.dict(os.environ, FAULT_colt='partial', FAULT_uai='fallback', FAULT_icalp='no-check'):
            parallel.run(self.lab)
        self.assertEqual(parallel.status(self.lab), {
            'adaptive-sgd': 'candidate', 'colt': 'failed', 'uai': 'failed', 'icalp': 'failed'})
        with self.assertRaisesRegex(ValueError, 'reserved'):
            parallel.run(self.lab)
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            parallel.review(self.lab)
        (self.store / 'colt/events.jsonl').unlink()
        self.assertEqual(parallel.status(self.lab)['colt'], 'changed')

    def test_rejects_missing_context_premature_measurement_and_mutation(self) -> None:
        with patch.dict(os.environ, {'FAULT_adaptive-sgd': 'no-read', 'FAULT_colt': 'early',
                                     'FAULT_icalp': 'rewrite', 'FAULT_uai': 'edit'}):
            parallel.run(self.lab)
        self.assertEqual(set(parallel.status(self.lab).values()), {'failed'})

    def test_rejects_out_of_bounds_incomplete_or_unverified_final_work(self) -> None:
        with patch.dict(os.environ, {'FAULT_adaptive-sgd': 'outside', 'FAULT_colt': 'blank',
                                     'FAULT_icalp': 'unverified', 'FAULT_uai': 'swap'}):
            parallel.run(self.lab)
        self.assertEqual(set(parallel.status(self.lab).values()), {'failed'})

    def test_review_requires_distinct_sessions(self) -> None:
        with patch.dict(os.environ, FAULT_uai='shared'):
            parallel.run(self.lab)
        with self.assertRaisesRegex(ValueError, 'separate Hermes sessions'):
            parallel.review(self.lab)

    def test_hermes_clipped_read_preview_is_not_a_missing_or_failed_read(self) -> None:
        (self.lab / 'paper/colt/draft.md').write_text('long line\n' * 800)
        git(self.root, 'commit', '-qam', 'Long manuscript')
        git(self.root, 'push', '-q', 'origin', 'main')
        with patch.dict(os.environ, FAULT_icalp='read-error', FAULT_uai='gap'):
            parallel.run(self.lab)
        self.assertEqual(parallel.status(self.lab), {
            'adaptive-sgd': 'candidate', 'colt': 'candidate', 'icalp': 'failed', 'uai': 'failed'})

    def test_review_checks_evidence_and_rejects_changed_report(self) -> None:
        parallel.run(self.lab)
        message = parallel.review(self.lab)
        for paper in publication.TRACKS:
            self.assertIn(f'{paper}/work/out/report.md', message)
        (self.store / 'colt/work/out/report.md').write_text('new finding')
        self.assertEqual(parallel.status(self.lab)['colt'], 'changed')
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            parallel.review(self.lab)

    def test_review_rejects_raw_event_changes_even_if_summary_is_identical(self) -> None:
        parallel.run(self.lab)
        lane = self.store / 'uai'
        events = lane / 'events.jsonl'
        row = json.loads((lane / 'receipt.json').read_bytes())
        self.assertEqual(row['events_sha256'], sha(events.read_bytes()))
        events.write_bytes(events.read_bytes().replace(b'\n', b'\r\n'))
        with self.assertRaisesRegex(ValueError, 'changed'):
            parallel.review(self.lab)
        self.assertEqual(parallel.status(self.lab)['uai'], 'changed')

    def test_registered_work_blocks_launch(self) -> None:
        (self.studies / 'frozen.md').write_text('Original key: ' + self.key)
        with self.assertRaisesRegex(ValueError, 'RESUME'):
            parallel.run(self.lab)
        self.assertFalse(self.store.exists())

    def test_pending_publication_and_dirty_inputs_block_before_dispatch(self) -> None:
        pending = self.root / '.git/research-push.pending'
        pending.write_text(self.tip)
        with self.assertRaisesRegex(ValueError, 'RECOVER'):
            parallel.run(self.lab)
        pending.unlink()
        (self.lab / 'paper/colt/draft.md').write_text('not reviewed')
        with self.assertRaisesRegex(ValueError, 'dirty research'):
            parallel.run(self.lab)
        git(self.root, 'add', '--', 'research/paper/colt/draft.md')
        with self.assertRaisesRegex(ValueError, 'dirty research'):
            parallel.run(self.lab)
        self.assertFalse(self.store.exists())

    def test_timeout_receipt_hashes_events_only_after_reaping_client(self) -> None:
        lane = self.store / 'colt'
        lane.mkdir(parents=True)
        events = lane / 'events.jsonl'
        events.touch()
        job = Mock()

        def wait(timeout: float | None = None) -> int:
            if timeout is not None:
                raise subprocess.TimeoutExpired('fixture', timeout)
            job.kill.assert_called_once()
            events.write_bytes(b'last partial output\xff')
            return -9

        job.wait.side_effect = wait
        parallel.finish_lane(lane, job, dict(key=self.key), "unreachable", 0)
        row = json.loads((lane / 'receipt.json').read_bytes())
        self.assertEqual(row['state'], 'timeout')
        self.assertEqual(events.read_bytes(), b'last partial output\xff')
        self.assertEqual(row['events_sha256'], sha(events.read_bytes()))

    def test_timeout_preserves_other_reports(self) -> None:
        with (patch.dict(os.environ, {'FAULT_adaptive-sgd': 'hang'}),
              patch.object(parallel, 'worker_deadline', side_effect=lambda _: time.monotonic() + 1)):
            parallel.run(self.lab)
        states = parallel.status(self.lab)
        self.assertEqual(states.pop('adaptive-sgd'), 'timeout')
        self.assertEqual(set(states.values()), {'candidate'})
        (self.store / 'adaptive-sgd/events.jsonl').write_bytes(b'late output')
        self.assertEqual(parallel.status(self.lab)['adaptive-sgd'], 'changed')
