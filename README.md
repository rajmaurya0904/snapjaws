# Snapjaws

**A tool that reads your git history, parses conventional commit messages, and emits a ready-to-paste markdown changelog — so maintainers never hand-write release notes again.**

Every release, someone scrolls through a wall of commit messages and hand-writes the changelog — or skips it and ships release notes that miss the breaking changes. Snapjaws walks your git history, groups commits by conventional type, and emits a formatted changelog in seconds.

## Example

```bash
snapjaws generate --since v1.0.0 --output CHANGELOG.md
```

```
## [1.1.0] - 2024-04-10

### Features

- feat(auth): add OAuth2 login
- feat(api): add users endpoint

### Bug Fixes

- fix(crash)!: resolve memory leak
- fix(ui): correct button alignment

### Documentation

- docs(readme): update install instructions
```

## Install

```bash
pip install -e ".[dev]"
```

The package is not published to PyPI; install it editable from this checkout.

## Usage

- `snapjaws generate` — generate a changelog from git history (default: since latest tag).
- `snapjaws generate --since v1.0.0` — only include commits after the given tag/commit.
- `snapjaws generate --output CHANGELOG.md` — write to a file instead of stdout.
- `snapjaws generate --format json` — emit JSON instead of markdown.

## How it works

- **Conventional commit parsing** — each commit subject is matched against the conventional commit grammar (`type(scope)!: subject`), extracting type, optional scope, breaking-change marker (`!`), and description; non-conventional commits fall back to `type=unknown`.
- **Git history traversal** — walks commits backward from HEAD (or from `--since`), collecting each commit's full message for parsing.
- **Section grouping** — parsed commits are grouped by type in conventional-changelog precedence (feat, fix, docs, …), with unknown types last; each group gets a human-readable section title.
- **Markdown generation** — emits a versioned header (`## [1.1.0] - 2024-04-10`), one section per commit type, and a `- type(scope)!: description` entry line per commit.

## Limitations

- Requires conventional commit messages (type(scope)!: subject) to parse types; non-conventional commits fall back to `unknown`.
- Depends on GitPython for git history traversal; not suitable for environments where GitPython cannot be installed.
- Does not support monorepos; operates on a single repository's git history only.
- Custom commit types require configuration via `.snapjaws.yml` `commit_types`; otherwise only the built-in types are recognised.
- Does not parse multi-line bodies or footers into structured fields beyond storing them raw.
- Does not bump versions or create git tags; you supply the version/date.
- Breaking-change detection relies on the `!` marker in the subject line only.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).