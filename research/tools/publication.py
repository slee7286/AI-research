"""Publication reminders and ML-specific evidence requirements."""

from datetime import datetime, timedelta, timezone

from .common import need

AOE = timezone(timedelta(hours=-12))
THEORY = ('proof', 'counterexample')


def stage(now=None):
    today = (now or datetime.now(AOE)).astimezone(AOE).date().isoformat()
    if today <= '2027-01-14':
        return 'ABSTRACT: ICML 2027 complete abstract and authors Jan 14 23:59 AoE. Check profiles and reviewer eligibility now.'
    if today <= '2027-01-22':
        return 'PAPER: require human confirmation of a timely abstract or retarget. Paper and supplement Jan 22 23:59 AoE.'
    return 'RETARGET: ICML 2027 closed. Check the next official call before setting milestones.'


def audit(grade):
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
