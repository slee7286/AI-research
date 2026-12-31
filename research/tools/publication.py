"""Publication reminders and ML-specific evidence requirements."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

from .common import need
from .models import Record

AOE = timezone(timedelta(hours=-12))
THEORY = ('proof', 'counterexample')
ICML_ID = 'adaptive-sgd'
PREVIOUS_ICML_ID = 'last-iterate-sgd'
ICML_ABSTRACT = '2027-01-14'
# Stable manuscript IDs, not study slugs. See research/publication.md for the calls.
TRACKS = {
    ICML_ID: ('ICML', '2027-01-22'),
    'colt': ('COLT', '2027-01-29'),
    'icalp': ('ICALP Track A', '2027-02-10'),
    'uai': ('UAI', '2027-02-26'),
}
# Prior registrations retain their IDs, including when both SGD projects ran.
LEGACY_TRACKS = {PREVIOUS_ICML_ID if name == ICML_ID else name: slot for name, slot in TRACKS.items()}


def tracks(owner: str) -> dict[str, tuple[str, str]]:
    need(owner in (ICML_ID, PREVIOUS_ICML_ID), 'unknown ICML assignment')
    return TRACKS if owner == ICML_ID else LEGACY_TRACKS


CONFERENCE_GOAL = (
    'Across cycles, produce exactly four distinct submission-ready manuscripts, one per track. Paper deadlines (AoE): '
    + '; '.join(f'{venue} ({paper}) {due}' for paper, (venue, due) in TRACKS.items())
    + f'. ICML abstract and authors: {ICML_ABSTRACT} AoE. '
)
# Ordinary studies and teams have different scopes.
GOAL = CONFERENCE_GOAL + 'Extra topics must support one of these papers; never start a fifth.'
TEAM_GOAL = (CONFERENCE_GOAL + 'Independent research projects are venue-free. '
             'Keep them separate; never infer a submission or deadline from a team assignment.')


def stage(now: datetime | None = None) -> str:
    today = (now or datetime.now(AOE)).astimezone(AOE).date().isoformat()
    reminders, closed = [], []
    if today <= ICML_ABSTRACT:
        reminders.append(f'ABSTRACT: ICML title, abstract and authors {ICML_ABSTRACT} 23:59 AoE. '
                         'Verify profile activation and completeness.')
    for paper, (venue, due) in TRACKS.items():
        if today > due:
            closed.append(venue)
            continue
        note = f'PAPER: {venue} {due} AoE.'
        if paper == ICML_ID and today > ICML_ABSTRACT:
            note += ' Verify a timely abstract receipt; otherwise flag the missed gate.'
        if paper == 'uai' and today <= '2027-01-25':
            note += ' OpenReview account suggested by Jan 25.'
        reminders.append(note)
    if closed:
        reminders.append('CLOSED: ' + ', '.join(closed) + ' paper deadlines passed. Check receipts, not assumptions.')
    if TRACKS[ICML_ID][1] < today <= '2027-01-28':
        reminders.append('If submitted, human to verify ICML fee or waiver by Jan 28 AoE.')
    return '\n'.join(reminders)


def audit(grade: Record) -> None:
    if 'maturity' in grade:
        from .formal import maturity

        maturity(grade)
    fields = ['verdict', 'evidence_level', 'evidence', 'limitation', 'reversal',
              'ai_use', 'paper_delta', 'cost']
    if grade.get('evidence_level') == 'measured':
        fields += ['control', 'effect', 'uncertainty', 'split', 'independent_check']
    if grade.get('evidence_level') in THEORY:
        fields += ['statement', 'assumptions', 'prior_result', 'argument', 'independent_check']
    for field in fields:
        value = grade.get(field)
        need(isinstance(value, str) and value.strip(), f'missing publication field: {field}')


if __name__ == '__main__':
    print(stage())
