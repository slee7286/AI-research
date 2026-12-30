import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research.tools import literature


# Synthetic PMLR-format fixture, not a paper or citation.
VOLUME = '''@Proceedings{COLT2026,
  volume = 336
}
@InProceedings{pmlr-v336-test26a,
  title = {A {Nested} Title},
  author = {Example, A.},
  year = {2026},
  volume = {336},
  url = {https://proceedings.mlr.press/v336/test26a.html},
  abstract = {An example of uniform
    stability with $x^{2}$ in an abstract.}
}
'''.encode()


class Literature(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_one_download_offline_search_and_rebuild(self) -> None:
        with patch.object(literature, 'download', return_value=VOLUME) as fetch:
            for _ in range(2):
                literature.build(self.root, [336])
                rows = literature.search(self.root, '"uniform stability"', 5)
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]['title'], 'A {Nested} Title')
                self.assertTrue(rows[0]['url'].endswith('/test26a.html'))
                self.assertFalse(literature.search(self.root, 'unrelated', 5))
            fetch.assert_called_once_with(336)

    def test_bad_refresh_preserves_previous_index_and_cache(self) -> None:
        with patch.object(literature, 'download', return_value=VOLUME):
            literature.build(self.root, [336])
        for bad in (b'<html>challenge</html>', VOLUME[:-3], VOLUME + VOLUME,
                    VOLUME.replace(b'v336/test', b'v337/test')):
            with patch.object(literature, 'download', return_value=bad), self.assertRaises(ValueError):
                literature.build(self.root, [336], refresh=True)
            self.assertEqual(len(literature.search(self.root, 'stability', 5)), 1)
        with patch.object(literature, 'download', side_effect=AssertionError):
            literature.build(self.root, [336])

    def test_missing_index_does_not_silently_query_network(self) -> None:
        with self.assertRaises(FileNotFoundError):
            literature.search(self.root, 'bound', 3)
