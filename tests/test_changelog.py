"""Tests for snapjaws.changelog."""

from snapjaws.changelog import format_changelog_entry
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


def test_format_changelog_entry_breaking_with_scope() -> None:
    commit = Commit(
        hash="abc1234",
        type="refactor",
        scope="core",
        description="change plugin interface",
        body=None,
        footer=None,
        breaking_change=True,
        raw_message="refactor(core)!: change plugin interface",
    )
    assert format_changelog_entry(commit) == "- refactor(core)!: change plugin interface"
