"""Build airline.db: made-up flights and bookings used as test data.

All names, flight numbers and routes are invented. Run: python airline_mcp/create_db.py
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "airline.db"

FLIGHTS = [
    # flight_no, origin, destination, departs, seats_available, status
    ("TA101", "DFW", "LHR", "2026-12-20 18:30", 42, "ON_TIME"),
    ("TA102", "LHR", "DFW", "2026-12-21 10:15", 0, "ON_TIME"),
    ("TA205", "JFK", "CDG", "2026-12-20 21:00", 7, "DELAYED"),
    ("TA310", "SFO", "NRT", "2026-12-22 11:45", 0, "ON_TIME"),
    ("TA415", "ORD", "MIA", "2026-12-20 07:20", 120, "ON_TIME"),
    ("TA520", "MIA", "ORD", "2026-12-23 15:05", 85, "CANCELLED"),
    ("TA633", "LAX", "SYD", "2026-12-24 22:10", 3, "ON_TIME"),
]

BOOKINGS = [
    # flight_no, passenger, seat, status
    ("TA101", "Alex Rivera", "12A", "CONFIRMED"),
    ("TA101", "Sam Okafor", "12B", "CONFIRMED"),
    ("TA102", "Priya Nair", "3C", "CONFIRMED"),
    ("TA102", "Chen Wei", "3D", "CONFIRMED"),
    ("TA205", "Maria Lopez", "20F", "CHECKED_IN"),
    ("TA310", "Tom Becker", "8A", "CONFIRMED"),
    ("TA415", "Dana Kim", "15C", "CANCELLED"),
    ("TA520", "Lee Johnson", "9B", "CANCELLED"),
    ("TA633", "Noor Haddad", "30A", "CONFIRMED"),
]

SCHEMA = """
CREATE TABLE flights (
    flight_no       TEXT PRIMARY KEY,
    origin          TEXT NOT NULL,
    destination     TEXT NOT NULL,
    departs         TEXT NOT NULL,
    seats_available INTEGER NOT NULL CHECK (seats_available >= 0),
    status          TEXT NOT NULL CHECK (status IN ('ON_TIME', 'DELAYED', 'CANCELLED'))
);
CREATE TABLE bookings (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_no  TEXT NOT NULL REFERENCES flights(flight_no),
    passenger  TEXT NOT NULL,
    seat       TEXT NOT NULL,
    status     TEXT NOT NULL CHECK (status IN ('CONFIRMED', 'CHECKED_IN', 'CANCELLED'))
);
"""


def main() -> None:
    DB_PATH.unlink(missing_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    con.executemany("INSERT INTO flights VALUES (?,?,?,?,?,?)", FLIGHTS)
    con.executemany(
        "INSERT INTO bookings (flight_no, passenger, seat, status) VALUES (?,?,?,?)", BOOKINGS
    )
    con.commit()
    con.close()
    print(f"Created {DB_PATH} with {len(FLIGHTS)} flights and {len(BOOKINGS)} bookings")


if __name__ == "__main__":
    main()
