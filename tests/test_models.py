"""Tests for snapjaws.models."""

from snapjaws.models import Commit

RAW = (
    "feat(auth): add OAuth2 login\n\nSupports Google and GitHub login providers.\n\nCloses #42"
)


def test_commit_dataclass_fields() -> None:
    commit = Commit(
        hash="abc1234",
        type="feat",
        scope="auth",
        description="add OAuth2 login",
        body="Supports Google and GitHub login providers.",
        footer="Closes #42",
        breaking_change=False,
        raw_message=RAW,
    )
    assert commit.hash == "abc1234"
    assert commit.type == "feat"
    assert commit.scope == "auth"
    assert commit.description == "add OAuth2 login"
    assert commit.body == "Supports Google and GitHub login providers."
    assert commit.footer == "Closes #42"
    assert commit.breaking_change is False
    assert commit.raw_message == RAW
