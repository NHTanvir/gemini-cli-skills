# gemini-cli-skills — curated Gemini CLI skills, installed as one extension

A small, license-checked set of Agent Skills that installs into Gemini CLI as one auto-updating extension, plus a vetted list of what to add next.

```bash
gemini extensions install https://github.com/NHTanvir/gemini-cli-skills --auto-update
```

Then, in a Gemini CLI session, run `/skills reload` and `/skills list` to confirm the skills are loaded. Gemini CLI finds an extension's skills in its `skills/` folder.

- **Bundled skills** are copied into this extension. Skills written here are MIT. Skills copied from other projects come only from permissive licenses (MIT, Apache-2.0, BSD, CC-BY-4.0), at a pinned commit, with a `SOURCE.md` and an attribution in `NOTICE`.
- **Listed skills** are not copied. Their licenses are unknown or restrictive, so each has an install line and a link to GitHub at a pinned commit.
- CI keeps the layout Gemini needs: flat `skills/<name>/SKILL.md`, name equal to folder, description of 1,024 characters or fewer, and no Claude-only frontmatter keys.

**13 bundled skills** and **29 listed skills**.

## Bundled skills

Installed with the extension, in `skills/<name>/SKILL.md`.

### Authoring

Write commit messages, pull requests, changelogs and READMEs.

| Skill | What it does | Source | License |
|---|---|---|---|
| [`changelog-entry`](skills/changelog-entry/SKILL.md) | Writes changelog entries for users from merged changes. | written here | MIT |
| [`error-message-review`](skills/error-message-review/SKILL.md) | Reviews error messages in code for clarity and usefulness. | written here | MIT |
| [`git-commit-message`](skills/git-commit-message/SKILL.md) | Writes a clear commit message from the staged changes. | written here | MIT |
| [`pr-description`](skills/pr-description/SKILL.md) | Drafts a pull request title and description from the branch's changes. | written here | MIT |
| [`readme-review`](skills/readme-review/SKILL.md) | Reviews a README for a new reader and lists concrete fixes. | written here | MIT |

### Process

Habits for debugging, testing, planning and review.

| Skill | What it does | Source | License |
|---|---|---|---|
| [`finishing-a-development-branch`](skills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch) | MIT |
| [`receiving-code-review`](skills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review) | MIT |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging) | MIT |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development) | MIT |
| [`using-git-worktrees`](skills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees) | MIT |
| [`verification-before-completion`](skills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion) | MIT |

### Maintenance

Upgrade dependencies and triage failing tests.

| Skill | What it does | Source | License |
|---|---|---|---|
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Upgrades one dependency safely and fixes what breaks. | written here | MIT |
| [`test-triage`](skills/test-triage/SKILL.md) | Works out why tests fail and sorts the failures into real bugs, broken tests, flaky tests and environment problems. | written here | MIT |

## Listed skills

Not copied here. Install the ones you want with the line shown.

### Documents

| Skill | What it does | Install |
|---|---|---|
| [`docx`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/docx) | Creates, reads and edits Word documents, including tracked changes. | `npx skills add anthropics/skills --skill docx -a gemini-cli -g` |
| [`jupyter-notebook`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook) | Creates and edits Jupyter notebooks for experiments and tutorials from bundled templates. | `npx skills add openai/skills --skill jupyter-notebook -a gemini-cli -g` |
| [`pdf`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf) | Reads, creates and reviews PDFs, checking layout by rendering the pages. | `npx skills add openai/skills --skill pdf -a gemini-cli -g` |
| [`pptx`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx) | Builds and edits PowerPoint presentations and extracts their content. | `npx skills add anthropics/skills --skill pptx -a gemini-cli -g` |
| [`xlsx`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx) | Creates and analyses spreadsheets with formulas, formatting and charts. | `npx skills add anthropics/skills --skill xlsx -a gemini-cli -g` |

### Development

| Skill | What it does | Install |
|---|---|---|
| [`aspnet-core`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/aspnet-core) | Guides building and reviewing ASP.NET Core apps, from Blazor to Minimal APIs. | `npx skills add openai/skills --skill aspnet-core -a gemini-cli -g` |
| [`cli-creator`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/cli-creator) | Builds a composable command line tool from API docs, an OpenAPI spec or a script. | `npx skills add openai/skills --skill cli-creator -a gemini-cli -g` |
| [`frontend-design`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | Produces distinctive, production-grade front-end interfaces and avoids generic styling. | `npx skills add anthropics/skills --skill frontend-design -a gemini-cli -g` |
| [`mcp-builder`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/mcp-builder) | Guides creating high-quality MCP servers in Python or TypeScript. | `npx skills add anthropics/skills --skill mcp-builder -a gemini-cli -g` |
| [`skill-creator`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator) | Helps create, test and improve skills. | `npx skills add anthropics/skills --skill skill-creator -a gemini-cli -g` |

### Git and CI

| Skill | What it does | Install |
|---|---|---|
| [`gh-address-comments`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments) | Works through review and issue comments on the current branch's pull request with gh. | `npx skills add openai/skills --skill gh-address-comments -a gemini-cli -g` |
| [`gh-fix-ci`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci) | Inspects failing GitHub Actions checks, summarises the failure and drafts a fix plan. | `npx skills add openai/skills --skill gh-fix-ci -a gemini-cli -g` |

### Testing and Browser

| Skill | What it does | Install |
|---|---|---|
| [`playwright`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright) | Automates a real browser from the terminal for forms, snapshots and data extraction. | `npx skills add openai/skills --skill playwright -a gemini-cli -g` |
| [`screenshot`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/screenshot) | Captures the full screen, a window or a pixel region of the desktop. | `npx skills add openai/skills --skill screenshot -a gemini-cli -g` |
| [`webapp-testing`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing) | Tests local web applications with Playwright and captures screenshots and logs. | `npx skills add anthropics/skills --skill webapp-testing -a gemini-cli -g` |

### Security

| Skill | What it does | Install |
|---|---|---|
| [`security-best-practices`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/security-best-practices) | Reviews code against language and framework security best practices on request. | `npx skills add openai/skills --skill security-best-practices -a gemini-cli -g` |
| [`security-threat-model`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/security-threat-model) | Builds a repository-based threat model with trust boundaries and abuse paths. | `npx skills add openai/skills --skill security-threat-model -a gemini-cli -g` |

### Deployment

| Skill | What it does | Install |
|---|---|---|
| [`cloudflare-deploy`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/cloudflare-deploy) | Deploys apps and infrastructure to Cloudflare Workers, Pages and related services. | `npx skills add openai/skills --skill cloudflare-deploy -a gemini-cli -g` |
| [`netlify-deploy`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/netlify-deploy) | Deploys and links web projects on Netlify with its command line tool. | `npx skills add openai/skills --skill netlify-deploy -a gemini-cli -g` |
| [`vercel-deploy`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/vercel-deploy) | Deploys applications and websites to Vercel and returns the link. | `npx skills add openai/skills --skill vercel-deploy -a gemini-cli -g` |

### Design

| Skill | What it does | Install |
|---|---|---|
| [`canvas-design`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design) | Creates posters and visual art as PNG or PDF files. | `npx skills add anthropics/skills --skill canvas-design -a gemini-cli -g` |
| [`figma-implement-design`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/figma-implement-design) | Turns Figma designs into production code with close visual fidelity. | `npx skills add openai/skills --skill figma-implement-design -a gemini-cli -g` |
| [`web-design-guidelines`](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines) | Reviews interface code against web design and accessibility guidelines. | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a gemini-cli -g` |

### Productivity

| Skill | What it does | Install |
|---|---|---|
| [`doc-coauthoring`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring) | Guides a structured workflow for co-authoring documents, specs and proposals. | `npx skills add anthropics/skills --skill doc-coauthoring -a gemini-cli -g` |
| [`internal-comms`](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/internal-comms) | Writes internal updates such as status reports, newsletters and FAQs. | `npx skills add anthropics/skills --skill internal-comms -a gemini-cli -g` |
| [`openai-docs`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/openai-docs) | Answers questions about building with OpenAI products using current official docs. | `npx skills add openai/skills --skill openai-docs -a gemini-cli -g` |
| [`sentry`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/sentry) | Inspects Sentry issues and recent production errors with read-only queries. | `npx skills add openai/skills --skill sentry -a gemini-cli -g` |

### Audio

| Skill | What it does | Install |
|---|---|---|
| [`speech`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/speech) | Generates narration and voiceover with the OpenAI Audio API. | `npx skills add openai/skills --skill speech -a gemini-cli -g` |
| [`transcribe`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/transcribe) | Transcribes audio to text with optional speaker labels. | `npx skills add openai/skills --skill transcribe -a gemini-cli -g` |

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
