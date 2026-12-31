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


def owner(record: dict[str, object]) -> str:
    """Only pre-transfer configurations, manifests and evidence omit the assignment."""
    if 'icml' not in record:
        return publication.PREVIOUS_ICML_ID
    need(record['icml'] == publication.ICML_ID, 'unexpected ICML assignment')
    return publication.ICML_ID


def configuration(raw: bytes) -> tuple[str, dict[str, str]]:
    config = fields(decode_object(raw), {'active', 'projects'}, 'team')
    need(config.keys() <= {'active', 'projects', 'icml'}, 'unexpected team fields')
    projects = topics(config['projects'])
    active = ids(config['active'])
    need(set(active) <= projects.keys(), 'unknown active project')
    return owner(config), {name: projects[name] for name in active}


def selected(raw: bytes) -> dict[str, str]:
    return configuration(raw)[1]


def configured(lab: Path) -> tuple[str, dict[str, str]]:
    return configuration(local(lab / CONFIG).read_bytes())


def load(lab: Path) -> dict[str, str]:
    return configured(lab)[1]


def material(project: str, icml: str = publication.ICML_ID) -> str:
    """Relative to research/. A venue-free dossier is not a manuscript slot."""
    need(re.fullmatch(SLUG, project), 'invalid project ID')
    return f'paper/{project}' if project in publication.tracks(icml) else f'unassigned/{project}.md'


# Never infer the wire format from today's roster or the number of workers.
MARKER = '<!-- research-team:v1 -->'
INTENSIVE = '<!-- research-team:v2 -->'
LEGACY_MARKER = '<!-- four-paper:v1 -->'


def protocol(raw: bytes) -> str | None:
    markers = [line for line in raw.decode().splitlines()
               if line.strip().startswith(('<!-- research-team:', '<!-- four-paper:'))]
    if not markers:
        return None
    need(markers in ([MARKER], [INTENSIVE], [LEGACY_MARKER]), 'invalid or duplicate team marker')
    return 'four' if markers == [LEGACY_MARKER] else 'team'


def mode(result: dict[str, object]) -> str | None:
    need(not ('four' in result and 'team' in result), 'conflicting team records')
    return 'team' if 'team' in result else 'four' if 'four' in result else None
