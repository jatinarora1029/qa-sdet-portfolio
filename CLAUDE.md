# Project: qa-sdet-portfolio

## Stack
Python 3.12, pytest, requests. Target API: https://jsonplaceholder.typicode.com (public practice API only).

## Commands
- Install: `pip install -r requirements.txt`
- Run all tests: `pytest -v`

## Conventions
- Tests live in `tests/`, files named `test_<resource>.py`, functions `test_<behaviour>`.
- One assertion focus per test; assert status code, then body fields.
- Shared base URL and fixtures go in `tests/conftest.py`.

## Do not
- Use any Sabre or client data, credentials or internal URLs in this repo.
- Commit `.env` or secrets.
- Edit `.github/workflows/` without asking.

## Learning mode
The owner is learning. Explain changes briefly and review their code before rewriting it.
