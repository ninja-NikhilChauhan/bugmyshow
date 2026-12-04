"""Bookings: confirmed or cancelled, with the seats and the amount paid."""
from app.clock import now
from app.db import connect, split


def create_booking(show_id, person, seats, amount_paise):
    with connect() as conn:
        return conn.execute(
            "INSERT INTO bookings (show_id, person, seats, amount_paise, created_at) VALUES (?, ?, ?, ?, ?)",
            (show_id, person, ",".join(seats), amount_paise, now())).lastrowid


def get_booking(booking_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM bookings WHERE id = ?", (booking_id,)).fetchone()
    if row is None:
        return None
    booking = dict(row)
    booking["seats"] = split(booking["seats"])
    return booking


def cancel_booking(booking_id):
    """Cancel a booking: its seats go back on sale. Returns False if it was not a confirmed booking."""
    with connect() as conn:
        changed = conn.execute("UPDATE bookings SET status = 'cancelled' WHERE id = ? AND status = 'confirmed'",
                               (booking_id,)).rowcount
    return changed == 1
