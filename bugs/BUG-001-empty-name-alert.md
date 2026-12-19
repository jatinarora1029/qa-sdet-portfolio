# BUG-001: Automation Practice - Alert shows "Hello , share..." when the name box is empty

**Title:** `Automation Practice - Alert shows "Hello , share..." with a stray space when the name box is empty`

**Environment:** https://rahulshettyacademy.com/AutomationPractice/ (public practice site), Chrome (version Unknown), Windows 11, run on 19 Dec 2026

**Steps to reproduce:**
1. Open https://rahulshettyacademy.com/AutomationPractice/ in Chrome.
2. Leave the name box empty.
3. Click the "Alert" button.
4. Read the text of the alert that appears.

**Expected result:** A validation message asks the user to enter a name, and no greeting alert is shown. (The spec does not define this; recommended.)

**Actual result:** The alert text is exactly `Hello , share this practice page and share your knowledge`. There is a space before the comma, and no validation message appears.

**Frequency:** Seen in 2 of 2 runs (Explore run, then a re-check on 19 Dec 2026 in Chrome). Same browser both times; other browsers Unknown.

**Jira:** KAN-4

**Severity / Priority:** Trivial / Low (suggested). Matches "Trivial: cosmetic": the alert still works and no data is lost; only the wording is wrong. Priority is a business call; this is a suggestion.

**Evidence:** Explore run notes in `stories/US-201-test-cases.md` (TC-041, Findings #1). No screenshot saved yet.

**Notes / suspected cause:** Not enough evidence (no log or stack trace).

**Linked test:** TC-041 in `stories/US-201-test-cases.md`, marked `xfail(strict=True)` until this is fixed.

**Open questions:**
- Chrome version used in the run is Unknown.
- Was the behaviour confirmed in other browsers? Unknown.
- Where should the validation message appear (alert or inline)? Needs a product decision. Until then, TC-041 asserts only "no greeting alert"; add a validation-message assertion once the spec says where it goes.
- Is the empty-name alert intended on a practice page? Resolved: TC-041 now expects the correct behaviour and is marked xfail with this bug ID.
