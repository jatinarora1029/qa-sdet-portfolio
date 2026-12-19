import pytest
import requests

pytestmark = pytest.mark.practice_site

BROKEN_LINK_TEXT = "Broken Link"


def test_footer_links_return_a_page(footer_links):
    # TC-031: every footer link except "Broken Link" must answer with status < 400
    statuses = {
        text: requests.get(href, timeout=10).status_code
        for text, href in footer_links.items()
        if text != BROKEN_LINK_TEXT
    }
    assert statuses, "no footer links found"
    failed = {text: code for text, code in statuses.items() if code >= 400}
    assert not failed, f"footer links with status >= 400: {failed}"


def test_broken_link_returns_error_status(footer_links):
    # TC-039: the "Broken Link" footer link is expected to fail (status >= 400)
    assert BROKEN_LINK_TEXT in footer_links
    resp = requests.get(footer_links[BROKEN_LINK_TEXT], timeout=10)
    assert resp.status_code >= 400
