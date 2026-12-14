# Can Gemini CLI use Claude Code skills?

Often yes. A skill is a folder with a `SKILL.md`, and both tools read that layout. A skill written for Claude Code works in Gemini CLI when it uses only `name` and `description` frontmatter and plain instructions.

It may not work as written when it:

- uses Claude-only frontmatter keys: `context`, `agent`, `hooks`, `disable-model-invocation`, `user-invocable`, `argument-hint` or `model`,
- tells the agent to call a tool or subagent that only Claude Code has, or
- refers to other skills by a Claude plugin name.

This pack rejects Claude-only keys in bundled skills. Some copied skills mention sibling skills by name, for example `superpowers:test-driven-development`; here the sibling skill has the same name without the prefix.
