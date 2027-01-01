"""Shared science, not shared execution. Pin the input contract at source revision."""

from pathlib import Path

from . import publication, roster
from .common import need
from .gitops import git
from .models import Record

DIRECTIONS = (publication.ICML_ID, publication.PREVIOUS_ICML_ID)
MAP = 'research/proofs/sgd-programme.md'
MATERIAL = tuple('research/' + roster.material(project, owner)
                 for project in DIRECTIONS for owner in DIRECTIONS)
REQUIRED = (MAP, *(p if p.endswith('.md') else p + '/README.md' for p in MATERIAL))

INTEGRATION = (
    f'For adaptive-sgd and last-iterate-sgd read {MAP} before planning. '
    'One SGD programme, L0–L8: honor frozen decisions first; secure the baseline, then prioritize '
    'the L1 matched separation and protect ICML. Choose complementary tests at the first productive '
    'unresolved level or justify independent work. Keep verification and grades separate. Check '
    'transfers both ways against original proofs, credit once and reassess dependents. At each SGD '
    'closeout update the roadmap before grading and report all eight items in research/agent-lab.md.'
)
WORKER = f"""Before freezing your plan use read_file on {MAP} as well as your OWN required material.
Adaptive and last-iterate SGD are one programme. In the plan identify relevant result IDs or why
none apply. Use prior committed proofs, trials, both paper/ trees and both unassigned/ dossiers in
this snapshot only. Check assumptions, quantifiers, oracle access, indexing and dependencies;
preserve maturity, credit and negatives. Keep your own assignment and independent check, not the
other arm's test. Flag transfers, corrections and affected IDs in Handoff. No unpublished search terms."""


def binding(root: Path, spec: Record) -> str | None:
    """Old revisions predate both the map and this module; never infer from live files."""
    if roster.owner(spec) != publication.ICML_ID or not set(DIRECTIONS).intersection(spec['assignments']):
        return None
    entries = git(root, 'ls-tree', '-z', spec['revision'], '--', 'research/tools/sgd.py', *REQUIRED)
    present = set()
    blobs = {}
    for row in filter(None, entries.split('\0')):
        metadata, _, name = row.partition('\t')
        present.add(name)
        if metadata.startswith('100644 blob '):
            blobs[name] = metadata.split()[-1]
    if MAP not in present and 'research/tools/sgd.py' not in present:
        return None
    need(all(p in blobs for p in REQUIRED), 'missing regular committed SGD programme inputs')
    return blobs[MAP]


def check_binding(manifest: Record, expected: str | None) -> None:
    need(manifest.get('sgd_programme') == expected and
         ('sgd_programme' in manifest) == (expected is not None), 'changed SGD programme')


def shared(spec: Record, paper: str) -> bool:
    return 'sgd_programme' in spec and paper in DIRECTIONS
