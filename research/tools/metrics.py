"""Opt-in operation-local counters. No argument, result or exception logging."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Callable
from contextvars import ContextVar
from dataclasses import dataclass, field
from enum import StrEnum
from functools import wraps
import json
import logging
import os
from pathlib import Path
import tempfile
from time import perf_counter
from typing import ParamSpec, TypeVar

from .common import ROOT

DIRECTORY = ROOT / 'build/metrics'
P = ParamSpec('P')
T = TypeVar('T')


class Metric(StrEnum):
    COMMAND = 'command'
    PREFLIGHT = 'preflight'
    ARCHIVE = 'archive'
    GIT = 'git'
    FILES = 'files'
    RECORDS = 'records'
    INDEX = 'literature_index'
    QUERY = 'literature_query'
    TESTS = 'suite'
    QUEUE = 'planner_queue'
    INVOCATION = 'planner_external'
    RETRY = 'retry'
    CACHE = 'cache_hit'
    THROTTLE = 'throttled'
    TRANSIENT = 'transient_infrastructure'
    TIMEOUT = 'timeout'
    INFRASTRUCTURE = 'infrastructure'
    MALFORMED = 'malformed_output'
    SCHEMA = 'schema_validation'
    SCIENCE = 'research_decision'
    INTEGRITY = 'integrity'
    INTERRUPTED = 'interrupted'
    INTERNAL = 'internal'
    EXPLORER = 'explorer'
    CREATIVE = 'creative'
    ADVERSARY = 'adversary'
    LITERATURE = 'literature'
    DIRECTOR = 'director'
    PLANNER = 'planner'
    PLANNING = 'planning'


@dataclass(slots=True)
class Sample:
    counts: Counter[Metric] = field(default_factory=Counter)
    seconds: defaultdict[Metric, float] = field(default_factory=lambda: defaultdict(float))

    def save(self) -> None:
        try:
            if DIRECTORY.resolve() != DIRECTORY:
                return
            DIRECTORY.mkdir(mode=0o700, exist_ok=True, parents=True)
            with tempfile.NamedTemporaryFile(mode='w', dir=DIRECTORY, suffix='.json', delete=False) as file:
                json.dump({'counts': self.counts, 'seconds': self.seconds}, file, sort_keys=True)
        except (OSError, RuntimeError):
            # A disabled or unwritable diagnostic destination cannot abort publication.
            logging.getLogger(__name__).debug('local metrics unavailable')


_current: ContextVar[Sample | None] = ContextVar('research_metrics', default=None)


def record(metric: Metric, seconds: float | None = None, *, count: int = 1) -> None:
    sample = _current.get()
    if sample is not None and isinstance(metric, Metric):
        sample.counts[metric] += count
        if seconds is not None:
            sample.seconds[metric] += seconds


def measured(metric: Metric) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Nested operations share one sample; never collect function arguments."""
    def decorate(fn: Callable[P, T]) -> Callable[P, T]:
        @wraps(fn)
        def timed(*args: P.args, **kwargs: P.kwargs) -> T:
            token = None
            sample = _current.get()
            if sample is None:
                if os.environ.get('AI_RESEARCH_METRICS') != '1':
                    return fn(*args, **kwargs)
                sample = Sample()
                token = _current.set(sample)
            start = perf_counter()
            try:
                return fn(*args, **kwargs)
            finally:
                record(metric, perf_counter() - start)
                if token is not None:
                    _current.reset(token)
                    sample.save()
        return timed
    return decorate
