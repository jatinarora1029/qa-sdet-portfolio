from pathlib import Path

import pytest
from playwright.sync_api import Page

UI_DIR = Path(__file__).parent


def pytest_collection_modifyitems(items):
    """Mark every test under tests/ui/ as practice_site, so a new UI file can't
    land in the core CI job (which has no browser) by forgetting the marker."""
    for item in items:
        if item.path.is_relative_to(UI_DIR):
            item.add_marker(pytest.mark.practice_site)


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Open Chromium maximized (only visible with --headed)."""
    return {**browser_type_launch_args, "args": ["--start-maximized"]}


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """no_viewport lets the page fill the maximized window."""
    return {**browser_context_args, "no_viewport": True}


@pytest.fixture
def practice_page(page: Page, practice_page_url: str) -> Page:
    """A fresh browser page already opened on the practice page."""
    page.goto(practice_page_url)
    return page
