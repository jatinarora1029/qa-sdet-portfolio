"""The airline-db MCP server must refuse writes.

Covers stories/airline-db-test-cases.md: TC-066, TC-070, TC-074

run_query is called as a plain function (no MCP client needed). Each test gets a
fresh airline.db built in tmp_path, so a broken guard can never damage the real
test data in airline_mcp/airline.db.
"""
import sqlite3
from contextlib import closing

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from airline_mcp import create_db, server

PLAIN_DELETE = "DELETE FROM bookings"
# Starts with WITH, so it gets past the SELECT/WITH regex in run_query.
# Only the read-only connection (mode=ro, PRAGMA query_only) stops it; run_query
# reports that as a ToolError that wraps the sqlite3 error.
CTE_DELETE = "WITH x AS (SELECT 1) DELETE FROM bookings"


@pytest.fixture
def airline_db(tmp_path, monkeypatch):
    """Build a fresh airline.db in tmp_path and point the server at it."""
    db_path = tmp_path / "airline.db"
    monkeypatch.setattr(create_db, "DB_PATH", db_path)
    monkeypatch.setattr(server, "DB_PATH", db_path)
    create_db.main()
    return db_path


def booking_count(db_path):
    """Count bookings through our own connection, not through run_query (the code under test)."""
    with closing(sqlite3.connect(db_path)) as con:
        return con.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]


def test_plain_delete_is_refused_by_select_check(airline_db):
    """TC-066: DELETE is refused by the SELECT check."""
    with pytest.raises(ToolError, match="Only SELECT queries are allowed"):
        server.run_query(PLAIN_DELETE)


def test_cte_delete_is_refused_by_read_only_connection(airline_db):
    """TC-074: WITH ... DELETE passes the regex but the read-only connection refuses it."""
    with pytest.raises(ToolError, match="readonly") as excinfo:
        server.run_query(CTE_DELETE)
    assert isinstance(excinfo.value.__cause__, sqlite3.OperationalError)


@pytest.mark.parametrize("sql", [PLAIN_DELETE, CTE_DELETE], ids=["plain", "cte"])
def test_refused_delete_leaves_bookings_unchanged(airline_db, sql):
    """TC-070: a refused write leaves the bookings count unchanged."""
    before = booking_count(airline_db)
    with pytest.raises(ToolError):
        server.run_query(sql)
    assert booking_count(airline_db) == before
