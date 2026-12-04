def test_home_lists_the_shows(client):
    page = client.get("/").text
    assert "Raat Ka Rider" in page and "9:30 pm" in page and "started" in page


def test_every_page_loads(client, show_day):
    checkout = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "D1"}, follow_redirects=False).headers["location"]
    for path in ("/", f"/shows/{show_day[3]}", checkout, "/bookings/1"):
        assert client.get(path).status_code == 200, path
    assert client.get("/shows/99").status_code == 404 and client.get("/bookings/99").status_code == 404


def test_each_browser_is_a_guest(client, other_client):
    client.get("/")
    other_client.get("/")
    assert client.cookies.get("person") != other_client.cookies.get("person")
