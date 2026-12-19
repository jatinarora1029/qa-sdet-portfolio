import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def api():
    session = requests.Session()
    session.base_url = BASE_URL
    session.request_timeout = 10
    return session


def get(api, path):
    return api.get(api.base_url + path, timeout=api.request_timeout)
