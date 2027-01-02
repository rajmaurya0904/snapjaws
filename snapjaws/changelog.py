"""Generate markdown changelog entries from parsed Commit objects."""

from snapjaws.models import Commit


def format_changelog_entry(commit: Commit) -> str:
    """Format a Commit into a markdown changelog entry line.

    Args:
        commit: A parsed Commit object.

    Returns:
        A markdown-formatted changelog entry line, e.g.
        "- feat: add OAuth2 login" or "- fix(crash)!: resolve memory leak".
    """
    prefix = commit.type

    if commit.scope:
        prefix = f"{prefix}({commit.scope})"

    if commit.breaking_change:
        prefix = f"{prefix}!"

    return f"- {prefix}: {commit.description}"