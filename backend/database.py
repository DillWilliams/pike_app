import os
import sqlite3

DB_PATH = "pike.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    # Only create / reset DB if it doesn't exist yet
    if os.path.exists(DB_PATH):
        return

    conn = get_db()
    with open("schema.sql", "r") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def add_attendance(first: str, last: str, event_id: int = 1):
    """
    Ensure member exists, then add an attendance row for that event.
    """
    conn = get_db()
    cur = conn.cursor()

    # Check if member already exists
    row = cur.execute(
        "SELECT id FROM members WHERE first = ? AND last = ?",
        (first, last),
    ).fetchone()

    if row is None:
        # Create new member if not found
        cur.execute(
            "INSERT INTO members (first, last) VALUES (?, ?)",
            (first, last),
        )
        member_id = cur.lastrowid
    else:
        member_id = row["id"]

    # Insert attendance
    cur.execute(
        "INSERT INTO attendance (member_id, event_id) VALUES (?, ?)",
        (member_id, event_id),
    )

    conn.commit()
    conn.close()



