"""Tests for snapjaws.config."""

import tempfile
from pathlib import Path

import pytest

from snapjaws.commit_types import CONVENTIONAL_TYPES
from snapjaws.config import Config, ConfigError, load_config


def test_load_config_defaults_when_missing() -> None:
    """load_config returns defaults when config file does not exist."""
    config = load_config("/nonexistent/path/.snapjaws.yml")
    assert config.commit_types == list(CONVENTIONAL_TYPES)
    assert config.header_template == "# Changelog"
    assert config.output_path == "CHANGELOG.md"


def test_load_config_valid_file() -> None:
    """load_config parses a valid config file."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text(
            """
commit_types:
  - feat
  - fix
  - chore
header_template: "# My Changelog"
output_path: "docs/CHANGELOG.md"
""",
            encoding="utf-8",
        )
        config = load_config(str(config_path))
        assert config.commit_types == ["feat", "fix", "chore"]
        assert config.header_template == "# My Changelog"
        assert config.output_path == "docs/CHANGELOG.md"


def test_load_config_partial_file_uses_defaults() -> None:
    """load_config uses defaults for missing keys in a valid config file."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text(
            """
commit_types:
  - feat
  - fix
""",
            encoding="utf-8",
        )
        config = load_config(str(config_path))
        assert config.commit_types == ["feat", "fix"]
        assert config.header_template == "# Changelog"
        assert config.output_path == "CHANGELOG.md"


def test_load_config_empty_file_uses_defaults() -> None:
    """load_config uses defaults when config file is empty."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("", encoding="utf-8")
        config = load_config(str(config_path))
        assert config.commit_types == list(CONVENTIONAL_TYPES)
        assert config.header_template == "# Changelog"
        assert config.output_path == "CHANGELOG.md"


def test_load_config_invalid_yaml_raises() -> None:
    """load_config raises ConfigError for invalid YAML."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("invalid: [", encoding="utf-8")
        with pytest.raises(ConfigError, match="Invalid YAML"):
            load_config(str(config_path))


def test_load_config_non_mapping_raises() -> None:
    """load_config raises ConfigError when top-level is not a mapping."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("- item1\n- item2\n", encoding="utf-8")
        with pytest.raises(ConfigError, match="top level must be a mapping"):
            load_config(str(config_path))


def test_load_config_invalid_commit_types_raises() -> None:
    """load_config raises ConfigError when commit_types is not a list of strings."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("commit_types: not-a-list\n", encoding="utf-8")
        with pytest.raises(ConfigError, match="commit_types.*must be a list of strings"):
            load_config(str(config_path))

    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("commit_types: [1, 2, 3]\n", encoding="utf-8")
        with pytest.raises(ConfigError, match="commit_types.*must be a list of strings"):
            load_config(str(config_path))


def test_load_config_invalid_header_template_raises() -> None:
    """load_config raises ConfigError when header_template is not a string."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("header_template: 123\n", encoding="utf-8")
        with pytest.raises(ConfigError, match="header_template.*must be a string"):
            load_config(str(config_path))


def test_load_config_invalid_output_path_raises() -> None:
    """load_config raises ConfigError when output_path is not a string."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / ".snapjaws.yml"
        config_path.write_text("output_path: 456\n", encoding="utf-8")
        with pytest.raises(ConfigError, match="output_path.*must be a string"):
            load_config(str(config_path))


def test_config_dataclass_defaults() -> None:
    """Config dataclass has correct default values."""
    config = Config()
    assert config.commit_types == list(CONVENTIONAL_TYPES)
    assert config.header_template == "# Changelog"
    assert config.output_path == "CHANGELOG.md"


def test_config_dataclass_custom_values() -> None:
    """Config dataclass accepts custom values."""
    config = Config(
        commit_types=["feat", "fix"],
        header_template="# Custom",
        output_path="custom.md",
    )
    assert config.commit_types == ["feat", "fix"]
    assert config.header_template == "# Custom"
    assert config.output_path == "custom.md"
