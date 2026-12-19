# Project: qa-sdet-portfolio

## Stack
Python 3.12, pytest, requests, pytest-playwright. Public practice targets only:
- API tests: https://jsonplaceholder.typicode.com
- UI tests: https://rahulshettyacademy.com/AutomationPractice/ (the footer tests also fetch this page with `requests`)

## Commands
- Install: `pip install -r requirements.txt`, then once `playwright install chromium`
- Run all tests: `pytest -v`
- UI tests, visible browser: `pytest tests/ui -v --headed --slowmo 1000`
- One test: `pytest tests/ui/test_practice_controls.py::test_radio_selecting_one_clears_the_others -v`
- Skip the live practice-site tests: `pytest -m "not practice_site" -v` (run only them: `-m practice_site`)

## Architecture
- Test cases are written first in `stories/*-test-cases.md` (US-201, KAN-5, airline-db, posts-api). Each test carries its TC-ID in a docstring or comment; copy the ID from the matching file. IDs are unique across all files: continue from the highest one in use.
- Tests that hit rahulshettyacademy.com carry the `practice_site` marker (registered in `pytest.ini`). Everything under `tests/ui/` gets it automatically from `tests/ui/conftest.py`; a test outside `tests/ui/` that hits the site needs `pytestmark = pytest.mark.practice_site`.
- `airline_mcp/` is a read-only MCP server over made-up SQLite data (`airline.db`, built by `create_db.py`, not in git). Refusals raise `ToolError`; `tests/test_testdata_mcp_readonly.py` checks the guard.
- Fixtures are split in two:
  - `tests/conftest.py`: URL constants, the `api` session, `practice_page_url`, and `footer_links`.
  - `tests/ui/conftest.py`: browser setup (maximized window) and the `practice_page` fixture.
  - Define each URL once, in `tests/conftest.py`.
- `footer_links` scrapes the live page between two HTML markers (`id="gf-BIG"` and `CREDITS START`). It breaks if the site changes them.
- The practice page's radio and checkbox labels point at ids that do not exist, so `get_by_label` does not work. UI tests scope by role `group` plus legend name, then use the input's `value` or `id`.
- Known bugs live in `bugs/BUG-xxx-*.md`. Their tests assert the correct behaviour and use `@pytest.mark.xfail(strict=True, reason="BUG-xxx: ...")`.
- Project skills are in `.claude/skills/` (`write-test-cases`, `review-test-code`, `bug-report`). The review checklist is `review-test-code/checklist.md`.

## Conventions
- Tests live in `tests/` (UI tests in `tests/ui/`), files named `test_<resource>.py`, functions `test_<behaviour>`.
- One assertion focus per test. API tests: status code first, then body fields.
- UI tests: no `time.sleep`; use web-first `expect(...)` assertions and role-based locators.
- Shared base URL and fixtures go in `conftest.py`.

## MCP servers
- `.mcp.json` (tracked by git) defines atlassian, playwright and airline-db. It holds no secrets.
- The `github` MCP server is configured at local scope (`claude mcp add --scope local ...`), so it is not in `.mcp.json` and the token never enters the repo.
- MCP servers load at session start, so restart the session after adding or changing one. Check with `claude mcp get github`.

## Do not
- Use any Sabre or client data, credentials or internal URLs in this repo.
- Commit `.env` or secrets.
- Edit `.github/workflows/` without asking.
- Point tests or Playwright MCP browsing at other sites: `.mcp.json` only allows `rahulshettyacademy.com` origins.

## Learning mode
The owner is learning. Explain changes briefly and review their code before rewriting it.
