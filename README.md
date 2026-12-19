# qa-sdet-portfolio

[![tests](https://github.com/jatinarora1029/qa-sdet-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/jatinarora1029/qa-sdet-portfolio/actions/workflows/tests.yml)

API tests (`requests` + `pytest`), UI tests (`pytest-playwright`) and a small read-only MCP server in Python, run in GitHub Actions. Built as part of an SDET upskilling plan, with Claude Code as a QA assistant under explicit guardrails.

## What this shows
- **Python test automation:** pytest + `requests` API tests against JSONPlaceholder; status code first, then body fields. Every test carries a TC-ID that traces back to a written test case in `stories/`.
- **Playwright UI tests:** role-based locators, web-first `expect(...)` assertions, no `time.sleep`.
- **AI-assisted QA with guardrails:** Claude Code project skills (`/write-test-cases`, `/review-test-code`, `/bug-report`) that follow rules written in `CLAUDE.md`.
- **A custom MCP server:** `airline_mcp/` serves made-up flight data read-only. Its tests show that writes are refused, including a `WITH ... DELETE` that gets past the SELECT-only check.
- **Bug-to-test tracking:** each bug has a report in `bugs/`, and its test asserts the correct behaviour with `xfail(strict=True)`, so CI flags the day the bug is fixed.

## AI workflow
```
Jira ticket / user story
  -> /write-test-cases     stories/*-test-cases.md (positive, negative, boundary, edge, explore)
  -> tests with TC-IDs     tests/, tests/ui/
  -> /review-test-code     review against .claude/skills/review-test-code/checklist.md
  -> CI                    GitHub Actions on every push and pull request
  -> /bug-report           bugs/BUG-xxx-*.md + an xfail test
```

### Guardrails
| Guardrail | What it does | Where |
|---|---|---|
| Project rules | Public practice sites only, no client data or secrets, ask before editing CI workflows | `CLAUDE.md` |
| Browser allow-list | The Playwright MCP browser can open only rahulshettyacademy.com | `.mcp.json` (`--allowed-origins`) |
| Token outside the repo | The GitHub MCP server is configured at local scope, so its token never enters git | `claude mcp add --scope local` |
| Read-only database | Read-only file mode, `PRAGMA query_only`, and a single-SELECT check; refusals raise `ToolError` | `airline_mcp/server.py`, proven by `tests/test_testdata_mcp_readonly.py` |
| Permission rules | Planned: a hook and rules that block Bash and Edit on `airline.db` | Not set up yet |

## Bugs found
| Bug | Jira | Test | Status |
|---|---|---|---|
| [BUG-001](bugs/BUG-001-empty-name-alert.md): Alert with an empty name shows "Hello , share..." | KAN-4 | TC-041, `test_alert_with_empty_name_shows_no_greeting` in [tests/ui/test_practice_controls.py](tests/ui/test_practice_controls.py) | Automated, `xfail(strict=True)` |
| [BUG-002](bugs/BUG-002-autocomplete-leading-space.md): Autocomplete returns 1 result for " ind" but 3 for "ind" | KAN-5 | TC-050 in [stories/US-201-test-cases.md](stories/US-201-test-cases.md) | Test case written, not automated yet |

## Run locally
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

- Watch the UI tests in a visible browser: `pytest tests/ui -v --headed --slowmo 1000`
- Skip the tests that hit the live practice site: `pytest -m "not practice_site" -v`

## Known risk: live third-party sites
The UI and footer-link tests run against rahulshettyacademy.com, which this repo does not control. If the site is slow or down, CI turns red even when the code is fine. These tests carry the `practice_site` marker and run in their own CI job (`practice-site`), so a site outage turns only that job red and cannot hide a real failure in the API or MCP tests (`core` job). Retries (`pytest-rerunfailures`) were left out on purpose: they can hide a test that is genuinely flaky. The API tests depend on JSONPlaceholder in the same way.

## Structure
- `tests/test_posts.py` API tests against JSONPlaceholder
- `tests/test_footer_links.py` footer link checks on the practice page (`requests`)
- `tests/ui/` Playwright UI tests against the Automation Practice page
- `tests/test_testdata_mcp_readonly.py` proves the airline-db MCP server refuses writes
- `airline_mcp/` read-only MCP server over made-up SQLite data (`python airline_mcp/create_db.py` builds `airline.db`)
- `stories/` user stories and their test cases; `bugs/` bug reports
- `.claude/skills/` project skills for Claude Code
- `.github/workflows/tests.yml` runs the tests on every push and pull request
- `prompts.md` personal prompt library
- `CLAUDE.md` project memory for Claude Code
