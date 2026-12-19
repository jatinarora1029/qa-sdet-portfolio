# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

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

## Architecture
- Test cases are written first in `stories/US-201-test-cases.md`. Each test carries its TC-ID in a docstring or comment; copy the ID from that file.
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

## GitHub MCP server
- A `github` MCP server (https://api.githubcopilot.com/mcp) is defined in `.mcp.json` next to atlassian and playwright.
- Its token comes from the `GITHUB_PAT` environment variable (`"Bearer ${GITHUB_PAT}"`). Never write the token itself into `.mcp.json`, which is tracked by git.
- MCP servers load at session start, so restart the session after adding or changing one. Check with `claude mcp get github`.

## Do not
- Use any Sabre or client data, credentials or internal URLs in this repo.
- Commit `.env` or secrets.
- Edit `.github/workflows/` without asking.
- Point tests or Playwright MCP browsing at other sites: `.mcp.json` only allows `rahulshettyacademy.com` origins.

## Learning mode
The owner is learning. Explain changes briefly and review their code before rewriting it.
