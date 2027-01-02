"""Data models for parsed commit data."""

from dataclasses import dataclass


@dataclass
class Commit:
    """A parsed conventional commit message."""

    hash: str
    type: str
    scope: str | None
    description: str
    body: str | None
    footer: str | None
    breaking_change: bool
    raw_message: str
