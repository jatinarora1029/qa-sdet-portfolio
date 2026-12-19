# US-201 Test Cases: Automation practice page controls

**Requirement:** The Automation Practice page (https://rahulshettyacademy.com/AutomationPractice/) must provide twelve working web controls that can be tested and automated reliably.

## Assumptions and open questions
- Public practice site only. UI cases need a browser tool (Selenium or Playwright). Only TC-031 and TC-039 can run with `requests`, which is all the repo has today.
- Prices and amounts are read from the page at run time. The only fixed value is the stated total of 296.
- Alert wording, checked on the live page: "Hello <name>, share this practice page and share your knowledge".
- Open questions Q1 to Q4 were answered by an Explore run on 19 Dec 2026. See "Explore run results".

## Positive

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-001 | Radios: none selected on load | Page freshly loaded | 1. Open the page<br>2. Read the state of Radio1, Radio2, Radio3 | 3 radios exist. 0 are selected. | P1 | Yes: stable, quick |
| TC-002 | Radio: selecting one clears the others | Page loaded | 1. Click Radio1<br>2. Click Radio2 | Radio2 is selected. Radio1 and Radio3 are not. | P1 | Yes: core behaviour |
| TC-003 | Autocomplete: partial text lists matches | Page loaded | 1. Type "ind" in the suggestion box | A list appears. Every entry contains "ind" (case-insensitive). "India" is in it. | P1 | Yes: needs explicit wait |
| TC-004 | Autocomplete: selecting fills the full name | List from TC-003 showing | 1. Click "India" | The box value is "India". | P1 | Yes |
| TC-005 | Dropdown: default value | Page loaded | 1. Read the selected value | Selected value is "Select". | P2 | Yes |
| TC-006 | Dropdown: option list | Page loaded | 1. Read all options | Options are Option1, Option2, Option3. | P2 | Yes |
| TC-007 | Dropdown: selection persists | Page loaded | 1. Choose Option2<br>2. Click elsewhere on the page | The dropdown shows Option2. | P2 | Yes |
| TC-008 | Checkboxes: all unchecked on load | Page loaded | 1. Read the 3 checkboxes (Option1-3) | 3 checkboxes exist. 0 are checked. | P1 | Yes |
| TC-009 | Checkboxes: several can be checked together | Page loaded | 1. Check Option1<br>2. Check Option3 | Option1 and Option3 are checked. Option2 is not. | P1 | Yes |
| TC-010 | Checkbox: clicking a checked box unchecks it | Option1 is checked | 1. Click Option1 | Option1 is unchecked. | P1 | Yes |
| TC-011 | Open Window opens a new window | Page loaded | 1. Click "Open Window" | Window handle count is 2. | P2 | Yes: handle-count check |
| TC-012 | Open Tab opens a new tab | Page loaded | 1. Click "Open Tab" | Window handle count is 2. | P2 | Yes |
| TC-013 | Original page unchanged after opening a tab | Name box holds "Jatin" | 1. Click "Open Tab"<br>2. Switch back to the original page | URL is unchanged. Name box still holds "Jatin". | P2 | Yes |
| TC-014 | Alert text contains the entered name | Page loaded | 1. Type "Jatin" in the name box<br>2. Click Alert<br>3. Read the alert text | An alert is shown. Its text contains "Jatin". | P1 | Yes |
| TC-015 | Confirm: OK closes the dialog | Page loaded | 1. Click Confirm<br>2. Accept the dialog | The dialog closes. | P2 | Yes |
| TC-016 | Confirm: Cancel closes the dialog | Page loaded | 1. Click Confirm<br>2. Dismiss the dialog | The dialog closes. | P2 | Yes |
| TC-017 | Course table: column headers | Page loaded | 1. Read the course table headers | Headers are Instructor, Course, Price, in that order. | P2 | Yes |
| TC-018 | Course table: row count | Page loaded | 1. Count the data rows | Count is 10. | P2 | Yes |
| TC-019 | Course table: prices are numeric | Page loaded | 1. Read every Price value | Every value parses as a number. | P2 | Yes |
| TC-020 | Course table: exactly one free course | Page loaded | 1. Read every Price value | Exactly one price equals 0. | P3 | Yes |
| TC-021 | Hide hides the text box | Page loaded | 1. Click Hide | The text box is not visible. | P2 | Yes |
| TC-022 | Show restores the box with its text | Page loaded | 1. Type "abc" in the box<br>2. Click Hide<br>3. Click Show | The box is visible. Its value is "abc". | P2 | Yes |
| TC-023 | Fixed-header table: column headers | Page loaded | 1. Read the headers | Headers are Name, Position, City, Amount, in that order. | P2 | Yes |
| TC-024 | Fixed-header table: row count | Page loaded | 1. Count the data rows | Count is 9. | P2 | Yes |
| TC-025 | Fixed-header table: header stays fixed on scroll | Page loaded | 1. Note the header's top position<br>2. Scroll the table body to the bottom<br>3. Read the header's top position again | Header is visible. Its top position is unchanged. | P3 | No: low value, layout-dependent |
| TC-026 | Total equals the sum of the Amount column | Page loaded | 1. Sum all 9 Amount values<br>2. Read the "Total Amount Collected" text | Sum is 296. Text is "Total Amount Collected: 296". | P1 | Yes: catches data drift |
| TC-027 | Hover shows Top and Reload | Page loaded | 1. Hover over "Mouse Hover" | "Top" and "Reload" are both visible. | P2 | Yes |
| TC-028 | Top scrolls to the top | Page scrolled down. Hover menu open. | 1. Click Top | scrollY is 0. | P2 | Yes |
| TC-029 | Reload reloads the page | A checkbox is checked. Hover menu open. | 1. Click Reload | The page reloads. The checkbox is unchecked. | P2 | Yes |
| TC-030 | iFrame content loads | Page loaded | 1. Switch into the iframe | The frame has at least 1 link. | P2 | Yes: tag as flaky and run separately, because the frame content comes from an external site |
| TC-031 | Footer links return a page | Page loaded | 1. Collect all footer link URLs except "Broken Link"<br>2. Send GET to each | Every status is below 400. | P2 | Yes: `requests`, fits the repo now |
| TC-032 | Autocomplete: select a suggestion with the keyboard | Page loaded | 1. Type "ind" in the suggestion box<br>2. Press Arrow Down<br>3. Press Enter | The box value is "British Indian Ocean Territory" (the first suggestion). | P2 | Yes: covers keyboard users |
| TC-033 | iFrame: switch back to the main page | TC-030 done (inside the frame) | 1. Switch back to the main page<br>2. Click Radio1 | Radio1 is selected. | P2 | Yes: common automation bug |
| TC-034 | Dropdown: each option can be selected | Page loaded | 1. Choose Option1, then Option2, then Option3 (one parametrized test) | After each choice, the selected value equals that option. | P2 | Yes: parametrize over the 3 options |
| TC-035 | iFrame: link opens inside the frame | TC-030 done | 1. Click the "Courses" link inside the frame | The frame shows the "Browse products" page. The main page URL is unchanged. No new tab or window opens. | P3 | Yes: tag as flaky (external site) |
| TC-036 | Autocomplete is case-insensitive | Page loaded | 1. Type "IND" | The list is the same as for "ind": British Indian Ocean Territory, India, Indonesia. | P3 | Yes |
| TC-037 | Name box is cleared after Alert | Page loaded | 1. Type "Jatin" in the name box<br>2. Click Alert<br>3. Accept the alert<br>4. Read the name box | The name box is empty. | P3 | Yes |

## Negative

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-038 | Autocomplete: no match gives no suggestions | Page loaded | 1. Type "zzzzq" in the suggestion box | The suggestion list has 0 entries. | P1 | Yes |
| TC-039 | "Broken Link" is detected as broken | Page loaded | 1. Read the "Broken Link" href<br>2. Send GET to it | Status is 400 or higher. | P1 | Yes: `requests`, fits the repo now |
| TC-040 | Autocomplete: special characters give no suggestions | Page loaded | 1. Type `%'";` in the suggestion box | The suggestion list has 0 entries. | P3 | Yes |
| TC-041 | Alert with an empty name asks for a name (Q1) | Page loaded. Name box empty. | 1. Click Alert<br>2. Read the result | A validation message asks for a name, and no greeting alert is shown. (The spec does not define this; recommended behaviour.) **Known bug: BUG-001 (xfail).** Today it shows "Hello , share this practice page and share your knowledge". | P2 | Yes: `xfail(strict=True)` linked to BUG-001. Automated part: no greeting alert only. The validation message is not asserted until the spec says where it appears (open question in BUG-001). |
| TC-042 | Typing into a hidden box is refused (Q3) | Text box hidden via Hide | 1. Check the box's CSS display<br>2. Try to type "x" with the automation tool | display is "none". Selenium raises ElementNotInteractableException. Playwright `fill()` times out waiting for the box to be visible. The value is unchanged. | P2 | Yes: framework sanity check |

## Boundary

The Explore run found one real limit: suggestions start at 2 characters. The name box has no maximum length (no `maxlength` attribute), so it has no boundary cases.

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-043 | Autocomplete: 1 character (below the limit) | Page loaded | 1. Type "i"<br>2. Wait 1.5 s | The suggestion list has 0 entries. | P2 | Yes |
| TC-044 | Autocomplete: 2 characters (at the limit) | Page loaded | 1. Type "in"<br>2. Wait 1.5 s | A list appears. Every entry contains "in" anywhere in the name (36 entries on 19 Dec 2026, e.g. Argentina, India). | P2 | Yes: assert "contains", not the count |
| TC-045 | Autocomplete: 3 characters (above the limit) | Page loaded | 1. Type "ind"<br>2. Wait 1.5 s | The list is exactly: British Indian Ocean Territory, India, Indonesia. | P2 | Yes |

## Edge/Security

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-046 | Alert shows HTML as plain text | Page loaded | 1. Type `<b>x</b>` in the name box<br>2. Click Alert<br>3. Read the alert text | The alert text contains the literal `<b>x</b>`. | P2 | Yes |
| TC-047 | Script tag in the name is not executed | Page loaded | 1. Type `<script>alert(1)</script>` in the name box<br>2. Click Alert<br>3. Accept the dialog | Exactly 1 dialog appears. | P2 | Yes |
| TC-048 | Radio: clicking the selected radio keeps it selected | Radio1 is selected | 1. Click Radio1 | Radio1 is selected. | P3 | Yes |
| TC-049 | Hide twice keeps the box hidden | Page loaded | 1. Click Hide<br>2. Click Hide | The text box is not visible. | P3 | Yes |
| TC-050 | Autocomplete: leading space is ignored | Page loaded | 1. Type " ind" (leading space) | The list is the same as for "ind": British Indian Ocean Territory, India, Indonesia. **Known bug: BUG-002 (xfail).** Today it shows only 1 entry. | P3 | Yes: `xfail(strict=True)` linked to BUG-002 |
| TC-051 | Name box: 200-character name | Page loaded | 1. Type a 200-character name<br>2. Click Alert | The alert text contains all 200 characters. Nothing is cut off. | P3 | Yes |
| TC-052 | Autocomplete: trailing space is ignored | Page loaded | 1. Type "ind " (trailing space) | The list is the same as for "ind": British Indian Ocean Territory, India, Indonesia. **Known bug: BUG-002 (xfail).** Today it shows 0 entries. | P3 | Yes: `xfail(strict=True)` linked to BUG-002 |

Auth/permission: Not applicable. The page has no login or roles.

## Explore run results (19 Dec 2026, Chrome)
All Explore cases were run once on the live page and moved into test groups with real expected results.

| Case | Observed | Now in |
|---|---|---|
| TC-035 | The link opens inside the frame. No new tab. | Positive |
| TC-036 | Case-insensitive | Positive |
| TC-041 | "Hello , share this practice page and share your knowledge" | Negative |
| TC-042 | The hidden box has display: none | Negative |
| TC-043 | Suggestions start at 2 characters | Boundary (with TC-044, TC-045) |
| TC-050 | The leading space is kept, so only 1 match | Edge/Security |
| TC-051 | No max length. The alert shows all 200 characters. | Edge/Security |
| TC-052 | A trailing space gives 0 entries (re-check, 19 Dec 2026) | Edge/Security |
| Removed case (total after a change) | Amount cells cannot be edited in the UI | Removed: not testable through the UI. TC-026 still checks the total against the column sum. |

New behaviour found: the name box is cleared after Alert (TC-037).

## Findings
Tests for known bugs expect the correct behaviour and are marked `xfail(strict=True)` with the bug ID. When a bug is fixed, the test passes unexpectedly and fails the run, which is the reminder to remove the marker.

1. **BUG-001: Alert with an empty name has no validation** (TC-041). Report: `bugs/BUG-001-empty-name-alert.md`. It shows "Hello , share..." with a stray space before the comma. Expected: either ask for a name, or use a sensible default.
2. **BUG-002: Autocomplete does not trim a leading space** (TC-050). Report: `bugs/BUG-002-autocomplete-leading-space.md`. " ind" returns 1 result, but "ind" returns 3. Expected: the same results, since users often paste text with spaces.

## Coverage notes
- Invalid input type: TC-040, TC-046, TC-047.
- Missing required field: TC-041.
- Boundary: autocomplete minimum length (TC-043, TC-044, TC-045). The name box has no limit.
- Auth/permission: not applicable (see above).
- Merged from the first draft: row-count cases that were repeated in two groups, the total checks, the "free course" checks, the Reload-resets-state case, the tab-keeps-values case and the footer-link auth case. The "all three checked" case was removed because TC-009 already covers multiple checked boxes.
- Review fixes: the iframe link case was rewritten with one outcome after the Explore run. The iframe-load case is tagged flaky instead of "depends on external site". Added TC-032 (keyboard selection in autocomplete), TC-033 (switch back out of the iframe) and TC-034 (each dropdown option).

## Risks not covered
- Other browsers and mobile screen sizes. These cases assume one desktop browser.
- Accessibility: keyboard use, focus order, screen readers.
- Pop-up blockers. They can stop Open Window and Open Tab, so results may differ per browser setting.
- Whether "Open Window" really opens a separate window rather than a tab. The handle count cannot tell them apart.
- External dependencies. The iframe content and the footer link targets belong to other sites and can change or go down, which makes TC-030, TC-031, TC-033 and TC-035 flaky.
- Live-page drift. This is a public site that can change its text, rows or amounts without notice. TC-026 is the early warning.
- Autocomplete speed and the exact country list. Only that matches contain the typed text is checked.
- Exact confirm wording. Only the alert wording was checked.
- Security testing beyond reflected input in the name box.
