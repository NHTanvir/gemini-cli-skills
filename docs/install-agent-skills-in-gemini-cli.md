# How do I install agent skills in Gemini CLI?

Three ways, from broadest to narrowest.

**This pack, as an extension** (all bundled skills, auto-updating):

```bash
gemini extensions install https://github.com/NHTanvir/gemini-cli-skills --auto-update
```

**One skill from a single-skill repository:**

```bash
gemini skills install https://github.com/user/repo.git --scope user
```

**One skill from a repository that holds many:**

```bash
npx skills add owner/repo --skill name -a gemini-cli -g
```

After any of these, run `/skills reload` in a Gemini CLI session and `/skills list` to confirm. Skills are loaded from `~/.gemini/skills/` or `~/.agents/skills/` for you, and `.gemini/skills/` or `.agents/skills/` for a project.
