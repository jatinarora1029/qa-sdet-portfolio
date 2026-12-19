---
name: write-test-cases
description: Turn a requirement, user story or API spec into structured test cases (positive, negative, boundary, edge). Use whenever the user asks to generate, write, create or list test cases or test ideas, or pastes a requirement, user story or endpoint and wants it tested, even if they don't say "test cases" exactly.
---

# write-test-cases

Requirement: $ARGUMENTS

## Input
A requirement, user story, or API endpoint description. If it is ambiguous, list your assumptions first, then continue.
If the input is a Jira key (like KAN-5), fetch the ticket with the Atlassian MCP and use its summary, description and acceptance criteria as the requirement. Save the output to stories/<KEY>-test-cases.md.

## Steps
1. Restate the requirement in one line.
2. List assumptions and open questions (anything the requirement does not say).
3. Produce test cases in four groups: Positive, Negative, Boundary, Edge/Security.
4. Mark each case with a priority: P1 (must run every build), P2, P3.

## Output format
A markdown table with exactly these columns, in this order:

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |

Use IDs like TC-001, TC-002. Put the group (Positive, Negative, Boundary, Edge/Security) as a bold row or heading above its rows, not as an extra column. Number the steps inside the Steps cell (1. 2. 3.) separated by `<br>`.

For API tests, "Steps" must name the method, path and payload, and "Expected" must name the status code and key body fields.

## Rules
- One behaviour per test case.
- Expected results must be checkable (a status code or field value, never "works correctly").
- Include at least: one invalid input type, one missing required field, one boundary value, one auth/permission case where relevant.
- Use only public or practice data. Never include Sabre or client data.
- Never duplicate a case. Before finishing, merge any two cases that check the same thing.
- Add a case for a required category only if it applies. Otherwise write "Not applicable: <reason>" in Coverage notes.
- Boundary cases must test at, just below, and just above a limit. Anything else goes in another group.
- Expected must have one outcome. If behaviour is unknown, put the case in an "Explore" group, not in a test group.
- Add an "Automate?" column (Yes/No + short reason), and end with "Risks not covered".
- Jira is read-only in this skill: fetch tickets, never create, comment or transition. Posting results is a separate step the user asks for.
