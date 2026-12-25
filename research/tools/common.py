import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def need(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def trial_matches(text, key):
    """An explicit declaration takes precedence over keys mentioned in notes."""
    forms = (key, f"`{key}`")
    declared = [line.partition(":")[2].strip() for line in text.splitlines()
                if line.lstrip().startswith("Original key:")]
    if declared:
        return len(declared) == 1 and declared[0] in forms
    return any(word in forms for word in text.split())
