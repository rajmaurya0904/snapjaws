"""Generate markdown changelog entries from parsed Commit objects."""

from snapjaws.commit_types import CONVENTIONAL_TYPES
from snapjaws.models import Commit


def group_commits_by_type(commits: list[Commit]) -> dict[str, list[Commit]]:
    """Group commits by type in conventional-changelog order.

    Args:
        commits: A list of parsed Commit objects.

    Returns:
        A dict mapping commit type strings to lists of Commit objects.
        Keys are ordered per conventional-changelog precedence; only types
        that appear in ``commits`` are included.
    """
    order = {t: i for i, t in enumerate(CONVENTIONAL_TYPES)}
    grouped: dict[str, list[Commit]] = {}
    for commit in commits:
        grouped.setdefault(commit.type, []).append(commit)
    return dict(sorted(grouped.items(), key=lambda item: order.get(item[0], len(order))))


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