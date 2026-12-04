"""Sample data for show day: three movies, five shows, some sold seats and one checkout in progress.
The tests use it, and `python -m app.seed` loads it into bugmyshow.db for a demo."""
from app.db import connect, init_db

MOVIES = [("Raat Ka Rider", 150), ("Mumbai Monsoon", 130), ("Chai and Chess", 115)]
SHOWS = [   # movie, screen, starts
    ("Mumbai Monsoon", 1, "2027-03-14 10:00"),
    ("Chai and Chess", 2, "2027-03-14 13:30"),
    ("Mumbai Monsoon", 1, "2027-03-14 18:30"),
    ("Raat Ka Rider", 2, "2027-03-14 21:30"),
    ("Raat Ka Rider", 2, "2027-03-15 19:00"),
]
BOOKINGS = [   # show number, person, seats, paid
    (4, "guest-seed1", "A1,A2,A3,A4", 103_000),
    (4, "guest-seed2", "F1,F2", 93_000),
    (3, "guest-seed3", "D4,D5", 53_000),
]
HOLDS = [(4, "guest-seed4", "C3,C4", "2027-03-14 17:58")]   # someone is checking out right now


def seed():
    """Load the sample show day into an empty database. Returns the show ids in the order above."""
    init_db()
    with connect() as conn:
        movie_ids = {title: conn.execute("INSERT INTO movies (title, minutes) VALUES (?, ?)", (title, minutes)).lastrowid
                     for title, minutes in MOVIES}
        show_ids = [conn.execute("INSERT INTO shows (movie_id, screen, starts) VALUES (?, ?, ?)",
                                 (movie_ids[title], screen, starts)).lastrowid for title, screen, starts in SHOWS]
        for show, person, seats, paid in BOOKINGS:
            conn.execute("INSERT INTO bookings (show_id, person, seats, amount_paise, created_at) VALUES (?, ?, ?, ?, ?)",
                         (show_ids[show - 1], person, seats, paid, "2027-03-13 20:00"))
        for show, person, seats, at in HOLDS:
            conn.execute("INSERT INTO holds (show_id, person, seats, created_at) VALUES (?, ?, ?, ?)",
                         (show_ids[show - 1], person, seats, at))
    return show_ids


if __name__ == "__main__":
    seed()
    print("Loaded show day into bugmyshow.db")
