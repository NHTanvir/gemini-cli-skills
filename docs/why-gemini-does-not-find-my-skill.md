# Why doesn't Gemini CLI find my skill?

Gemini CLI looks for `SKILL.md` and `*/SKILL.md` inside each skills folder, one level deep. A skill in a nested folder such as `skills/web/pdf/SKILL.md` is skipped without an error.

Check, in order:

1. The folder layout is flat: `skills/<name>/SKILL.md`.
2. The frontmatter is valid YAML between `---` lines, and `name` equals the folder name.
3. The description is present and at most 1,024 characters.
4. You ran `/skills reload` after adding the file.
5. Another skill with the same name in a higher tier is not hiding it. See [same-name-which-wins.md](same-name-which-wins.md).

`python scripts/check.py` in this repository enforces 1 to 3 for every bundled skill.
