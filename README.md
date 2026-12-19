# qa-sdet-portfolio

API test suite in Python (`requests` + `pytest`), run in GitHub Actions. Built as part of an SDET upskilling plan.

## Run locally
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

## Structure
- `tests/` pytest API tests against a public practice API (JSONPlaceholder)
- `.github/workflows/tests.yml` runs the tests on every push and PR
- `prompts.md` personal prompt library
- `CLAUDE.md` project memory for Claude Code
