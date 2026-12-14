# Which skill wins when two have the same name?

The one in the higher-precedence location. From lowest to highest:

1. Built-in skills
2. Extension skills (this pack's bundled skills)
3. User skills, in `~/.gemini/skills/` or `~/.agents/skills/`
4. Workspace skills, in `.gemini/skills/` or `.agents/skills/`

Inside the same tier, the `.agents/skills/` folder wins over `.gemini/skills/`.

To override a bundled skill for one project, put a skill with the same name in that project's `.gemini/skills/` or `.agents/skills/`.
