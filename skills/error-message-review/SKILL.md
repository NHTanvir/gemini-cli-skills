---
name: error-message-review
description: Reviews error messages in code for clarity and usefulness. Use when the user asks to improve error handling text, user-facing messages, or exceptions. Do not change how errors are raised or handled.
---

# Error message review

A good error message says what failed, why, and what to do next.

## Steps

1. Find the error messages in the files you were pointed at: raised exceptions, returned errors and text shown to users.
2. For each, check three things: does it say **what** failed, does it include the **value or place** involved, and does it suggest the **next step**?
3. Flag messages that blame the user, use internal jargon, hide the cause, or are the same text for different failures.
4. Suggest a rewritten message for each flagged one, in the same language and tone as the project.
5. Report as a table: location, current text, problem, suggested text.

## Rules

- Never put secrets, tokens or personal data in a message.
- Change the wording only. Do not change which errors are raised or caught.
