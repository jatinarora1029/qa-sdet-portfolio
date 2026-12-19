# BUG-002: Automation Practice - Autocomplete returns 1 result for " ind" but 3 for "ind"

**Title:** `Automation Practice - Autocomplete returns fewer results when input has a leading space`

**Environment:** https://rahulshettyacademy.com/AutomationPractice/ (public practice site), Chrome (version Unknown), Windows 11, run on 19 Dec 2026

**Steps to reproduce:**
1. Open https://rahulshettyacademy.com/AutomationPractice/ in Chrome.
2. Click the autocomplete suggestion box.
3. Type `ind` (no space). Note the list: 3 entries (British Indian Ocean Territory, India, Indonesia).
4. Clear the box.
5. Type ` ind` (one leading space, then `ind`).
6. Note the list.

**Expected result:** The list is the same as for `ind`: British Indian Ocean Territory, India, Indonesia. The leading space is ignored. (The spec does not define this; recommended.)

**Actual result:** The list for ` ind` has only 1 entry: British Indian Ocean Territory.

**Related observation (not the reported bug):** `ind ` (trailing space) gives 0 entries. Likely the same whitespace handling, but that is a guess. Consider a separate report if it is fixed separately.

**Frequency:** Seen in 2 of 2 runs (Explore run, then a re-check on 19 Dec 2026 in Chrome). Same browser both times.

**Jira:** KAN-5

**Severity / Priority:** Minor / Medium (suggested). Matches "Minor: workaround exists": the user can delete the space and get the full list. It is not Trivial because the results are wrong, not just the wording. Priority is a business call; this is a suggestion. Pasted text often has a leading space, so it is likely to be hit.

**Evidence:** Explore run notes in `stories/US-201-test-cases.md` (TC-050, Findings #2). No screenshot saved yet.

**Notes / suspected cause:** Not enough evidence (no log or stack trace).

**Linked test:** TC-050 in `stories/US-201-test-cases.md`. Not automated yet; when it is, mark it `xfail(strict=True)` until this is fixed.

**Open questions:**
- Chrome version used in the run is Unknown.
- Trailing space (`ind `): tested, 0 entries (see Related observation).
- Other browsers: Unknown.
