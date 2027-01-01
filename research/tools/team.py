"""One Hermes integrator, a registered research team, one verified publication."""

from __future__ import annotations

import argparse
import fcntl
import os
import re
import shutil
import subprocess
from pathlib import Path

from . import checkpoint, handoff, intensity, next_search, parallel, planning, publication, resources, roster, sgd, study
from .common import need, sha
from .evidence import (
    folder as folder,
    reservation as reservation,
    trial_path as trial_path,
    registration as registration,
    read as read,
    evidence as evidence,
    check_trial as check_trial,
    MARKER as MARKER,
    BOUNDARY as BOUNDARY,
)
from .metrics import Metric, measured
from .models import DESIGN as DESIGN, Record
from .validation import compose as compose


def describe(lab: Path) -> str:
    """Inspect configured work, never authorization or a replacement for intake."""
    owner, projects = roster.configured(lab)
    tracks = publication.tracks(owner)
    rows = [f'Configured: {len(projects)} independent researchers (not a launch).']
    for project, topic in projects.items():
        venue = tracks[project][0] if project in tracks else 'unassigned'
        rows.append(f'{project}: {venue} | {roster.material(project, owner)} | {topic}')
    if set(sgd.DIRECTIONS).intersection(projects):
        rows.append(sgd.INTEGRATION)
    return '\n'.join(rows)


def prompt(lab: Path) -> str:
    return f'''Run one autonomous team research cycle in {lab.parent}. Start with make cycle
and make team-cycle. Follow research/agent-lab.md, research/team.md, research/planning.md
and research/literature.md. You are the independent integrator. Recover unfinished work
first using its original key and roster, then stop. Otherwise preserve the frozen design,
read research/team.json and the project agendas. For fresh cycles use make team-roster:
{publication.ICML_ID} owns ICML and {publication.PREVIOUS_ICML_ID} is venue-free when selected.
When active, each gets one independent decision per cycle, not a numbered allocation.
{sgd.INTEGRATION}
Keep distinct claim records with shared provenance. No retrospective changes. Choose the highest-value eligible question
per remaining active project. Preregister the exact team and launch one simultaneous,
independent Hermes researcher per project with make team-run using the literal intake KEY.
Use make team-review and independently reconstruct each result. Prioritize correctness,
originality and substantive progress. Use local PMLR and papersearch per policy, verify
primary sources and retain negative findings. Respect budgets, disclosure and scientific stops.
Update manuscripts or venue-free dossiers, proofs, claims, attribution and backlog as warranted.
Use make team-preview and make team-grade. Grade each decision separately. Preserve validated
work; never relaunch. Stop a route at 3 stagnant turns, require council redirection at planning,
park by 6. Run AI_RESEARCH_PLANNER_JOBS=4 make plan and independently review the advisers
and Director. Checkpoint, commit, push and verify via make team-finish and make team-verify.
Report each verdict, scientific progress, impact, limits and proposed direction, and verified
GitHub commit. Leave all successors unstarted. Never nest make team-auto. Complete the cycle
autonomously; do not stop at worker reports or ask me to relay prompts.'''


def cycle(lab: Path) -> str:
    action = study.cycle(lab)
    if not action.startswith('TRIAGE:'):
        return action + '\nRecovery only. Do not start another round.'
    spec = parallel.preview(lab)
    need(not parallel.folder(lab, spec['key']).exists(), 'local candidate round exists; reconcile before measuring')
    return (action + '\nTEAM: follow research/team.md instead of the single-arm registration. '
            + f"Freeze {len(spec['assignments'])} arms: {', '.join(spec['assignments'])}. "
            + 'Keep next.md binding for ' + ', '.join(spec['reserved']) + '.\n'
            f"After disclosure review: make team-run KEY={spec['key']}")


def local_sources(root: Path, paper: str, mode: str) -> str:
    """Only explicitly staged, flat per-paper source folders go to the workers."""
    directory = handoff.local(root / 'data' / mode / paper)
    if directory.exists():
        files = list(directory.iterdir())
        need(all(handoff.local(p).is_file() and p.suffix == '.pdf' for p in files),
             f'{paper}: stage only approved PDF files')
        need(sum(p.stat().st_size for p in files) <= 100_000_000, f'{paper}: source limit 100 MB')
    return parallel.fingerprint(directory)


def run(key: str, lab: Path) -> None:
    preflight = study.preflight(key, lab=lab)
    root = lab.parent
    trial = trial_path(lab, key)
    path = str(trial.relative_to(root))
    batch = folder(lab, key)
    ready = reservation(lab, key)
    tracked = checkpoint.git(root, 'ls-files', '--', path)
    need(not batch.exists() and (not tracked or ready.exists()),
         'registered or reserved already; inspect receipts, never rerun')
    need(study.cycle(lab).startswith('RESUME:'), 'prepare the keyed trial first; recover pending work')
    need(not parallel.folder(lab, key).exists(), 'candidate round already reserved')
    raw = trial.read_bytes()
    arms = registration(raw, key)
    mode = roster.protocol(raw)
    assert mode is not None  # Verified by registration.
    other = root / 'build' / ('team' if mode == 'four' else 'four') / key.split(':')[1]
    need(not any(handoff.local(p).exists() for p in (other, other.with_suffix('.ready.json'))),
         'conflicting team reservation; reconcile before dispatch')
    spec = parallel.specification(lab, key, arms, legacy=mode == 'four')
    minutes = resources.minutes((lab / 'next.md').read_text(), key, raw)
    spec.update(registration=sha(raw), minutes=minutes, preflight=preflight)
    spec['sources'] = {paper: local_sources(root, paper, mode) for paper in arms}
    if intensity.registered(raw, arms):
        intensity.check_policy(spec)
        spec['support'] = intensity.layout()
        spec['sources'].update(dict.fromkeys(spec['support'], sha(planning.canonical({}))))
    need(shutil.which('hermes'), 'Hermes CLI not installed')
    need(not checkpoint.git(root, 'diff', '--cached', '--name-only', '--', 'research'), 'staged research inputs')
    dirty = checkpoint.git(root, 'diff', '--name-only', '--', 'research').splitlines()
    need(set(dirty) <= {checkpoint.LEDGER}, 'checkpoint other tracked changes before registration')
    checkpoint.require_public_origin(checkpoint.git(root, 'remote', 'get-url', 'origin'))
    # A rejected registration push must not lose the original dispatch right.
    # Only the originating checkout can consume it, once, before the first launch.
    intent = dict(key=key, registration=spec['registration'], sources=spec['sources'],
                  base=checkpoint.git(root, 'rev-parse', spec['revision'] + '^') if tracked else spec['revision'])
    if tracked or ready.exists():
        need(read(ready) == intent, 'changed reservation; reconcile first')
    else:
        ready.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        planning.write_once(ready, intent)
    if not tracked:
        spec['revision'] = checkpoint.register(key, lab=lab)
    need(checkpoint.git(root, 'show', '-s', '--format=%P', spec['revision']) == intent['base'],
         'registration parent differs from reserved base; reconcile first')
    if tracked:
        # A retry rebuilt the specification at registration, not at the reserved base.
        sgd.check_binding(spec, sgd.binding(root, dict(spec, revision=intent['base'])))
    sgd.check_binding(spec, sgd.binding(root, spec))
    parallel.dispatch(lab, spec, batch, ready=ready)


def review(key: str, lab: Path) -> str:
    need(study.cycle(lab).startswith('RESUME:'), 'recover first')
    study.active(key, lab=lab)
    return sha(planning.canonical(evidence(key, lab)))


def grade(key: str, lab: Path, *, preview: bool = False) -> str | None:
    """Convert the integrator's independently reviewed decisions into one write-once grade."""
    digest = review(key, lab)
    batch = folder(lab, key)
    draft = read(batch / 'grade.json')
    need(draft['reviewed'] == digest, 'review the exact evidence first')
    source = evidence(key, lab)
    record: Record = dict(evidence=source, integrated=checkpoint.git(lab.parent, 'rev-parse', 'HEAD'),
                  trial_sha256=sha(trial_path(lab, key).read_bytes()),
                  arms=draft['arms'], focus=draft['focus'])
    before = (lab / 'next.md').read_bytes()
    result = compose(before, record)
    owner = roster.owner(source)
    if owner in record['arms']:
        icml = record['arms'][owner].get('next')
        question = handoff.backlog_question((lab / handoff.BACKLOG).read_text())
        need(question == (icml['question'] if icml else 'hold'), 'align the ICML backlog with its next proposal')
    root = lab.parent
    with checkpoint.locked(root) as pending:
        need(not pending.exists() and checkpoint.remote_tip(root) == checkpoint.git(root, 'rev-parse', 'HEAD'),
             'recover publication first')
        dirty = checkpoint.git(root, 'diff', 'HEAD', '--name-only', '--', 'research').splitlines()
        need(set(dirty) <= {'research/' + handoff.BACKLOG}, 'checkpoint reviewed evidence before grading')
        changes = checkpoint.git(root, 'diff', '--name-only', source['revision'], 'HEAD').splitlines()
        need({checkpoint.LEDGER, 'research/README.md', str(trial_path(lab, key).relative_to(root))} <= set(changes),
             'checkpoint the trial, ledger and portfolio')
        for paper, arm in record['arms'].items():
            material = 'research/' + roster.material(paper, owner)
            if not any(path == material or path.startswith(material + '/') for path in changes):
                need(arm.get('no_change') and handoff.text(arm['no_change']), f'{paper}: explain no manuscript or dossier edit')
        raw = planning.canonical(result) + b'\n'
        _, _, context, _, _ = handoff.review_grade(lab, before, raw, handoff.closeout_state(lab), submitted=result)
        if preview:
            return context
        planning.write_once(lab / 'experiments' / (handoff.study(before) + '-result.json'), result)
    return None


def verify(key: str, lab: Path) -> str:
    summary = study.verify(key, lab=lab)
    name = key.split(':')[0]
    root = lab.parent
    studies = lab / 'experiments'
    archive = studies / 'archive' / name
    result, decision = handoff.read_archive(archive)
    need(roster.mode(result), 'not a team closeout')
    successor = decision['proposal']['study']
    need(not any(handoff.local(p).exists() for p in (studies / f'{successor}.md',
             studies / f'{successor}-result.json', archive.parent / successor, lab / '.handoff-pending.json')),
         'successor already started or handoff pending')
    index = archive.parent / 'README.md'
    need(index.read_bytes().endswith(handoff.entry(name, result, decision).encode()), 'archive index mismatch')
    need(sha((lab / handoff.BACKLOG).read_bytes()) == decision['backlog_sha256'], 'backlog changed')
    subprocess.run(['make', '--no-print-directory', 'check'], cwd=root, check=True)
    with checkpoint.locked(root) as pending:
        checkpoint.require_public_origin(checkpoint.git(root, 'remote', 'get-url', 'origin'))
        need(not pending.exists() and checkpoint.remote_tip(root) == checkpoint.git(root, 'rev-parse', 'HEAD'),
             'publication not verified on origin/main')
        for file in (lab / 'next.md', lab / handoff.BACKLOG, lab / 'README.md', studies / 'README.md',
                     trial_path(lab, key), studies / f'{name}-result.json', index, archive / 'next.md',
                     archive / 'decision.json'):
            need(checkpoint.head_matches(root, str(file.relative_to(root)), file.read_bytes()), 'unpublished changes')
        need(not checkpoint.git(root, 'diff', 'HEAD', '--name-only', '--', 'research'), 'dirty research tree')
    label = 'Four decisions' if 'four' in result else 'Team decisions'
    return summary + f' {label} verified on origin/main. No successor started.'


def finish(key: str, reviewed: str, lab: Path) -> str:
    before = handoff.local(lab / 'next.md').read_bytes()
    name = handoff.study(before)
    need(key == f'{name}:{sha(before)}', 'not the frozen plan')
    need(roster.mode(read(lab / 'experiments' / f'{name}-result.json')), 'not a team grade')
    handoff.complete(lab=lab, reviewed=reviewed)
    return verify(key, lab)


def launch_integrator(lab: Path, instructions: str) -> None:
    subprocess.run(['hermes', 'chat', '--oneshot', '--provider', 'openai-codex', '-m',
                    next_search.MODEL, '--reasoning', 'xhigh', '--max-turns', '0',
                    '--query-file', '-'], cwd=lab.parent, input=instructions, text=True, check=True)


@measured(Metric.COMMAND)
def auto(lab: Path) -> str:
    """Shell entry. A successful client exit is not proof of published work."""
    root = lab.parent
    directory = os.open(root, os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        action = cycle(lab)
        need(not action.startswith('BOOTSTRAP'), 'publish the baseline first')
        tip = checkpoint.git(root, 'rev-parse', 'HEAD')
        before = handoff.local(lab / 'next.md').read_bytes()
        key = f'{handoff.study(before)}:{sha(before)}'
        if action.startswith('RECOVER rollover'):
            key = action.split('checkpoint close ', 1)[1].partition('.')[0]
        retry = action.startswith('RECOVER push')
        fresh = action.startswith('TRIAGE:')
        if fresh:
            need(not checkpoint.git(root, 'diff', 'HEAD', '--name-only', '--', 'research'),
                 'reconcile research edits before launching')
        launch_integrator(lab, prompt(lab) + '\nIntake (stop if changed):\n' + action)
        if not retry:
            trial = trial_path(lab, key)
            if fresh or (trial.exists() and roster.protocol(trial.read_bytes())):
                return verify(key, lab)
            summary = study.verify(key, lab=lab)
            tip = checkpoint.git(root, 'rev-parse', 'HEAD')
        else:
            summary = 'Recovered the pending push only. Stop.'
        with checkpoint.locked(root) as pending:
            checkpoint.require_public_origin(checkpoint.git(root, 'remote', 'get-url', 'origin'))
            need(not pending.exists() and checkpoint.remote_tip(root) == tip == checkpoint.git(root, 'rev-parse', 'HEAD'),
                 'recovery not verified on origin/main')
        return summary
    finally:
        os.close(directory)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    actions = {'roster': describe, 'prompt': prompt, 'cycle': cycle, 'auto': auto}
    parser.add_argument('action', choices=(*actions, 'run', 'review', 'preview', 'grade', 'finish', 'verify'))
    parser.add_argument('--legacy', action='store_true', help='recovery of existing four-paper registrations')
    args = parser.parse_args()
    action = args.action
    lab = handoff.LAB
    try:
        if args.legacy and action in ('auto', 'prompt'):
            raise ValueError('use make team-prompt after reviewing research/team.json; never expand a legacy request')
        if action in actions:
            print(actions[action](lab))
            return
        key = os.environ.get('KEY', '')
        need(re.fullmatch(rf'{handoff.SLUG}:[0-9a-f]{{64}}', key), 'supply KEY from make cycle')
        if action == 'run':
            if args.legacy:
                need(roster.protocol(trial_path(lab, key).read_bytes()) == 'four', 'legacy registration required')
            run(key, lab)
        if action in ('run', 'review'):
            digest = review(key, lab)
            batch = folder(lab, key)
            print('Review plans, reports and receipts under', batch)
            manifest = read(batch / 'manifest.json')
            if 'sgd_programme' in manifest:
                print(sgd.INTEGRATION)
            for paper in manifest['inputs']:
                print(paper + ':', read(batch / paper / 'receipt.json')['state'])
            print('After independent reconstruction use this reviewed digest in grade.json:', digest)
        elif action == 'preview':
            print(grade(key, lab, preview=True))
        elif action == 'grade':
            grade(key, lab)
            print('Team grades recorded. Run AI_RESEARCH_PLANNER_JOBS=4 make plan, review, then make team-cycle.')
        elif action == 'finish':
            print(finish(key, os.environ.get('REVIEWED', ''), lab))
        else:
            print(verify(key, lab))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.exit(1, f'Team cycle blocked: {exc}\n')


if __name__ == '__main__':
    main()
