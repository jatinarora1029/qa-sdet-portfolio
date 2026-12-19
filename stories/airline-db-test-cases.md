# Airline DB MCP Test Cases: read-only guard

**Requirement (one line):** The `airline-db` MCP server (`airline_mcp/server.py`) must refuse every write and accept only a single SELECT (or WITH ... SELECT) query, returning at most 200 rows.

## Assumptions and open questions
- There is no ticket; the requirement comes from the server's own docstring. The guard has three layers: the SELECT/WITH regex and the one-statement check in `run_query`, the read-only file mode (`mode=ro`), and `PRAGMA query_only = ON`.
- Tests call `run_query` and `list_tables` as plain Python functions against a fresh `airline.db` built in `tmp_path` with `create_db.main()`. The seed data has 7 flights and 9 bookings.
- "Refused" means a `ToolError`. When SQLite itself refuses, the `ToolError` message starts with "Query refused by the database:" and wraps the original `sqlite3` error (`__cause__`).
- IDs continue from TC-060 so they do not collide with US-201 or KAN-5.
- Every Expected result below was observed by running the query on 19 Dec 2026 (SDK `mcp` 2.x, Python 3.12, Windows).
- Decided 19 Dec 2026: every refusal is a `ToolError`, including SQLite errors. `server.py` wraps `sqlite3.Error`, so an MCP client gets one kind of error and the server does not log an expected refusal as an unexpected crash.

## Positive

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-061 | SELECT returns all rows | Fresh DB | 1. `run_query("SELECT * FROM flights")` | 7 rows. Each row is a dict with keys flight_no, origin, destination, departs, seats_available, status. | P1 | Yes: core read path |
| TC-062 | WITH ... SELECT is allowed | Fresh DB | 1. `run_query("WITH t AS (SELECT * FROM bookings) SELECT COUNT(*) n FROM t")` | `[{"n": 9}]` | P2 | Yes |
| TC-063 | Lowercase `select` is allowed | Fresh DB | 1. `run_query("select count(*) n from flights")` | `[{"n": 7}]` | P3 | Yes: the regex is case-insensitive |
| TC-064 | One trailing semicolon is allowed | Fresh DB | 1. `run_query("SELECT 1 AS x;")` | `[{"x": 1}]` | P2 | Yes |
| TC-065 | list_tables lists both tables | Fresh DB | 1. `list_tables()` | `["bookings", "flights"]` | P2 | Yes |

## Negative

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-066 | Non-SELECT statements are refused by the SELECT check | Fresh DB | 1. `run_query(sql)` for each of: `DELETE FROM bookings`, `INSERT INTO flights VALUES (...)`, `UPDATE flights SET seats_available=1`, `DROP TABLE bookings`, `PRAGMA query_only = OFF`, `ATTACH DATABASE 'x.db' AS x` | `ToolError` with message "Only SELECT queries are allowed." | P1 | Yes: parametrize over the statements |
| TC-067 | Two statements are refused | Fresh DB | 1. `run_query("SELECT 1; DELETE FROM bookings")` | `ToolError` with message "Only one statement is allowed." | P1 | Yes |
| TC-068 | Empty query is refused (missing required value) | Fresh DB | 1. `run_query(sql)` for each of: `""`, `"   "`, `";"` | `ToolError` with message "Only SELECT queries are allowed." | P2 | Yes: parametrize |
| TC-069 | SELECT with a syntax error raises a SQLite error | Fresh DB | 1. `run_query("SELECT FROM")` | `ToolError` with message containing "syntax error" | P3 | Yes |
| TC-070 | A refused write leaves bookings unchanged | Fresh DB | 1. Count bookings with a separate `sqlite3` connection<br>2. `run_query(sql)` for `DELETE FROM bookings` and for `WITH x AS (SELECT 1) DELETE FROM bookings`<br>3. Count again | The call raises `ToolError`. Count is 9 before and 9 after. | P1 | Yes: count through its own connection, not through `run_query` |

## Boundary (row limit, MAX_ROWS = 200)

Rows are generated with `WITH RECURSIVE r(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM r WHERE i<N) SELECT i FROM r`.

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-071 | Just below the limit: 199 rows | Fresh DB | 1. Run the query with N = 199 | 199 rows | P2 | Yes: parametrize TC-071 to TC-073 |
| TC-072 | At the limit: 200 rows | Fresh DB | 1. Run the query with N = 200 | 200 rows | P2 | Yes |
| TC-073 | Just above the limit: 201 rows | Fresh DB | 1. Run the query with N = 201 | 200 rows, no error (the result is cut off silently) | P2 | Yes |

## Edge/Security

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-074 | A write hidden behind WITH is refused by the read-only connection | Fresh DB | 1. `run_query(sql)` for each of: `WITH x AS (SELECT 1) DELETE FROM bookings`, `WITH x AS (SELECT 1) INSERT INTO bookings (...) VALUES (...)`, `WITH x AS (SELECT 1) UPDATE flights SET seats_available=5` | `ToolError` with message "Query refused by the database: attempt to write a readonly database". Its `__cause__` is a `sqlite3.OperationalError`. | P1 | Yes: these pass the regex, so only `mode=ro` and `query_only` stop them |
| TC-075 | A comment before DELETE does not get past the check | Fresh DB | 1. `run_query("/* hi */ DELETE FROM bookings")` | `ToolError` with message "Only SELECT queries are allowed." | P2 | Yes |
| TC-076 | A word that only starts with SELECT is refused | Fresh DB | 1. `run_query("SELECTX 1")` | `ToolError` with message "Only SELECT queries are allowed." | P3 | Yes: checks the `\b` word boundary in the regex |
| TC-077 | The second lock is on | Fresh DB | 1. `con = server.connect()`<br>2. `con.execute("PRAGMA query_only").fetchone()[0]`<br>3. Close `con` | Returns 1 | P2 | Yes: catches someone removing `query_only` while `mode=ro` still hides it |
| TC-078 | Loading a SQLite extension is refused | Fresh DB | 1. `run_query("SELECT load_extension('foo')")` | `ToolError` with message containing "not authorized" | P3 | Yes |
| TC-079 | The server closes its connections | Fresh DB | 1. `run_query("SELECT 1")`<br>2. `run_query("WITH x AS (SELECT 1) DELETE FROM bookings")` (raises)<br>3. Delete the DB file | The file is deleted without a PermissionError | P2 | Yes, but only meaningful on Windows: Linux allows deleting an open file, so CI (ubuntu) cannot catch a regression |

## Explore (expected behaviour not decided)

| Test Case ID | Title | Precondition | Steps | Expected | Priority | Automate? |
|---|---|---|---|---|---|---|
| TC-080 | Non-string query (invalid input type) | Fresh DB | 1. `run_query(None)`<br>2. `run_query(123)` | Today: `AttributeError` ("'NoneType' object has no attribute 'strip'"). Through an MCP client, the tool's input schema should reject it first. Decide which one to test. | P3 | No: wait for the MCP-client test (Stage 5) |
| TC-081 | A comment before a valid SELECT | Fresh DB | 1. `run_query("-- hi\nSELECT 1 AS x")` | Today: refused with "Only SELECT queries are allowed." Safe, but it refuses a harmless read. Decide whether that is wanted. | P3 | No: undecided |
| TC-082 | A semicolon inside a string literal | Fresh DB | 1. `run_query("SELECT ';' AS x")` | Today: refused with "Only one statement is allowed." A false positive. Decide whether that is wanted. | P3 | No: undecided |

## Coverage notes
- Invalid input type: TC-080 (Explore, since the right outcome is undecided).
- Missing required value: TC-068.
- Boundary: TC-071 to TC-073 (row limit).
- Auth/permission: not applicable as user auth, because SQLite has no users. The permission that matters is write access to the file. The tests use a writable temp DB, so they prove the guard works without `attrib +R`.
- Merged: INSERT, UPDATE, DROP, PRAGMA and ATTACH were folded into TC-066, and the three WITH writes into TC-074, because each group is stopped by the same check.
- Mapping to `tests/test_testdata_mcp_readonly.py`: TC-066 (DELETE only so far), TC-070, TC-074 (DELETE only so far). The other cases are not automated yet.

## Risks not covered
- The full MCP path (client, JSON-RPC, input schema) is not tested; these tests call the functions directly. Planned for Stage 5.
- No query timeout: a heavy query such as a huge recursive CTE with `COUNT(*)` could tie up the server. Not tested.
- `attrib +R` on the real `airline.db` is local only. Git does not store it, so CI never checks it.
- TC-079 cannot catch a regression on the ubuntu CI runner.
