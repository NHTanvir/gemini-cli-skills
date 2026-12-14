---
name: git-commit-message
description: Writes a clear commit message from the staged changes. Use when the user asks for a commit message, wants to commit, or asks you to summarise what is staged. Do not commit, push or amend anything unless the user says so.
---

# Git commit message

Write the message from what is actually staged, not from memory of the conversation.

## Steps

1. Look at the staged changes with `git diff --staged` and the last ten commit subjects with `git log --oneline -10`.
2. Match the project's existing style. If it uses a convention such as Conventional Commits, follow it exactly.
3. Write a subject line in the imperative mood, at most 72 characters, with no trailing period.
4. Add a body only when the reason is not obvious from the diff. Explain why, not what. Wrap lines at 72 characters.
5. If the staged changes cover two unrelated things, say so and suggest splitting them.

## Rules

- Never claim a change the diff does not contain.
- Do not mention ticket numbers unless the user gave one.
- Show the message and wait. Do not run `git commit`.
