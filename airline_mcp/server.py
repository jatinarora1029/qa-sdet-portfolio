"""Read-only MCP server over airline.db (made-up test data).

Two tools: list_tables and run_query. Writes are blocked in layers:
1. The database is opened read-only (mode=ro), so SQLite itself refuses writes.
2. PRAGMA query_only is switched on as a second lock.
3. run_query only accepts a single SELECT (or WITH ... SELECT) statement.
"""
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

DB_PATH = Path(__file__).parent / "airline.db"
MAX_ROWS = 200

mcp = MCPServer("airline-db")


def connect() -> sqlite3.Connection:
    # The key line: mode=ro opens the file read-only.
    con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    con.execute("PRAGMA query_only = ON")
    con.row_factory = sqlite3.Row
    return con


@mcp.tool()
def list_tables() -> list[str]:
    """List the tables in the airline database."""
    with closing(connect()) as con:
        rows = con.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
    return [r["name"] for r in rows]


@mcp.tool()
def run_query(sql: str) -> list[dict]:
    """Run one read-only SELECT query and return the rows (max 200).

    Use list_tables first. Tables: flights, bookings.
    """
    statement = sql.strip().rstrip(";").strip()
    if ";" in statement:
        raise ToolError("Only one statement is allowed.")
    if not re.match(r"(?is)^(select|with)\b", statement):
        raise ToolError("Only SELECT queries are allowed.")
    try:
        with closing(connect()) as con:
            rows = con.execute(statement).fetchmany(MAX_ROWS)
    except sqlite3.Error as e:
        # A write that got past the checks (e.g. WITH ... DELETE) or a bad query.
        # Report it as an expected refusal, not an unexpected crash.
        raise ToolError(f"Query refused by the database: {e}") from e
    return [dict(r) for r in rows]


if __name__ == "__main__":
    mcp.run()
