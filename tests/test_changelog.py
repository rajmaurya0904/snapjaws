"""Tests for snapjaws.changelog."""

from snapjaws.changelog import format_changelog_entry, group_commits_by_type
from snapjaws.models import Commit


def test_format_changelog_entry_basic() -> None:
    commit = Commit(
        hash="abc1234",
        type="feat",
        scope=None,
        description="add OAuth2 login",
        body=None,
        footer=None,
        breaking_change=False,
        raw_message="feat: add OAuth2 login",
    )
    assert format_changelog_entry(commit) == "- feat: add OAuth2 login"


def test_format_changelog_entry_with_scope() -> None:
    commit = Commit(
        hash="abc1234",
        type="fix",
        scope="auth",
        description="prevent token expiration panic",
        body=None,
        footer=None,
        breaking_change=False,
        raw_message="fix(auth): prevent token expiration panic",
    )
    assert format_changelog_entry(commit) == "- fix(auth): prevent token expiration panic"


def test_format_changelog_entry_breaking() -> None:
    commit = Commit(
        hash="abc1234",
        type="feat",
        scope=None,
        description="drop support for v1 API",
        body=None,
        footer=None,
        breaking_change=True,
        raw_message="feat!: drop support for v1 API",
    )
    assert format_changelog_entry(commit) == "- feat!: drop support for v1 API"


def test_group_commits_by_type_ordering() -> None:
    c_fix = Commit(
        hash="1",
        type="fix",
        scope=None,
        description="bugfix",
        body=None,
        footer=None,
        breaking_change=False,
        raw_message="fix: bugfix",
    )
    c_feat = Commit(
        hash="2",
        type="feat",
        scope=None,
        description="feature",
        body=None,
        footer=None,
        breaking_change=False,
        raw_message="feat: feature",
    )
    c_docs = Commit(
        hash="3",
        type="docs",
        scope=None,
        description="docs",
        body=None,
        footer=None,
        breaking_change=False,
        raw_message="docs: docs",
    )

    grouped = group_commits_by_type([c_fix, c_docs, c_feat])
    assert list(grouped.keys()) == ["feat", "fix", "docs"]
    assert grouped["feat"] == [c_feat]
    assert grouped["fix"] == [c_fix]
    assert grouped["docs"] == [c_docs]


def test_group_commits_by_type_empty_input() -> None:
    grouped = group_commits_by_type([])
    assert grouped == {}

