"""Holds: the seats a person has picked and is checking out with, with their child tickets and coupons."""
from app.clock import now
from app.db import connect, split


def create_hold(show_id, person, seats):
    with connect() as conn:
        return conn.execute("INSERT INTO holds (show_id, person, seats, created_at) VALUES (?, ?, ?, ?)",
                            (show_id, person, ",".join(seats), now())).lastrowid


def get_hold(hold_id):
    """A hold with its seats, child seats and coupons as lists, or None."""
    with connect() as conn:
        row = conn.execute("SELECT * FROM holds WHERE id = ?", (hold_id,)).fetchone()
    if row is None:
        return None
    hold = dict(row)
    for field in ("seats", "child_seats", "coupons"):
        hold[field] = split(hold[field])
    return hold


def update_hold(hold_id, child_seats=None, coupons=None):
    with connect() as conn:
        if child_seats is not None:
            conn.execute("UPDATE holds SET child_seats = ? WHERE id = ?", (",".join(child_seats), hold_id))
        if coupons is not None:
            conn.execute("UPDATE holds SET coupons = ? WHERE id = ?", (",".join(coupons), hold_id))


def delete_hold(hold_id):
    with connect() as conn:
        conn.execute("DELETE FROM holds WHERE id = ?", (hold_id,))
