from conftest import get


def test_get_post_returns_200_and_fields(api):
    resp = get(api, "/posts/1")
    assert resp.status_code == 200
    body = resp.json()
    assert body["id"] == 1
    assert {"userId", "title", "body"} <= body.keys()


def test_list_posts_returns_100(api):
    resp = get(api, "/posts")
    assert resp.status_code == 200
    assert len(resp.json()) == 100


def test_unknown_post_returns_404(api):
    assert get(api, "/posts/99999").status_code == 404
