"""Public execution roster, independent of conference slots and committee roles."""

import re
from pathlib import Path

from . import publication
from .common import local, need
from .models import SLUG, decode_object, fields, text

CONFIG = 'team.json'


def ids(names: object) -> list[str]:
    if not isinstance(names, list) or not names:
        raise ValueError('select a nonempty list of project IDs')
    need(all(isinstance(p, str) and re.fullmatch(SLUG, p) for p in names), 'invalid project ID')
    need(len(set(names)) == len(names), 'duplicate project ID')
    return names


def topics(value: object) -> dict[str, str]:
    if not isinstance(value, dict):
        raise ValueError('expected a map of public project briefs')
    return {name: text(value[name]) for name in ids(list(value))}


def selected(raw: bytes) -> dict[str, str]:
    config = fields(decode_object(raw), {'active', 'projects'}, 'team', exact=True)
    projects = topics(config['projects'])
    active = ids(config['active'])
    need(set(active) <= projects.keys(), 'unknown active project')
    return {name: projects[name] for name in active}


def load(lab: Path) -> dict[str, str]:
    return selected(local(lab / CONFIG).read_bytes())


def material(project: str) -> str:
    """Relative to research/. A venue-free dossier is not a manuscript slot."""
    need(re.fullmatch(SLUG, project), 'invalid project ID')
    return f'paper/{project}' if project in publication.TRACKS else f'unassigned/{project}.md'


# Never infer the wire format from today's roster or the number of workers.
MARKER = '<!-- research-team:v1 -->'
LEGACY_MARKER = '<!-- four-paper:v1 -->'


def protocol(raw: bytes) -> str | None:
    markers = [line for line in raw.decode().splitlines()
               if line.strip().startswith(('<!-- research-team:', '<!-- four-paper:'))]
    if not markers:
        return None
    need(markers in ([MARKER], [LEGACY_MARKER]), 'invalid or duplicate team marker')
    return 'team' if markers == [MARKER] else 'four'


def mode(result: dict[str, object]) -> str | None:
    need(not ('four' in result and 'team' in result), 'conflicting team records')
    return 'team' if 'team' in result else 'four' if 'four' in result else None
