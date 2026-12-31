"""Paper identity, stagnation, reopening and reviewed backlog transitions."""

import re
from pathlib import Path

from . import publication, roster
from .common import ROOT, local, need, sha
from .gitops import git
from .models import Portfolio, Record, SLUG, study, text

BACKLOG = "icml-backlog.md"


def paper_ids(plan: bytes, *, fixed: bool = False, known: set[str] | None = None) -> list[str]:
    rows = re.findall(r"^\*\*Papers:\*\* (.+)$", plan.decode(), re.MULTILINE)
    if not rows:
        # The existing ICML plan predates labels. Never rewrite its frozen bytes.
        if fixed and known is not None:
            need(publication.PREVIOUS_ICML_ID in known, 'missing frozen ICML project')
        return [publication.PREVIOUS_ICML_ID] if fixed else []
    ids: list[str] = rows[0].strip().split(", ")
    need(len(rows) == 1 and all(re.fullmatch(SLUG, p) for p in ids)
         and len(ids) == len(set(ids)), "invalid frozen paper IDs")
    if fixed:
        need(set(ids) <= (set(publication.TRACKS) if known is None else known), "unknown paper track in frozen plan")
    return ids


def active_papers(lab: Path, plan: bytes, *, root: Path = ROOT) -> list[str]:
    # A checkout without a roster predates the configurable team.
    owner, projects = (roster.configured(lab) if local(lab / roster.CONFIG).exists()
                       else (publication.PREVIOUS_ICML_ID, {}))
    known = set(publication.tracks(owner)) | set(projects)
    if not paper_ids(plan):
        known.add(publication.PREVIOUS_ICML_ID)
    return paper_ids(plan, fixed=lab == root / "research", known=known)


def check_manuscripts(lab: Path, *, root: Path = ROOT) -> None:
    if lab != root / "research":
        return
    config = local(lab / roster.CONFIG)
    owner = roster.configured(lab)[0] if config.exists() else publication.PREVIOUS_ICML_ID
    folder = local(lab / "paper")
    if folder.exists():
        for path in folder.iterdir():
            if path.name == "README.md" and local(path).is_file():
                continue
            if owner == publication.ICML_ID and path.name == publication.PREVIOUS_ICML_ID:
                # Historical citations point here. Permit only the frozen flat archive,
                # not a fifth manuscript or an alternative destination for new grades.
                need(local(path).is_dir(), "expected historical manuscript directory")
                files = sorted(path.iterdir())
                need(all(local(p).is_file() for p in files), "unexpected historical manuscript entry")
                digest = sha(b''.join(p.name.encode() + b'\0' + sha(p.read_bytes()).encode() for p in files))
                need(digest == '8da030af5d6b880ce382fa61760715fb446d19f100c7589bc8e19630f3059514',
                     "changed historical manuscript; use the unassigned dossier")
                continue
            need(path.name in publication.tracks(owner) and local(path).is_dir(),
                 "put manuscript material under a conference track; use unassigned/ for exploratory projects")


def icml_for(result: Record, before: bytes) -> str:
    if mode := roster.mode(result):
        return roster.owner(result[mode]['evidence'])
    # The only historical unlabelled study predates the team and the transfer.
    return publication.ICML_ID if paper_ids(before) else publication.PREVIOUS_ICML_ID


def validate_portfolio(result: Record, before: bytes, *, required: bool = False, archived: bool = False) -> None:
    owner = icml_for(result, before)
    if archived and not roster.mode(result) and any(
            isinstance(result.get(field), dict) and publication.PREVIOUS_ICML_ID in result[field]
            for field in ('stalled_turns', 'next_papers', 'deadlocks', 'reopened')):
        owner = publication.PREVIOUS_ICML_ID
    known = set(publication.tracks(owner))
    if roster.mode(result) == 'team':
        known = set(roster.topics(result['team']['evidence']['projects']))
    frozen = paper_ids(before, fixed=required, known=known)
    if roster.mode(result):
        frozen = list(known)
    fields = ("stalled_turns", "next_papers", "deadlocks", "reopened")
    if not required and not frozen and not any(k in result for k in fields):
        return
    for field in fields:
        entries = result.get(field, {})
        need(isinstance(entries, dict), f"expected a paper map: {field}")
        if required:
            need(entries.keys() <= known, f"unknown paper track in {field}")
        for paper, value in entries.items():
            need(re.fullmatch(SLUG, text(paper)), "invalid paper ID")
            if field == "stalled_turns":
                need(type(value) is int and value >= 0, "expected a nonnegative stalled turn count")
            else:
                need(len(text(value).encode()) <= 320, f"shorten {field} entry to 320 bytes")
    transition = Portfolio(stalled_turns=result.get("stalled_turns", {}),
                           next_papers=result.get("next_papers", {}), deadlocks=result.get("deadlocks", {}),
                           reopened=result.get("reopened", {}))
    turns = transition["stalled_turns"]
    focus = transition["next_papers"]
    stopped = transition["deadlocks"]
    need(turns and focus, "record stalled_turns and select next_papers")
    need(not frozen or set(turns) == set(frozen), "report every frozen paper and no others")
    need(stopped.keys() <= turns.keys(), "deadlock outside this study")
    need(all(n < 6 or p in stopped for p, n in turns.items()), "declare deadlock at 6 stagnant turns")
    need(not stopped.keys() & focus.keys(), "switch away from the deadlocked paper")


def check_reopening(parked: set[str], result: Record) -> None:
    returning = parked.intersection(result.get("next_papers", {}))
    need(returning == set(result.get("reopened", {})), "record new evidence for each returning deadlock")


def update_turns(turns: dict[str, int], result: Record) -> None:
    turns.update(result.get("stalled_turns", {}))
    for paper in result.get("reopened", {}):
        turns.pop(paper, None)  # New evidence breaks the stagnant streak.


def backlog_question(notes: str) -> str:
    ids = re.findall(r"^## D(\d+) .+$", notes, re.M)
    need(sorted(ids) == list("123456789"), "keep all nine ICML backlog directions exactly once")
    rows = re.findall(r"^Next ICML: (.*)$", notes, re.M)
    need(len(rows) == 1 and (rows[0] == "hold" or re.fullmatch(r"D[1-9]: .+\?", rows[0])),
         "expected one Next ICML: Dn: question? or hold")
    need(len(text(rows[0]).encode()) <= 320, "shorten Next ICML to 320 UTF-8 bytes")
    return text(rows[0])


def cycle_log(notes: str) -> list[str]:
    sections = notes.split("\n## Cycle log\n")
    need(len(sections) == 2, "expected one ICML cycle log")
    return [line for line in sections[1].splitlines() if line.strip()]


def review_backlog(notes: str, before: bytes, result: Record, *,
                   production: bool = False, root: Path = ROOT) -> None:
    name = study(before)
    question = backlog_question(notes)
    log = cycle_log(notes)
    prefix = f"- [{name}](experiments/{name}.md) — "
    rows = [line for line in log if line.startswith(prefix)]
    tag = "deferred"
    owner = icml_for(result, before)
    if owner in result.get("stalled_turns", {}):
        header = before.decode().partition("## One bounded goal")[0]
        frozen = re.search(rf"^- {owner}: (D[1-9]): ", header, re.M)
        tag = frozen[1] if frozen else r"D[1-9]"  # Pre-backlog plans have no direction.
    need(len(rows) == 1 and re.fullmatch(tag + r": \S.*", rows[0][len(prefix):]),
         f"update the ICML cycle log once for {name} ({tag}) before grading")
    if production:
        path = f"research/{BACKLOG}"
        if git(root, "ls-tree", "--name-only", "HEAD", "--", path):
            prior = cycle_log(git(root, "show", f"HEAD:{path}") + "\n")
        else:
            # The initial log may include instructions and an unkeyed baseline.
            prior = [line for line in log if not line.startswith("- [")]
        need(log == prior + rows, f"only append the {name} entry to the ICML cycle log")
    if owner in result.get("next_papers", {}):
        need(question != "hold" and result["next_papers"][owner] == question,
             f"copy the reviewed Next ICML question into next_papers for {owner}")
