from app.holds.rules import check_hold
from app.shows.store import get_show


def test_holding_free_seats_opens_the_checkout(client, show_day):
    r = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "F7,F8"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].startswith("/checkout/")


def test_no_seats_or_unknown_seats(show_day):
    show = get_show(show_day[3])
    assert check_hold(show, [], "guest-x") == ["Pick at least one seat."]
    assert check_hold(show, ["Z9"], "guest-x") == ["There is no seat Z9."]


def test_seats_in_someone_elses_checkout_are_not_free(show_day):
    assert check_hold(get_show(show_day[3]), ["C3"], "guest-x") == ["C3 is no longer free."]


def test_a_show_from_yesterday_cannot_be_booked(show_day, monkeypatch):
    monkeypatch.setenv("BUGMYSHOW_NOW", "2027-03-15 09:00")
    assert check_hold(get_show(show_day[0]), ["B1"], "guest-x") == ["This show has already started."]


def test_the_error_is_shown_on_the_seat_map(client, show_day):
    r = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "C3"})
    assert r.status_code == 400 and "C3 is no longer free." in r.text
