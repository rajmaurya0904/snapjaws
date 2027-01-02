"""Generate markdown changelog entries from parsed Commit objects."""

from snapjaws.commit_types import CONVENTIONAL_TYPES
from snapjaws.models import Commit

# Human-readable section titles for each conventional commit type.
SECTION_TITLES = {
    "feat": "Features",
    "fix": "Bug Fixes",
    "docs": "Documentation",
    "style": "Styles",
    "refactor": "Code Refactoring",
    "perf": "Performance Improvements",
    "test": "Tests",
    "chore": "Chores",
    "build": "Builds",
    "ci": "Continuous Integration",
    "revert": "Reverts",
}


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


def generate_changelog(commits: list[Commit], version: str, date: str) -> str:
    """Generate a full markdown changelog from a list of commits.

    Args:
        commits: A list of parsed Commit objects.
        version: The version string for the release (e.g., "1.0.0").
        date: The release date string (e.g., "2024-01-15").

    Returns:
        A complete markdown changelog string with version header, date,
        and grouped sections for each commit type.
    """
    grouped = group_commits_by_type(commits)

    lines = [f"## [{version}] - {date}", ""]

    for commit_type, type_commits in grouped.items():
        title = SECTION_TITLES.get(commit_type, commit_type.capitalize())
        lines.append(f"### {title}")
        lines.append("")
        for commit in type_commits:
            lines.append(format_changelog_entry(commit))
        lines.append("")

    # Remove trailing empty line
    if lines and lines[-1] == "":
        lines.pop()

    return "\n".join(lines)