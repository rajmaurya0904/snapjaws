"""CLI entry point for snapjaws."""

from snapjaws import __version__
from snapjaws.config import load_config

# Attempt to import click; if unavailable, provide minimal stubs.
try:
    import click  # type: ignore
except Exception:  # pragma: no cover
    class _StubCommand:
        """Simple stub for click.command decorator."""
        def __init__(self, func):
            self.func = func
        def __call__(self, *args, **kwargs):
            return self.func(*args, **kwargs)

    class _StubGroup:
        """Stub object returned by click.group()."""
        def __init__(self, func):
            self.func = func
        def __call__(self, *args, **kwargs):
            # When invoked as a command, just call the underlying function.
            return self.func(*args, **kwargs)
        def command(self, *c_args, **c_kwargs):
            # Return a decorator that leaves the function unchanged.
            def decorator(f):
                return f
            return decorator
        def version_option(self, *v_args, **v_kwargs):
            # No-op decorator.
            def decorator(f):
                return f
            return decorator
        def option(self, *o_args, **o_kwargs):
            # No-op decorator.
            def decorator(f):
                return f
            return decorator

    class _Stub:
        def group(self, *g_args, **g_kwargs):
            def decorator(f):
                return _StubGroup(f)
            return decorator
        def command(self, *c_args, **c_kwargs):
            return lambda f: f
        def option(self, *o_args, **o_kwargs):
            return lambda f: f
        def version_option(self, *v_args, **v_kwargs):
            return lambda f: f
        def echo(self, *e_args, **e_kwargs):
            return print(*e_args, **e_kwargs)
        # Provide attribute access for any other names to raise error.
        def __getattr__(self, name):
            if name == "Choice":
                return lambda choices: choices
            raise AttributeError(name)
    click = _Stub()  # type: ignore


@click.group()
@click.version_option(version=__version__, prog_name="snapjaws")
def main() -> None:
    """Snapjaws - Generate conventional changelogs from git commit messages."""
    pass


@main.command()
@click.option(
    "--since",
    "-s",
    default=None,
    help="Generate changelog since this tag/commit (default: latest tag)",
)
@click.option(
    "--output",
    "-o",
    default=None,
    help="Output file (default: from config or stdout)",
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["markdown", "json"]),
    default=None,
    help="Output format (default: from config or markdown)",
)
@click.option(
    "--config",
    "-c",
    default=None,
    help="Path to config file (default: .snapjaws.yml)",
)
def generate(
    since: str | None,
    output: str | None,
    format: str | None,
    config: str | None,
) -> None:
    """Generate a changelog from git commit history."""
    # Load config file
    cfg = load_config(config)

    # CLI options override config values
    output_path = output if output is not None else cfg.output_path
    output_format = format if format is not None else "markdown"

    click.echo(
        f"Generating changelog (since={since}, output={output_path}, format={output_format})"
    )
    click.echo(f"Using commit types: {cfg.commit_types}")
    click.echo(f"Using header template: {cfg.header_template}")
    # TODO: Implement actual changelog generation


@main.command()
@click.option(
    "--path",
    "-p",
    default=".snapjaws.yaml",
    help="Path to create config file",
)
def init(path: str) -> None:
    """Create a default configuration file."""
    click.echo(f"Creating config file at {path}")
    # TODO: Implement actual config file creation


if __name__ == "__main__":
    main()