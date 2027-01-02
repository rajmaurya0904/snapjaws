"""Tests for snapjaws.changelog."""

from snapjaws.changelog import format_changelog_entry, generate_changelog, group_commits_by_type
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


def _commit(
    type_: str, description: str, scope: str | None = None, breaking: bool = False
) -> Commit:
    return Commit(
        hash="abc1234",
        type=type_,
        scope=scope,
        description=description,
        body=None,
        footer=None,
        breaking_change=breaking,
        raw_message=f"{type_}: {description}",
    )


def test_generate_changelog_full_output() -> None:
    commits = [
        _commit("fix", "prevent token expiration panic", scope="auth"),
        _commit("feat", "add OAuth2 login"),
        _commit("docs", "document rate limits"),
    ]
    result = generate_changelog(commits, version="1.0.0", date="2024-01-15")
    assert result == (
        "## [1.0.0] - 2024-01-15\n"
        "\n"
        "### Features\n"
        "\n"
        "- feat: add OAuth2 login\n"
        "\n"
        "### Bug Fixes\n"
        "\n"
        "- fix(auth): prevent token expiration panic\n"
        "\n"
        "### Documentation\n"
        "\n"
        "- docs: document rate limits"
    )


def test_generate_changelog_empty_commits() -> None:
    result = generate_changelog([], version="0.1.0", date="2024-01-15")
    assert result == "## [0.1.0] - 2024-01-15"


def test_generate_changelog_unknown_type_section() -> None:
    commits = [_commit("unknown", "something odd")]
    result = generate_changelog(commits, version="0.2.0", date="2024-02-01")
    assert result == (
        "## [0.2.0] - 2024-02-01\n"
        "\n"
        "### Unknown\n"
        "\n"
        "- unknown: something odd"
    )

