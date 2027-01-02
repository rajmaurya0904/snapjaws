"""Tests for snapjaws.parser."""

from snapjaws.models import Commit
from snapjaws.parser import parse_commit_message


def test_parse_simple_feat_commit() -> None:
    commit = parse_commit_message("feat: add login")
    assert isinstance(commit, Commit)
    assert commit.type == "feat"
    assert commit.scope is None
    assert commit.description == "add login"
    assert commit.body is None
    assert commit.footer is None
    assert commit.breaking_change is False
    assert commit.raw_message == "feat: add login"


def test_parse_simple_fix_commit() -> None:
    commit = parse_commit_message("fix: crash on empty input")
    assert commit.type == "fix"
    assert commit.scope is None
    assert commit.description == "crash on empty input"
    assert commit.breaking_change is False


def test_parse_commit_with_scope() -> None:
    commit = parse_commit_message("fix(core): crash on empty input")
    assert commit.type == "fix"
    assert commit.scope == "core"
    assert commit.description == "crash on empty input"


def test_parse_breaking_change_without_scope() -> None:
    commit = parse_commit_message("docs!: remove stale guide")
    assert commit.type == "docs"
    assert commit.scope is None
    assert commit.description == "remove stale guide"
    assert commit.breaking_change is True


def test_parse_breaking_change_with_scope() -> None:
    commit = parse_commit_message("refactor(api)!: simplify endpoints")
    assert commit.type == "refactor"
    assert commit.scope == "api"
    assert commit.description == "simplify endpoints"
    assert commit.breaking_change is True


def test_parse_commit_with_body_and_footer() -> None:
    raw = (
        "feat(auth): add OAuth2 login\n\n"
        "Supports Google and GitHub login providers.\n\n"
        "Closes #42"
    )
    commit = parse_commit_message(raw)
    assert commit.type == "feat"
    assert commit.scope == "auth"
    assert commit.description == "add OAuth2 login"
    assert commit.body == "Supports Google and GitHub login providers."
    assert commit.footer == "Closes #42"
    assert commit.breaking_change is False


def test_parse_non_conventional_commit_fallback() -> None:
    raw = "deploy: ship it\n\njust shipping stuff"
    commit = parse_commit_message(raw)
    assert commit.type == "unknown"
    assert commit.scope is None
    assert commit.description == "deploy: ship it"
    assert commit.body == "just shipping stuff"
    assert commit.breaking_change is False
    assert commit.raw_message == raw


def test_parse_empty_message() -> None:
    commit = parse_commit_message("")
    assert commit.type == "unknown"
    assert commit.description == ""
    assert commit.body is None
    assert commit.raw_message == ""