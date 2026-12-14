---
name: changelog-entry
description: Writes changelog entries for users from merged changes. Use when preparing a release, updating a changelog, or turning commits and pull requests into release notes. Do not bump versions or create tags.
---

# Changelog entry

Write what changed for the people who use the software.

## Steps

1. Read the existing changelog and copy its format and headings exactly.
2. List the changes since the last release with `git log` between the last tag and the current commit.
3. Group them as Added, Changed, Fixed and Removed.
4. Rewrite each as one plain sentence about the effect for the user. Say "Fixed a crash when saving an empty file", not "Fix NPE in saver".
5. Leave out internal work such as refactors, tests and build changes.
6. Put anything that breaks existing behaviour first, in its own clearly marked entry.

## Rules

- Do not put issue or pull request numbers in entries.
- Do not change version numbers or create tags. Edit the changelog text only.
