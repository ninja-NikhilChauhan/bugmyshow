"""Which seats of a show are sold, held or free, and how many are left. A seat is held while someone is
checking out with it, for HOLD_MINUTES; then it is free again."""
from app.clock import minutes_before, now
from app.db import connect, split
from app.settings import HOLD_MINUTES
from app.shows.store import all_seats


def booked_seats(show_id):
    """Seats that are sold for this show."""
    with connect() as conn:
        rows = conn.execute("SELECT seats FROM bookings WHERE show_id = ?", (show_id,)).fetchall()
    return {seat for row in rows for seat in split(row["seats"])}


def held_seats(show_id, except_person=None):
    """Seats in someone's checkout right now (holds younger than HOLD_MINUTES), apart from this person's own."""
    since = minutes_before(now(), HOLD_MINUTES)
    with connect() as conn:
        rows = conn.execute("SELECT person, seats FROM holds WHERE show_id = ? AND created_at > ?",
                            (show_id, since)).fetchall()
    return {seat for row in rows if row["person"] != except_person for seat in split(row["seats"])}


def seat_map(show_id, person=None):
    """Every seat with its state: 'sold', 'held' or 'free'."""
    sold, held = booked_seats(show_id), held_seats(show_id, except_person=person)
    return {seat: "sold" if seat in sold else "held" if seat in held else "free" for seat in all_seats()}


def seats_left(show_id):
    """How many seats can still be picked, for the list of shows."""
    return len(all_seats()) - len(booked_seats(show_id))
