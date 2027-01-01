"""Conventional commit type constants and parsing patterns."""

CONVENTIONAL_TYPES = [
    "feat",
    "fix",
    "docs",
    "style",
    "refactor",
    "perf",
    "test",
    "chore",
    "build",
    "ci",
    "revert",
]

_TYPE_ALTERNATION = "|".join(CONVENTIONAL_TYPES)
COMMIT_REGEX = (
    r"^(?P<type>" + _TYPE_ALTERNATION + r")"
    r"(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?: (?P<subject>.+)$"
)
