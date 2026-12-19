# KAN-5 Test Cases: Autocomplete leading-space bug

**Requirement (one line):** On the Automation Practice page, the suggestion box must return the same list for " ind" (leading space) as for "ind": British Indian Ocean Territory, India, Indonesia. Source: KAN-5 (local report BUG-002).

## Assumptions and open questions
- KAN-5 is a bug ticket, not a story. The "requirement" is its Expected result, which the ticket itself marks as recommended behaviour. The spec does not define it.
- Public practice site only. All cases are UI cases (Playwright).
- Already covered in `stories/US-201-test-cases.md`, so **not repeated here**:
  - TC-050: leading space " ind" (the ticket's exact repro, xfail, BUG-002)
  - TC-052: trailing space "ind " (xfail, BUG-002)
  - TC-043, TC-044, TC-045: the 2-character minimum
  - TC-045: the plain "ind" baseline of 3 entries
- IDs continue from TC-052 so they do not collide with US-201 when copied into test docstrings.
- Explore run on 19 Dec 2026 (Chrome): TC-056 to TC-059 were run on the live page and moved into test groups. TC-060 needs Firefox or WebKit, so it stays in Explore.

## Positive

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-053 | Autocomplete: a space inside a country name still matches | Page loaded | 1. Type "united s" in the suggestion box<br>2. Wait 1.5 s | At least 1 entry appears. Every entry contains "united s" (case-insensitive). | P2 | Yes: shows that spaces are not rejected everywhere, which narrows the BUG-002 cause |

| TC-059 | Pasting " ind" behaves the same as typing it | Page loaded | 1. Paste " ind" (leading space) into the suggestion box<br>2. Wait 1.5 s | The list has exactly 1 entry: "British Indian Ocean Territory", the same as typing (TC-050). Paste and typing go through the same search. | P3 | Yes: use `fill()` or `insert_text()`, which trigger an input event like a paste |
## Negative
Not applicable: KAN-5 describes no error handling or rejected input.

## Boundary
The Explore run showed that a space counts toward the 2-character minimum (TC-043 to TC-045 cover the minimum itself).

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-056 | Whitespace-only input "  " (2 spaces) | Page loaded | 1. Type 2 spaces<br>2. Wait 1.5 s | The suggestion list has 0 entries. | P3 | Yes |
| TC-057 | Leading space plus 1 letter " i" reaches the minimum | Page loaded | 1. Type " i"<br>2. Wait 1.5 s | A list appears (20 entries on 19 Dec 2026). Every entry contains " i" (case-insensitive), for example "Bouvet Island". Compare: "i" alone gives 0 (TC-043). | P3 | Yes: assert "contains", not the count |

## Edge/Security

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-054 | Autocomplete: several leading spaces are ignored | Page loaded | 1. Type "   ind" (3 leading spaces)<br>2. Wait 1.5 s | The list is the same as for "ind": British Indian Ocean Territory, India, Indonesia. **Known bug: BUG-002 / KAN-5 (xfail).** | P3 | Yes: `xfail(strict=True)`. Parametrize with TC-050 instead of writing a second test, since the cause is the same. |
| TC-058 | Tab character before text ("\tind") is ignored | Page loaded | 1. Paste a tab character, then "ind"<br>2. Wait 1.5 s | The list is the same as for "ind": British Indian Ocean Territory, India, Indonesia. **Known bug: BUG-002 / KAN-5 (xfail).** Today it shows 0 entries, which is worse than a leading space (1 entry). | P3 | Yes: `xfail(strict=True)`; parametrize with TC-050 and TC-054 |

## Explore (expected result unknown, run once and move into a group)

| Test Case ID | Title | Precondition | Steps | What to record | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-060 | Same bug in another browser | Page loaded in Firefox or WebKit | 1. Type " ind" | The list. The ticket lists other browsers as "Unknown". | P3 | No: cross-browser runs are not set up in this repo yet |

## Explore run results (19 Dec 2026, Chrome)

| Case | Observed | Now in |
|---|---|---|
| TC-056 | "  " gives 0 entries | Boundary |
| TC-057 | " i" gives 20 entries, all containing " i". A space counts toward the 2-character minimum. | Boundary |
| TC-058 | "\tind" gives 0 entries. Tabs are not trimmed either. | Edge/Security (xfail, BUG-002) |
| TC-059 | Pasted " ind" gives 1 entry, the same as typing | Positive |

Pasting was simulated by inserting the text into the box, which triggers the same input event as a real paste.

## Coverage notes
- Invalid input type: TC-054, TC-056, TC-058 (whitespace variants).
- The ticket wording "India is hidden" is covered by TC-050's full-list check, so no separate case is needed.
- Missing required field: Not applicable: the suggestion box is optional input and nothing is submitted.
- Boundary: TC-056 and TC-057 (whitespace and the 2-character minimum).
- Auth/permission: Not applicable: the page has no login or roles.
- Merged or dropped: the ticket's own repro and the trailing-space observation are TC-050 and TC-052. They were not copied here.
- The ticket says the trailing-space case may need a separate report. TC-052 already links to BUG-002. If a separate bug is raised, update TC-052.

## Risks not covered
- The root cause is unknown (the ticket says "not enough evidence"). The cases check the symptoms only, so a fix could change a neighbouring behaviour that no case here watches.
- The expected result is "recommended", not specified. If the product owner decides spaces should not be ignored, TC-050, TC-052 and TC-054 become wrong, not just failing.
- Only Chrome on Windows was observed. TC-060 is a placeholder for that gap.
- BUG-002 should mention tabs too (TC-058): any leading whitespace breaks the search, not only a space.
- The exact country list can change on the live page. The cases that compare whole lists will fail if a country is added or renamed.
- The page is a public site that we do not control, so a fix may land without notice. `strict=True` on the xfail cases is what makes that visible.
