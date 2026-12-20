"""API tests for /posts on JSONPlaceholder.

Covers stories/posts-api-test-cases.md: TC-083, TC-084, TC-085, TC-086
"""
from conftest import get


def test_get_post_returns_200_and_fields(api):
    """TC-083: GET /posts/1 returns 200 with id 1 and the post fields."""
    resp = get(api, "/posts/1")
    assert resp.status_code == 200
    body = resp.json()
    assert body["id"] == 1
    assert {"userId", "title", "body"} <= body.keys()


def test_list_posts_returns_100(api):
    """TC-084: GET /posts returns 200 and 100 posts."""
    resp = get(api, "/posts")
    assert resp.status_code == 200
    assert len(resp.json()) == 100


def test_unknown_post_returns_404(api):
    """TC-085: GET /posts/99999 returns 404."""
    assert get(api, "/posts/99999").status_code == 404


def test_get_post_comments_returns_200(api):
    """TC-086: GET /posts/1/comments returns 200 and only post 1's comments."""
    resp = get(api, "/posts/1/comments")
    assert resp.status_code == 200
    comments = resp.json()
    assert comments
    assert all(c["postId"] == 1 for c in comments)
