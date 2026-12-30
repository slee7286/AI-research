"""Resolve the registration's resource policy without rewriting sealed plans."""

import re

from .common import need, sha

OPEN_BUDGET = 'unlimited while making verifiable progress. Local CPU only; no paid compute.'
AMENDMENT = (
    'Resource amendment: Owner-approved before launch. Unlimited while making verifiable progress. '
    'Supersedes only elapsed-time, stage-time, turn, token and scratch quotas in the frozen proposal '
    'and all four arms below. Preserve the order, questions, controls, search restrictions, scientific '
    'stops, deadlines and grading. Local CPU only. At three stagnant turns stop the route for a '
    'council redirect; declare deadlock by six.'
)
# Only this unlaunched draft was approved. Bind both the frozen key and every
# original byte, including each arm's controls, pass/fail and stop conditions.
APPROVED_DRAFTS = {
    'square-confidence-transfer-audit:c48372a12357d0cfbec4075c532914538b7d2f456f5a8f7f84019a36caed12d5':
        '0584ba935d93712b2b9dc80f1a31a8e0136e1bba38f1ee5796aeb1dfc384830f',
}


def minutes(plan: str, key: str, registration: bytes, *, review: bool = False) -> int | None:
    rows = [line for line in plan.splitlines() if line.startswith('**Budget:**')]
    # The old launcher used 30 minutes when no Budget row was supplied.
    # Only replay that default for an authenticated, unamended registration.
    if review and not rows and key not in APPROVED_DRAFTS and b'Resource amendment:' not in registration:
        need(not re.search(r'(?im)^\s*(?:\*+budget\b|budget\s*:)', plan), 'malformed resource budget')
        return 30
    need(len(rows) == 1, 'expected one explicit resource budget')
    if key in APPROVED_DRAFTS:
        marker = b'<!-- four-paper:v1 -->\n\n'
        amended = marker + (AMENDMENT + '\n\n').encode()
        need(registration.count(amended) == 1 and
             sha(registration.replace(amended, marker)) == APPROVED_DRAFTS[key],
             'missing resource amendment or changed approved draft')
        return None
    need(b'Resource amendment:' not in registration, 'unapproved resource amendment')
    if rows[0] == '**Budget:** ' + OPEN_BUDGET:
        return None
    match = re.match(r'\*\*Budget:\*\* (\d+) min\b', rows[0])
    if not match or not 1 <= int(match[1]) <= 30:
        raise ValueError('unsupported resource budget')
    return int(match[1])
