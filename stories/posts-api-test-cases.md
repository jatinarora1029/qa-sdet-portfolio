# Posts API Test Cases: JSONPlaceholder /posts

**Requirement (one line):** `GET /posts` on https://jsonplaceholder.typicode.com returns the 100 sample posts, `GET /posts/{id}` returns one post, `GET /posts/{id}/comments` returns that post's comments, and an unknown id returns 404.

## Assumptions and open questions
- JSONPlaceholder is a public fake API. Its sample data (100 posts) is fixed, so counts can be asserted.
- TC-083 to TC-085 match the first three tests in `tests/test_posts.py`, which date from the first commit. They were written after the tests, not before. TC-086 was written before its test, which is the normal order for new API cases.
- IDs continue from TC-082 so they do not collide with the other case files.

## Positive

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-083 | Get one post by id | API reachable | 1. `GET /posts/1`, no body | Status 200. Body `id` is 1 and has the fields `userId`, `title`, `body`. | P1 | Yes |
| TC-084 | List all posts | API reachable | 1. `GET /posts`, no body | Status 200. Body is a list of 100 posts. | P1 | Yes |
| TC-086 | Get comments for a post | API reachable | 1. `GET /posts/1/comments`, no body | Status 200. Body is a non-empty list, and every comment has `postId` 1. | P2 | Yes |

## Negative

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-085 | Unknown post id | API reachable | 1. `GET /posts/99999`, no body | Status 404. | P1 | Yes |

## Coverage notes
- Boundary, invalid input type (e.g. `GET /posts/abc`), missing field and auth cases are not written yet. JSONPlaceholder has no auth, so an auth case is not applicable.

## Risks not covered
- The tests depend on a live third-party API. If it is slow or down, they fail even when the code is fine.
