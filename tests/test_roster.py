"""The execution roster is independent of submission and advisory policy."""

import json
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
