---
name: review-test-code
description: Review pytest/requests test code against this repo's conventions and report issues by priority without rewriting it. Use when the user asks to review, check or critique their test files.
argument-hint: <file or folder, default tests/>
allowed-tools: Read Grep Glob
---

# review-test-code

## Input
A test file or folder (default: `tests/`). Read `CLAUDE.md` first for the current conventions.

## Checks
Read `checklist.md` in this skill's folder and apply every section that fits the file under review. Skip sections that don't apply and say which ones you skipped.

## Output format
Group findings as **High / Medium / Low**. For each: `file:line` - issue - why it matters - suggested fix in one or two lines. End with "What is good" (2-3 items) and one suggested next step.

## Rules
- This is a learning repo: review and explain first; do not rewrite or edit the files unless asked.
- Cite exact lines. Do not invent issues; if a check passes, say so.
- Prefer teaching the principle over dumping replacement code.
