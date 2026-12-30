import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class IntegrityError(ValueError):
    """A research invariant failed; never continue the current transition."""


class SchemaError(IntegrityError):
    """An untrusted record cannot be interpreted safely."""


class HistoryError(IntegrityError):
    """The on-disk chain does not match its index or its evidence."""


def need(condition: object, message: str) -> None:
    if not condition:
        raise IntegrityError(message)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def trial_matches(text: str, key: str) -> bool:
    """An explicit declaration takes precedence over keys mentioned in notes."""
    forms = (key, f"`{key}`")
    declared = [line.partition(":")[2].strip() for line in text.splitlines()
                if line.lstrip().startswith("Original key:")]
    if declared:
        return len(declared) == 1 and declared[0] in forms
    return any(word in forms for word in text.split())


def local(path: Path) -> Path:
    need(path.resolve() == path, f"unexpected symlink: {path}")
    return path
