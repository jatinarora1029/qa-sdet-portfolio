---
name: bug-report
description: Turn raw notes, a failing test output or a stack trace into a clean, reproducible bug report. Use when the user pastes rough bug notes or a failure and asks for a bug report or help improving one.
argument-hint: <notes, file path, or test case ID>
disable-model-invocation: true
allowed-tools: Read Grep
---

# bug-report

Bug to report: $ARGUMENTS
If this names a test case ID (for example TC-041), find it with Grep in stories/ and read the case, its Explore result and any Findings note.

## Input
Raw notes, a failing pytest output, a stack trace or a short description. Strip or ask about anything that looks like client data, credentials or internal URLs; never repeat them.

## Steps
1. Restate the problem in one line (what is wrong, where).
2. List what is missing for a reproducible report (environment, exact input, frequency) and ask for it, or mark it "Unknown".
3. Write numbered repro steps that someone else could follow cold.
4. Separate expected result from actual result.
5. Suggest severity (Critical/Major/Minor/Trivial) and priority, with a one-line reason.
6. If a stack trace or log is given, name the most likely cause and the line to check first, and label it a hypothesis. If neither is given, write "Suspected cause: not enough evidence (no log or stack trace)" and do not guess.

If information is missing, still draft the report: write "Unknown" in the gaps and list the open questions at the end. Do not stall waiting for answers.

## Severity vs priority
- **Severity** = impact on the system or user (Critical: data loss/outage; Major: core feature broken; Minor: workaround exists; Trivial: cosmetic).
- **Priority** = how soon to fix it (Highest/High/Medium/Low), a business call; suggest one but say it is a suggestion.

## Output format
**Title:** `<Component> - <what fails> when <condition>`
**Environment:** app/version, OS, tool versions
**Steps to reproduce:** numbered list
**Expected result:**
**Actual result:** include status code, error message or log excerpt
**Frequency:** always / intermittent (x of y runs)
**Severity / Priority:** with reason
**Evidence:** request/response, log, screenshot reference
**Notes / suspected cause:** clearly marked as hypothesis

## Example (practice API)
**Title:** `Posts API - GET /posts/9999 returns 404 when test expects 200`
**Environment:** jsonplaceholder.typicode.com, Python 3.12, pytest, requests
**Steps to reproduce:**
1. Send `GET https://jsonplaceholder.typicode.com/posts/9999`
2. Check the status code
**Expected result:** 200 with a post body
**Actual result:** 404, body `{}`
**Frequency:** always (3 of 3 runs)
**Severity / Priority:** Minor / Low (suggested) - ID 9999 does not exist; the test data is likely wrong, not the API
**Evidence:** pytest output for `test_get_post_by_id`
**Notes / suspected cause:** Hypothesis: the public API only has posts 1-100.

## Posting to Jira (optional)
Only when the user asks. Map Title to Summary, everything else to Description, Severity/Priority to Priority. Show the final text and get an explicit OK before calling `createJiraIssue`. Default project is `KAN` unless told otherwise.

## Rules
- Facts and guesses stay separate; never present a guess as confirmed.
- One bug per report. If the notes describe several, split them.
- Title must be specific enough to search for (no "Login not working").
- Use only public or practice data. Never include Sabre or client data.
- Pick severity strictly from the definitions in "Severity vs priority" and quote the definition that matches. Wording, spacing or layout problems with no functional impact are Trivial.
- Expected result must be one behaviour. If the spec is silent, state the recommended behaviour and add "(spec does not define this; recommended)".
- After saving, update the matching test case: set its Expected to the correct behaviour and add "Known bug: BUG-<n> (xfail)".
- Save each report as `bugs/BUG-<next number>-<short-slug>.md` (for example BUG-001-empty-name-alert.md). Check the bugs/ folder first for the next free number. Show me the file path at the end.