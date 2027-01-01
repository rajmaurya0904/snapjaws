"""Tests for snapjaws.commit_types."""

import re

from snapjaws.commit_types import COMMIT_REGEX, CONVENTIONAL_TYPES


def test_conventional_types_contains_expected() -> None:
    expected = [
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
    assert CONVENTIONAL_TYPES == expected


def test_commit_regex_matches_valid_commits() -> None:
    pattern = re.compile(COMMIT_REGEX)

    cases = [
        ("feat: add login", "feat", None, False, "add login"),
        ("fix(core): crash on empty input", "fix", "core", False, "crash on empty input"),
        ("docs!: remove stale guide", "docs", None, True, "remove stale guide"),
        ("refactor(api)!: simplify endpoints", "refactor", "api", True, "simplify endpoints"),
        ("chore: bump deps", "chore", None, False, "bump deps"),
    ]
    for message, typ, scope, breaking, subject in cases:
        m = pattern.match(message)
        assert m is not None, message
        assert m.group("type") == typ
        assert m.group("scope") == scope
        assert bool(m.group("breaking")) is breaking
        assert m.group("subject") == subject


def test_commit_rejects_invalid_type() -> None:
    pattern = re.compile(COMMIT_REGEX)
    assert pattern.match("deploy: ship it") is None
    assert pattern.match("feat:") is None
