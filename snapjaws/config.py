"""Configuration loading and validation for snapjaws."""

from dataclasses import dataclass, field
from pathlib import Path

import yaml

from snapjaws.commit_types import CONVENTIONAL_TYPES

DEFAULT_CONFIG_PATH = ".snapjaws.yml"


@dataclass
class Config:
    """Snapjaws configuration with validated schema and defaults."""

    commit_types: list[str] = field(default_factory=lambda: list(CONVENTIONAL_TYPES))
    header_template: str = "# Changelog"
    output_path: str = "CHANGELOG.md"


class ConfigError(ValueError):
    """Raised when a config file fails validation."""


def load_config(path: str | None = None) -> Config:
    """Load and validate a .snapjaws.yml config file.

    Args:
        path: Path to the config file. Defaults to ``.snapjaws.yml`` in the
            current working directory. If the file does not exist, defaults are
            returned.

    Returns:
        A validated :class:`Config` instance.

    Raises:
        ConfigError: If the YAML is malformed or the schema is invalid.
    """
    config_path = Path(path) if path else Path(DEFAULT_CONFIG_PATH)

    if not config_path.is_file():
        return Config()

    try:
        data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {config_path}: {exc}") from exc

    if data is None:
        return Config()

    if not isinstance(data, dict):
        raise ConfigError(
            f"Invalid config in {config_path}: top level must be a mapping, "
            f"got {type(data).__name__}"
        )

    commit_types = data.get("commit_types", list(CONVENTIONAL_TYPES))
    header_template = data.get("header_template", "# Changelog")
    output_path = data.get("output_path", "CHANGELOG.md")

    if not isinstance(commit_types, list) or not all(
        isinstance(item, str) for item in commit_types
    ):
        raise ConfigError(
            f"Invalid config in {config_path}: 'commit_types' must be a list of strings"
        )

    if not isinstance(header_template, str):
        raise ConfigError(
            f"Invalid config in {config_path}: 'header_template' must be a string"
        )

    if not isinstance(output_path, str):
        raise ConfigError(
            f"Invalid config in {config_path}: 'output_path' must be a string"
        )

    return Config(
        commit_types=commit_types,
        header_template=header_template,
        output_path=output_path,
    )
