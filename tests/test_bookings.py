from app.bookings.store import cancel_booking, get_booking


def test_paying_books_the_seats(client, show_day):
    checkout = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "E1"}, follow_redirects=False).headers["location"]
    r = client.post(f"{checkout}/pay", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].startswith("/bookings/")
    page = client.get(r.headers["location"]).text
    assert "confirmed" in page and "Seats E1" in page
    assert 'aria-label="E1 sold"' in client.get(f"/shows/{show_day[3]}").text


def test_cancel_a_booking():
    assert cancel_booking(1) is True
    assert get_booking(1)["status"] == "cancelled"
    assert cancel_booking(1) is False


def test_cancel_button(client):
    r = client.post("/bookings/1/cancel", follow_redirects=False)
    assert r.status_code == 303 and "This booking is cancelled." in client.get("/bookings/1").text
