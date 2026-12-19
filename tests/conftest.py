import pytest
import requests
from html.parser import HTMLParser

BASE_URL = "https://jsonplaceholder.typicode.com"
PRACTICE_PAGE_URL = "https://rahulshettyacademy.com/AutomationPractice/"


@pytest.fixture(scope="session")
def api():
    session = requests.Session()
    session.base_url = BASE_URL
    session.request_timeout = 10
    return session


@pytest.fixture(scope="session")
def practice_page_url():
    return PRACTICE_PAGE_URL


def get(api, path):
    return api.get(api.base_url + path, timeout=api.request_timeout)


class _LinkParser(HTMLParser):
    """Collects (text, href) for every <a> tag it is fed."""

    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._text = ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = ""

    def handle_data(self, data):
        if self._href is not None:
            self._text += data

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append((self._text.strip(), self._href))
            self._href = None


@pytest.fixture(scope="session")
def footer_links():
    """Footer links of the practice page as {link text: href}.

    Only real http(s) links are kept; '#' placeholders are skipped.
    """
    html = requests.get(PRACTICE_PAGE_URL, timeout=10).text
    start = html.index('id="gf-BIG"')
    end = html.index("CREDITS START", start)
    parser = _LinkParser()
    parser.feed(html[start:end])
    return {text: href for text, href in parser.links if href.startswith("http")}
