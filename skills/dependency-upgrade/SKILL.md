---
name: dependency-upgrade
description: Upgrades one dependency safely and fixes what breaks. Use when the user asks to bump, update or migrate a package to a newer version. Do not upgrade other packages unless the new version requires it.
---

# Dependency upgrade

Change one thing at a time so a failure has one cause.

## Steps

1. Find the current version and the target version. Note how the project installs dependencies and runs its tests.
2. Run the tests first and record the result, so you know what was already failing.
3. Read the release notes or changelog between the two versions. List the breaking changes that touch this project's code.
4. Update the version and install. Do not change other packages.
5. Run the build and tests. Fix each failure with the smallest change that follows the new API.
6. Report: old and new version, breaking changes found, files changed, tests before and after, and anything still deprecated.

## Rules

- If a major version changes behaviour in a way you cannot test, say so.
- Stop and ask before changing application behaviour to make an upgrade pass.
