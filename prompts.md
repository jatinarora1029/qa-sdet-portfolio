# Prompt library

Add prompts that worked. Format: purpose, prompt, notes.

## Test cases from a story
Prompt: "You are a senior QA. From this user story, list positive, negative and edge-case tests as a table: ID, scenario, steps, expected result. Story: ..."
Notes: Grew into the `/write-test-cases` skill. The skill version works better because it fixes the columns, adds Boundary and Explore groups, requires checkable Expected results and ends with "Risks not covered".

## Review my pytest file
Prompt: "Review this pytest file for readability, missing cases and flaky risks. Don't rewrite it; list issues by priority."
Notes: Grew into the `/review-test-code` skill with `checklist.md`. "Don't rewrite it" matters: the review teaches the principle instead of dumping code.

## Quiz me
Prompt: "Quiz me on Python dictionaries, one question at a time, and wait for my answer."
Notes:

## Turn a guard into a CI test
Prompt: "Add tests/test_testdata_mcp_readonly.py: call run_query("DELETE FROM bookings") and assert it's refused. Call run_query("WITH x AS (SELECT 1) DELETE FROM bookings") and assert it's refused. Assert that the bookings row count is the same before and after."
Notes: Naming the exact attack (the WITH ... DELETE that gets past the SELECT check) gave a test that proves the real lock, not just the regex. Claude built the test database in tmp_path so a broken guard cannot damage real data.

## Test cases from a requirement sentence
Prompt: "/write-test-cases The airline-db MCP server must refuse all writes and only allow single SELECT queries"
Notes: Claude ran every candidate query first, so each Expected result is observed, not guessed. Cases with no agreed outcome went to Explore.

## Apply a review
Prompt: Paste the review (High / Medium / Low) and add "fix all".
Notes: Works when each item says what to change and why. Claude still checks the claims first (for example, where the GitHub MCP server is configured) and asks before editing `.github/workflows/`.

## Short follow-ups
Prompt: "check", "fix", "push"
Notes: Fine right after a clear step (a review, a commit). "check" ran `/review-test-code` on the file just written. Too vague at the start of a task.
