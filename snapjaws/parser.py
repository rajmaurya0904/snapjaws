"""Parse conventional commit messages into Commit objects."""

import re

from snapjaws.commit_types import COMMIT_REGEX
from snapjaws.models import Commit

# Regex matching conventional commit footer tokens (e.g. "Closes #42", "BREAKING CHANGE: foo")
FOOTER_REGEX = re.compile(r"^(?:[a-zA-Z-]+(?:-[a-zA-Z-]+)*|BREAKING CHANGE):\s")


def parse_commit_message(raw_message: str) -> Commit:
    """Parse a raw commit message into a Commit object.

    Args:
        raw_message: The full commit message including subject, body, and footer.

    Returns:
        A Commit object with parsed fields. For non-conventional commits,
        returns a Commit with type="unknown" and the full message as description.
    """
    lines = raw_message.strip().split("\n")
    if not lines:
        return Commit(
            hash="",
            type="unknown",
            scope=None,
            description="",
            body=None,
            footer=None,
            breaking_change=False,
            raw_message=raw_message,
        )

    # Parse the first line (subject) with COMMIT_REGEX
    subject_line = lines[0]
    pattern = re.compile(COMMIT_REGEX)
    match = pattern.match(subject_line)

    if not match:
        # Non-conventional commit: treat entire message as description
        body_lines = [line for line in lines[1:]]
        # remove leading empty lines if any
        while body_lines and body_lines[0].strip() == "":
            body_lines.pop(0)
        return Commit(
            hash="",
            type="unknown",
            scope=None,
            description=subject_line,
            body="\n".join(body_lines) if body_lines else None,
            footer=None,
            breaking_change=False,
            raw_message=raw_message,
        )

    commit_type = match.group("type")
    scope = match.group("scope")
    breaking_change = bool(match.group("breaking"))
    description = match.group("subject")

    # Get the raw text after the subject line
    after_subject = raw_message[len(subject_line):]
    # Strip leading newlines
    after_subject = after_subject.lstrip("\n")

    if not after_subject:
        return Commit(
            hash="",
            type=commit_type,
            scope=scope,
            description=description,
            body=None,
            footer=None,
            breaking_change=breaking_change,
            raw_message=raw_message,
        )

    # Split remaining content into body and optional footer using double newline separator
    parts = after_subject.split("\n\n", 1)
    body_part = parts[0].strip() if parts[0].strip() else None
    footer_part = parts[1].strip() if len(parts) == 2 and parts[1].strip() else None

    body = body_part if body_part else None
    footer = footer_part if footer_part else None

    return Commit(
        hash="",
        type=commit_type,
        scope=scope,
        description=description,
        body=body,
        footer=footer,
        breaking_change=breaking_change,
        raw_message=raw_message,
    )