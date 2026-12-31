"""Scientific grade, team composition and successor validation."""

import re
from typing import get_args

from . import committee, next_search, publication, roster
from .common import need, sha
from .models import DESIGN, FIELDS, SLUG, Grade, Record, Verdict, fields, routing, searches, study, text
from .portfolio import paper_ids, validate_portfolio as check_maps

VERDICTS = get_args(Verdict)
LEVELS = ("none", "mechanism", "comparative", "replication-ready", "measured", *publication.THEORY)


def validate_portfolio(result: Record, before: bytes, *, required: bool = False, archived: bool = False) -> None:
    if mode := roster.mode(result):
        need(compose(before, result[mode]) == result, 'team grade or routing changed')
    check_maps(result, before, required=required, archived=archived)


def validate_result(result: Record, before: bytes, *, require_level: bool = False,
                    require_portfolio: bool = False, archived: bool = False) -> None:
    need(isinstance(result, dict) and result.get("verdict") in VERDICTS, "not final")
    header = Grade(verdict=result["verdict"], finding=text(result.get("finding")),
                   plan_sha256=result.get("plan_sha256", ""))
    need(header["plan_sha256"] == sha(before), "result for a different plan")
    validate_portfolio(result, before, required=require_portfolio, archived=archived)
    validate_finding(result, require_level=require_level)


def validate_finding(result: Record, *, require_level: bool = True) -> None:
    need(result.get('verdict') in VERDICTS, 'not final')
    finding = text(result.get("finding"))
    need(len(finding.encode()) <= 4000, "summarize the finding in 4000 UTF-8 bytes")
    if require_level or "evidence_level" in result:
        need(result.get("evidence_level") in LEVELS, "missing or invalid evidence_level")
        if result["evidence_level"] in publication.THEORY:
            publication.audit(result)
        if result["verdict"] == "blocked" or "blocked_on" in result:
            need(re.fullmatch(SLUG, text(result.get("blocked_on"))), "use a stable missing-fact slug")
            need(len(text(result.get("reopen")).encode()) <= 320, "limit reopen to 320 bytes")


def validate_decision(decision: Record, result: Record | None = None) -> str:
    fields(decision, {'proposal', 'queries'}, 'decision')
    version = routing(decision)
    if version == 2:
        fields(decision, {'committee', 'lens', 'plan_sha256', 'model', 'usage'}, 'committee')
        if result is None or not isinstance(result.get("next_papers"), dict):
            raise ValueError("missing committee paper IDs")
        # Historic numeric proposals predate the council's redirection field.
        proposal = fields(decision["proposal"], {"budget"}, "proposal")
        stalled = committee.redirects(result) if proposal["budget"] == "unlimited" else ()
        committee.validate(decision, list(result["next_papers"]), stalled)
    else:
        need("committee" not in decision, "missing committee routing version")
    proposal = fields(decision["proposal"], {*FIELDS, "study", "ranked", "lead", "relevance"}, "proposal")
    need(re.fullmatch(SLUG, text(proposal["study"])), "unsafe successor name")
    minutes = proposal.get("budget")
    need(minutes == "unlimited" or (type(minutes) is int and 1 <= minutes <= 30),
         "expected unlimited or a legacy 1–30 minute budget")
    for field in (*FIELDS, "relevance"):
        if field != "budget":
            text(proposal[field])
    ranked = proposal["ranked"]
    need(isinstance(ranked, list) and len(ranked) == 3, "rank three alternatives")
    for choice in ranked:
        fields(choice, {"title", "why"}, "ranked choice")
    titles = {text(c["title"]).strip().casefold() for c in ranked}
    need(len(titles) == 3, "duplicate alternatives")
    for choice in ranked:
        text(choice["why"])
    lead = text(proposal["lead"])
    need(re.fullmatch(r"https://[^\s<>]+", lead), "expected an HTTPS lead")
    queries = searches(decision["queries"])
    hits = {u for q in queries for u in q["urls"]}
    need(lead in hits, "lead was not returned by search")
    if version is not None:
        next_search.validate_queries(queries)
        next_search.validate_routes(proposal)
    return text(proposal["study"])


def compose(before: bytes, record: Record) -> Record:
    """Derive the normal routing fields, never pool proof strength across papers."""
    fields(record, {'arms', 'focus', 'evidence'}, 'team record')
    proof = fields(record['evidence'], {'key', 'receipts'}, 'team evidence')
    need(proof['key'] == f'{study(before)}:{sha(before)}', 'team key mismatch')
    mode = 'team' if 'projects' in proof else 'four'
    owner = roster.owner(proof)
    need(mode == 'team' or owner == publication.PREVIOUS_ICML_ID, 'unexpected legacy ICML assignment')
    projects = set(roster.topics(proof['projects'])) if mode == 'team' else set(publication.LEGACY_TRACKS)
    frozen = paper_ids(before, fixed=True, known=projects)
    arms, focus = record['arms'], record['focus']
    need(isinstance(arms, dict) and isinstance(proof['receipts'], dict) and
         arms.keys() == proof['receipts'].keys() == projects, 'expected one reviewed grade per registered project')
    need(isinstance(focus, str) and focus in arms, 'choose one focus from the team')
    turns, deadlocks, questions = {}, {}, {}
    for paper, arm in arms.items():
        fields(arm, {'grade', 'stalled_turns'}, 'arm')
        receipt = fields(proof['receipts'][paper], {'state'}, 'receipt')
        need(receipt['state'] in ('candidate', 'failed', 'timeout'), 'unknown worker state')
        need(set(arm) <= {'grade', 'next', 'stalled_turns', 'deadlock', 'no_change'}, 'unexpected arm field')
        row = fields(arm['grade'], {'verdict', 'finding'}, 'arm grade')
        need(not set(row).intersection(('four', 'team', 'stalled_turns', 'deadlocks', 'reopened', 'next_papers',
                                        'plan_sha256')), 'routing belongs to the integrator')
        validate_finding(row)
        publication.audit(row)
        need(isinstance(row.get('independent_check'), str) and row['independent_check'].strip(),
             f'{paper}: missing independent_check')
        if row['evidence_level'] in publication.THEORY:
            need('maturity' in row, f'{paper}: record proof maturity')
        if proof['receipts'][paper]['state'] != 'candidate':
            need(row['verdict'] in ('blocked', 'park') and row['evidence_level'] == 'none',
                 f'{paper}: failed worker cannot support a finding')
        turns[paper] = arm['stalled_turns']
        if 'deadlock' in arm:
            need('next' not in arm, 'never assign work to a deadlocked paper')
            deadlocks[paper] = arm['deadlock']
            continue
        proposal = fields(arm.get('next'), set(DESIGN), f'{paper}: incomplete next proposal', exact=True)
        for name in DESIGN:
            text(proposal[name])
        question = proposal['question']
        need(question.endswith('?') and len(question.encode()) <= 320 and proposal['pass'] != proposal['fail'],
             f'{paper}: invalid next question or identical outcomes')
        questions[paper] = question
    need(focus in questions and len(set(questions.values())) == len(questions), 'choose distinct viable successors')
    return dict(arms[frozen[0]]['grade'], plan_sha256=sha(before), stalled_turns=turns,
                deadlocks=deadlocks, next_papers={focus: questions[focus]}, **{mode: record})
