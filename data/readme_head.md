# gemini-cli-skills — curated Gemini CLI skills, installed as one extension

A small, license-checked set of Agent Skills that installs into Gemini CLI as one auto-updating extension, plus a vetted list of what to add next.

```bash
gemini extensions install https://github.com/NHTanvir/gemini-cli-skills --auto-update
```

Then, in a Gemini CLI session, run `/skills reload` and `/skills list` to confirm the skills are loaded. Gemini CLI finds an extension's skills in its `skills/` folder.

- **Bundled skills** are copied into this extension. Skills written here are MIT. Skills copied from other projects come only from permissive licenses (MIT, Apache-2.0, BSD, CC-BY-4.0), at a pinned commit, with a `SOURCE.md` and an attribution in `NOTICE`.
- **Listed skills** are not copied. Their licenses are unknown or restrictive, so each has an install line and a link to GitHub at a pinned commit.
- CI keeps the layout Gemini needs: flat `skills/<name>/SKILL.md`, name equal to folder, description of 1,024 characters or fewer, and no Claude-only frontmatter keys.
