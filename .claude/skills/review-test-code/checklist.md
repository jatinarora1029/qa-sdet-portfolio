# Review checklist

Apply every section that fits the file under review. Skip the rest and say which you skipped.

## 1. Conventions
Files `test_<resource>.py`, functions `test_<behaviour>`, shared base URL and fixtures in `tests/conftest.py`.

## 2. Assertion focus
One focus per test; status code asserted first, then body fields.

## 3. Coverage gaps
Missing negative, boundary, invalid-type and missing-field cases; only happy path covered.

## 4. Assertion strength
Status-only checks, vague checks, no type checks, hardcoded values that may change.

## 5. Flaky risks
Missing timeouts, order dependence, shared mutable state, reliance on live data that can change.

## 6. Maintainability
Duplicated tests that could be `parametrize`, fragile imports, magic values, unclear names.

## 7. Safety
No secrets, tokens, Sabre or client data, or internal URLs.

## 8. UI tests (Playwright/Selenium)
- No `time.sleep()`; use auto-waiting locators or explicit waits.
- Locators by role, label or test id; no long XPath or index-based CSS.
- Web-first assertions (`expect(locator).to_have_text(...)`), not reading text then `assert`.
- Each test starts from a clean page; no dependence on another test's state.
- Dialogs handled with `page.on("dialog")` set up BEFORE the click.

## 9. Known bugs
- A test for a known bug uses `@pytest.mark.xfail(reason="BUG-xxx: ...", strict=True)`.
- The reason names a bug file that exists in `bugs/`.
- No test asserts known-wrong behaviour as "expected".
