---
name: test-triage
description: Works out why tests fail and sorts the failures into real bugs, broken tests, flaky tests and environment problems. Use when a test run or CI job is red and the user wants to know what to fix first. Do not edit code until the user chooses a fix.
---

# Test triage

Group failures by cause before fixing any of them.

## Steps

1. Read the full test output. Find the first failure in each file; later ones are often caused by it.
2. Re-run one failing test on its own. If it passes alone but fails in the suite, suspect shared state or ordering.
3. Re-run a failing test several times. If it changes result, mark it flaky and look for time, randomness, network or ordering.
4. For each failure decide: **code bug**, **test is wrong or outdated**, **flaky**, or **environment** (missing dependency, wrong version, missing config).
5. Report a table of failures with the group, the evidence and the smallest next step. Put the failures that block others first.

## Rules

- Never skip, delete or loosen a test just to get a green run.
- Say what you could not determine and what you would check next.
