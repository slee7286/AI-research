"""The execution roster is independent of submission and advisory policy."""

import json
import tempfile
import unittest
from pathlib import Path

from research.tools import publication, roster, team


class Roster(unittest.TestCase):
    def test_any_nonempty_selection_of_known_projects(self) -> None:
        projects = {f'idea-{i}': 'Public research topic.' for i in range(18)}
        for count in (1, 2, 7, 18):
            active = list(reversed(projects))[:count]
            raw = json.dumps(dict(active=active, projects=projects)).encode()
            self.assertEqual(list(roster.selected(raw)), active)
        for bad in ([], ['missing'], ['idea-1', 'idea-1'], ['../a'], [True], 'idea-2'):
            with self.subTest(active=bad), self.assertRaises(ValueError):
                roster.selected(json.dumps(dict(active=bad, projects=projects)).encode())
        for name in ('../bad', 'bad/name', 'Upper', 'a.b', 'a' * 65):
            with self.assertRaises(ValueError):
                roster.selected(json.dumps(dict(active=[name], projects={name: 'Topic'})).encode())
        with self.assertRaises(ValueError):
            roster.selected(b'{"active":["a"],"projects":{"a":"one","a":"two"}}')

    def test_sgd_projects_keep_distinct_roles_and_normal_cadence(self) -> None:
        from research.tools import next_search, study

        lab = Path(__file__).resolve().parents[1] / 'research'
        self.assertEqual(publication.ICML_ID, 'adaptive-sgd')
        self.assertNotIn('last-iterate-sgd', publication.TRACKS)
        config = json.loads((lab / roster.CONFIG).read_bytes())
        config['active'] = ['adaptive-sgd', 'last-iterate-sgd']
        with tempfile.TemporaryDirectory() as folder:
            selected = Path(folder)
            (selected / roster.CONFIG).write_text(json.dumps(config))
            display = team.describe(selected)
        self.assertIn('adaptive-sgd: ICML | paper/adaptive-sgd |', display)
        self.assertIn('last-iterate-sgd: unassigned | unassigned/last-iterate-sgd.md |', display)
        for prompt in (study.PORTFOLIO, next_search.TEAM_PROMPT, team.prompt(lab)):
            self.assertIn('adaptive-sgd', prompt)
            self.assertNotIn('When last-iterate-sgd', prompt)
        self.assertIn('last-iterate-sgd', team.prompt(lab))
        self.assertNotIn('AS13', team.prompt(lab))
        for prompt in (study.PORTFOLIO, team.prompt(lab)):
            self.assertIn('research/proofs/sgd-programme.md', prompt)
            self.assertIn('complementary', prompt)
            self.assertIn('L0–L8', prompt)
            self.assertIn('eight', prompt)
        self.assertIn('## SGD programme', (lab / 'README.md').read_text().splitlines())
        self.assertIn('## SGD roadmap', (lab / 'README.md').read_text().splitlines())
        self.assertTrue((lab / 'proofs/sgd-programme.md').is_file())

    def test_default_open_projects_have_dossiers_not_venues(self) -> None:
        lab = Path(__file__).resolve().parents[1] / 'research'
        active = roster.load(lab)
        self.assertTrue(active)
        display = team.describe(lab)
        self.assertIn(f'{len(active)} independent researchers', display)
        for project in active:
            self.assertIn(project + ':', display)
            path = lab / roster.material(project)
            if project in publication.TRACKS:
                self.assertTrue(path.is_dir())
            else:
                self.assertTrue(path.is_file())
                self.assertEqual(path.parent.name, 'unassigned')
