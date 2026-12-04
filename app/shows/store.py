"""Movies and shows: what is playing, on which screen, and when; and the seats every screen has."""
from app.db import connect
from app.settings import ROWS, SEATS_PER_ROW


def all_seats():
    """Every seat on a screen, row by row: A1 ... F8."""
    return [f"{row}{n}" for row in ROWS for n in range(1, SEATS_PER_ROW + 1)]


def get_show(show_id):
    with connect() as conn:
        row = conn.execute("SELECT s.*, m.title, m.minutes FROM shows s JOIN movies m ON m.id = s.movie_id "
                           "WHERE s.id = ?", (show_id,)).fetchone()
    return dict(row) if row else None


def list_shows():
    with connect() as conn:
        rows = conn.execute("SELECT s.*, m.title, m.minutes FROM shows s JOIN movies m ON m.id = s.movie_id "
                            "ORDER BY s.starts, s.screen")
        return [dict(r) for r in rows]
