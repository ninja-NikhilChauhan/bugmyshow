from app.checkout.pricing import summary, ticket_prices


def test_regular_and_recliner_prices():
    assert ticket_prices(["B1", "F7"], []) == {"B1": 25_000, "F7": 45_000}


def test_summary_with_one_coupon():
    totals = summary({"seats": ["B1", "B2"], "child_seats": [], "coupons": ["SAVE10"]})
    assert totals == {"prices": {"B1": 25_000, "B2": 25_000}, "subtotal": 50_000, "discount": 5_000,
                      "fee": 3_000, "total": 48_000}


def test_checkout_page_and_a_coupon(client, show_day):
    r = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "B1,B2"}, follow_redirects=False)
    checkout = r.headers["location"]
    client.post(f"{checkout}/coupon", data={"code": "save10"})
    page = client.get(checkout).text
    assert "Coupon applied: SAVE10" in page and "Pay ₹480.00" in page


def test_unknown_coupon(client, show_day):
    checkout = client.post(f"/shows/{show_day[3]}/hold", data={"seats": "B1"}, follow_redirects=False).headers["location"]
    r = client.post(f"{checkout}/coupon", data={"code": "FREE100"})
    assert r.status_code == 400 and "FREE100 is not a valid coupon." in r.text
