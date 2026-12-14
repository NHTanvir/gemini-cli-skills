---
name: pr-description
description: Drafts a pull request title and description from the branch's changes. Use when the user asks for a PR description, a pull request summary, or help explaining a branch to reviewers. Do not open or merge the pull request.
---

# Pull request description

Describe the branch as a reviewer would want to read it.

## Steps

1. Find the base branch, then read the commits and the diff between it and the current branch.
2. Read the changed files where the diff alone is unclear.
3. Write a short title in the imperative mood.
4. Write these sections: **What changed**, **Why**, **How it was tested**, **Review first** (the riskiest files or decisions) and **Follow-ups**.
5. Keep each section short. Use bullets for lists of changes.

## Rules

- Only say tests were run if you saw them run. Otherwise write what the author should run.
- List known risks and rough edges plainly. Do not oversell.
- Do not push, open or merge anything. Return the text for the user to paste.
