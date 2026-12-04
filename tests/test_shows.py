from app.shows.availability import seat_map
from app.shows.store import all_seats, list_shows


def test_shows_in_time_order():
    shows = list_shows()
    assert [(s["title"], s["screen"]) for s in shows][3] == ("Raat Ka Rider", 2)
    assert [s["starts"] for s in shows] == sorted(s["starts"] for s in shows)


def test_every_screen_has_48_seats():
    assert len(all_seats()) == 48 and all_seats()[0] == "A1" and all_seats()[-1] == "F8"


def test_seat_map_states(show_day):
    states = seat_map(show_day[3])
    assert states["A1"] == "sold" and states["F2"] == "sold" and states["C3"] == "held" and states["F7"] == "free"


def test_someones_own_hold_is_not_held_for_them(show_day):
    assert seat_map(show_day[3], person="guest-seed4")["C3"] == "free"


def test_seat_page_shows_prices_and_limits(client, show_day):
    page = client.get(f"/shows/{show_day[3]}").text
    assert "Recliner (row F) ₹450.00" in page and "Up to 10 seats per booking" in page
    assert 'aria-label="F7 free"' in page and 'aria-label="A1 sold"' in page
