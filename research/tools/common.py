import hashlib
import os
import tempfile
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

def sync_directory(path: Path) -> None:
    fd = os.open(path, os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def stage_bytes(path: Path, data: bytes) -> None:
    """Flush a new, private staging file before publishing its name."""
    with path.open('xb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def install(path: Path, data: bytes, *, replace: bool = False) -> None:
    """Publish flushed bytes on the same filesystem. Evidence is write-once."""
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        source = Path(tmp) / 'record'
        stage_bytes(source, data)
        if replace:
            source.replace(path)
        else:
            os.link(source, path)
        sync_directory(path.parent)
