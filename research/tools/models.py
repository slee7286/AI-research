"""Stable wire contracts. Never re-encode original bytes for an identity check."""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from typing import Any, Literal, NamedTuple, Never, NotRequired, Protocol, TypeAlias, TypedDict

from .common import SchemaError, need, sha as sha

# Open JSON objects at the wire boundary (including historical extensions).
# Use validated projections for fields driving state transitions.
Record: TypeAlias = dict[str, Any]
Usage: TypeAlias = dict[str, int]
Verdict = Literal['keep', 'pass', 'reject', 'fail', 'park', 'blocked']
Role = Literal['explorer', 'creative', 'adversary', 'literature', 'director', 'planner']
FailureKind = Literal['timeout', 'transient_infrastructure', 'infrastructure', 'malformed_output',
                      'schema_validation', 'research_decision', 'integrity', 'interrupted', 'internal']
SLUG = r"[a-z][a-z0-9-]{0,63}"
FIELDS = ("control", "test", "budget", "pass", "fail", "stop")
DESIGN = ('question', 'control', 'test', 'pass', 'fail', 'stop')


@dataclass(frozen=True, slots=True)
class Plan:
    raw: bytes
    name: str

    @classmethod
    def parse(cls, raw: bytes) -> Plan:
        matches = re.findall(rf"^<!-- study: ({SLUG}) -->\r?$", raw.decode(), re.MULTILINE)
        need(len(matches) == 1, "expected one valid study marker in next.md")
        return cls(raw, matches[0])

    @property
    def key(self) -> str:
        return f'{self.name}:{sha(self.raw)}'


class Identity(TypedDict):
    study: str
    plan_sha256: str


class Grade(TypedDict):
    verdict: Verdict
    finding: str
    plan_sha256: str
    evidence_level: NotRequired[str]


class Portfolio(TypedDict):
    stalled_turns: dict[str, int]
    next_papers: dict[str, str]
    deadlocks: dict[str, str]
    reopened: dict[str, str]


class Query(TypedDict):
    query: str
    urls: list[str]


class Report(TypedDict):
    model: str
    usage: Usage | None
    proposal: Record
    queries: list[Query]


class Decision(TypedDict):
    closed: str
    result_sha256: str
    proposal: Record
    queries: list[Query]
    routing_version: NotRequired[Literal[1, 2]]
    committee: NotRequired[dict[str, Report]]


class Reservation(TypedDict):
    attempt: str
    role: str
    start: str
    prompt: str
    binding: str
    submitted: str


class Attempt(TypedDict):
    reservation: str
    status: Literal['ok', 'failed']
    end: str
    digest: NotRequired[str]
    result: NotRequired[Record]
    kind: NotRequired[FailureKind]
    reason: NotRequired[str]
    retry_seconds: NotRequired[int | None]
    retry_after: NotRequired[int]
    usage: NotRequired[Usage | None]


class WorkerReceipt(TypedDict):
    paper: str
    key: str
    events_sha256: str | None
    state: Literal['candidate', 'failed', 'timeout']
    launch_failed: NotRequired[bool]
    error: NotRequired[str]


class CloseoutState(NamedTuple):
    snapshot: str
    ledger: str
    pending: bytes | None
    backlog: bytes | None


class Review(NamedTuple):
    raw: bytes
    result: Record
    context: str
    inputs: dict[str, str]
    decision: Record | None


class Invocation(Protocol):
    def __call__(self, prompt: str, /) -> Record: ...


def routing(row: Record) -> Literal[1, 2] | None:
    if 'routing_version' not in row:
        return None
    value = row['routing_version']
    if type(value) is not int or value not in (1, 2):
        raise SchemaError('unknown routing version')
    return 1 if value == 1 else 2


def study(plan: bytes) -> str:
    return Plan.parse(plan).name


def text(value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SchemaError('empty decision field')
    need(len(value) <= 4000 and value.isprintable(), 'use one short line per field')
    need('<' not in value and '](' not in value, 'use plain text in decision fields')
    return value


def encode(row: object) -> bytes:
    """Insertion order, two spaces and one newline: archive, not journal format."""
    return (json.dumps(row, indent=2, allow_nan=False) + '\n').encode()


def _unique(pairs: list[tuple[str, object]]) -> Record:
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise SchemaError('duplicate grade key or JSON member')
    return obj


def _invalid(_: str) -> Never:
    raise SchemaError('non-finite JSON number')


def _finite(token: str) -> float:
    value = float(token)
    return value if math.isfinite(value) else _invalid(token)


def decode(raw: bytes | str) -> object:
    try:
        return json.loads(raw, object_pairs_hook=_unique, parse_constant=_invalid, parse_float=_finite)
    except (json.JSONDecodeError, UnicodeError, RecursionError) as exc:
        raise SchemaError('invalid JSON document') from exc


def decode_object(raw: bytes | str) -> Record:
    value = decode(raw)
    if not isinstance(value, dict):
        raise SchemaError('expected a JSON object')
    return value


# Order and wording belong to the v1 assignment. Keep a neutral control.
LENSES = {
    "coupling": "an independent copy or a coupling; look for a pairwise identity",
    "extremal": "an extremal case; look for a tight boundary or minimal witness",
    "duality": "a variational or dual formulation; look for a certificate",
    "symmetry": "a symmetry or change of coordinates; look for an invariant",
}
