import pytest
from playwright.sync_api import Page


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
