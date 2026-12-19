# qa-sdet-portfolio

API tests (`requests` + `pytest`) and UI tests (`pytest-playwright`) in Python, run in GitHub Actions. Built as part of an SDET upskilling plan.

## Run locally
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Watch the UI tests in a visible browser: `pytest tests/ui -v --headed --slowmo 1000`

## Structure
- `tests/` pytest API tests against a public practice API (JSONPlaceholder)
- `tests/ui/` Playwright UI tests against the Automation Practice page
- `stories/` user stories and their test cases; `bugs/` bug reports
- `.github/workflows/tests.yml` runs the tests on every push and PR
- `prompts.md` personal prompt library
- `CLAUDE.md` project memory for Claude Code
