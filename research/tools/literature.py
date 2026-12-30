"""Small, local PMLR discovery index. Only `build` can make network requests."""

from __future__ import annotations

import argparse
import re
import sqlite3
import urllib.request
from collections.abc import Iterable, Iterator
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from .common import ROOT, need, sha
from .metrics import Metric, measured

Paper = tuple[int, str, str, str, str, str]
STORE = ROOT / 'data/literature'
VOLUMES = {237: 'ALT 2024', 247: 'COLT 2024', 272: 'ALT 2025', 291: 'COLT 2025',
           313: 'ALT 2026', 336: 'COLT 2026', 306: 'ICML 2026'}


def source(volume: int) -> str:
    return f'https://proceedings.mlr.press/v{volume}/assets/bib/bibliography.bib'


def download(volume: int) -> bytes:
    limit = 32 * 1024 * 1024
    with urllib.request.urlopen(source(volume), timeout=40) as response:
        raw: bytes = response.read(limit + 1)
        need(len(raw) <= limit, 'unexpected bibliography size')
        if response.getheader('Content-Length'):
            need(len(raw) == int(response.getheader('Content-Length')), 'short download')
        return raw


def records(volume: int, raw: bytes) -> Iterator[Paper]:
    """Read PMLR's generated format only, preserving nested TeX and multiline fields."""
    parts = re.split(r'(?im)^@InProceedings\{', raw.decode('utf-8'))
    need(len(parts) > 1 and parts[0].lstrip().startswith('@Proceedings{'),
         f'not a PMLR bibliography: v{volume}')
    seen = set()
    for entry in parts[1:]:
        key, _, body = entry.strip().partition(',')
        need(key not in seen and re.fullmatch(rf'pmlr-v{volume}-[\w-]+', key),
             f'bad or duplicate key in v{volume}')
        seen.add(key)
        need(body.endswith('\n}'), f'incomplete entry: {key}')
        fields = dict(re.findall(r'(?ms)^[ \t]+(\w+)[ \t]*=[ \t]*\{(.*?)\},?[ \t]*(?=\n[ \t]+\w+[ \t]*=|\n\}$)', body))
        need(all(fields.get(k) for k in ('title', 'author', 'url', 'year', 'volume')),
             f'incomplete fields: {key}')
        need(fields['volume'] == str(volume) and fields['year'] == VOLUMES[volume][-4:],
             f'wrong proceedings: {key}')
        need(fields['url'] == f"https://proceedings.mlr.press/v{volume}/{key.split('-', 2)[2]}.html",
             f'wrong URL: {key}')
        yield (volume, key, fields['url'], fields['title'], fields['author'], fields.get('abstract', ''))


@measured(Metric.INDEX)
def build(root: Path = STORE, volumes: Iterable[int] = VOLUMES,
          refresh: bool = False) -> list[tuple[int, int, int]]:
    root.mkdir(exist_ok=True, parents=True)
    with closing(sqlite3.connect(root / 'index.sqlite3')) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS sources (volume INTEGER PRIMARY KEY, url, fetched, digest, bib BLOB)')
        db.execute('CREATE VIRTUAL TABLE IF NOT EXISTS papers USING fts5(volume UNINDEXED, citation UNINDEXED, url UNINDEXED, title, author, abstract)')
        for volume in volumes:
            cached = db.execute('SELECT bib, digest FROM sources WHERE volume=?', (volume,)).fetchone()
            if cached and not refresh:
                need(sha(cached[0]) == cached[1], f'cache damage: v{volume}')
                continue
            raw = download(volume)
            rows = list(records(volume, raw))
            previous = db.execute('SELECT count(*) FROM papers WHERE volume=?', (volume,)).fetchone()[0]
            need(len(rows) >= previous, f'volume v{volume} shrank; review source before replacing')
            db.execute('DELETE FROM papers WHERE volume=?', (volume,))
            db.executemany('INSERT INTO papers VALUES (?,?,?,?,?,?)', rows)
            db.execute('INSERT OR REPLACE INTO sources VALUES (?,?,?,?,?)',
                       (volume, source(volume), datetime.now(UTC).isoformat(), sha(raw), raw))
        return db.execute('SELECT volume, count(*), sum(abstract != \'\') FROM papers GROUP BY volume').fetchall()


@measured(Metric.QUERY)
def search(root: Path, query: str, limit: int) -> list[sqlite3.Row]:
    path = root / 'index.sqlite3'
    if not path.is_file():
        raise FileNotFoundError('run python3 -m research.tools.literature build first')
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as db:
        db.row_factory = sqlite3.Row
        return db.execute('''SELECT volume, citation, title, author, url, abstract FROM papers
                             WHERE papers MATCH ? ORDER BY bm25(papers,0,0,0,5,1,1), citation LIMIT ?''',
                          (query, limit)).fetchall()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('build').add_argument('--refresh', action='store_true')
    find = commands.add_parser('search')
    find.add_argument('query', help='FTS5 expression; use double quotes for a phrase')
    find.add_argument('--limit', type=int, default=5)
    find.add_argument('--abstract', action='store_true')
    args = parser.parse_args()
    try:
        if args.action == 'build':
            for volume, count, abstracts in build(refresh=args.refresh):
                print(f'{VOLUMES[volume]}: {count} entries, {abstracts} abstracts')
        else:
            need(1 <= args.limit <= 100, 'limit must be between 1 and 100')
            rows = search(STORE, args.query, args.limit)
            for row in rows:
                print(VOLUMES[row['volume']], row['title'], row['url'], sep=' | ')
                if args.abstract:
                    print(row['author'], row['abstract'] or 'No abstract in proceedings.', sep='\n')
            if not rows:
                print('No local matches; check live literature before inferring a gap.')
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'Literature: {exc}\n')
