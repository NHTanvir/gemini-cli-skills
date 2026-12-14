## For coding agents

```
Skills from gemini-cli-skills live in the extension's skills/<name>/SKILL.md (flat, one level).
After installing or updating, run /skills reload, then /skills list to confirm.
For a listed (not bundled) skill, use the install line shown next to it in README.md.
```

## Which skill wins when two have the same name?

The higher tier: workspace skills beat user skills, user skills beat extension skills, and extension skills beat built-in ones. See [docs](docs/same-name-which-wins.md).

## Docs

- [Install agent skills in Gemini CLI](docs/install-agent-skills-in-gemini-cli.md)
- [Why Gemini CLI does not find my skill](docs/why-gemini-does-not-find-my-skill.md)
- [Can Gemini CLI use Claude Code skills?](docs/claude-code-skills-in-gemini-cli.md)
- [Which skill wins when two have the same name?](docs/same-name-which-wins.md)
- [gemini skills install vs gemini extensions install](docs/skills-install-vs-extensions-install.md)
- [Compared with VoltAgent/claude-code-skills](docs/comparison.md)

## Tested with

Checks run in CI without calling any model. Loading the extension in a live Gemini CLI (`gemini extensions install <path>` then `/skills list`) is a manual step. It has not been done for this release: the Gemini CLI available while building (0.1.18) is older than the skills feature. Record the version you tested in an issue.

## What this is not

No MCP servers, custom commands, themes or settings in the extension. No model calls in CI. Not a 1,000-entry list or a website. No bots that bump pinned commits. No Claude plugin or Codex packaging yet. Nothing with an unknown or restrictive license is ever copied.

## Maintaining

```bash
uv sync
uv run python scripts/check.py     # layout, frontmatter, licenses, provenance, manifest
uv run python scripts/sync.py      # re-copy vendored skills at their pinned commits
uv run python scripts/render.py    # regenerate this README
uv run python scripts/upstream.py  # report upstream changes since the pinned commits
```

MIT licensed. Copied skills keep their own licenses (see `NOTICE`).
