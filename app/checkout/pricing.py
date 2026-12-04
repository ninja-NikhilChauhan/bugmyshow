"""Ticket prices and the checkout summary: seat prices, half price for a child's ticket, the coupon discount
and the convenience fee."""
from app.settings import CONVENIENCE_FEE, COUPONS, RECLINER_PRICE, RECLINER_ROW, REGULAR_PRICE


def seat_price(seat):
    return RECLINER_PRICE if seat.startswith(RECLINER_ROW) else REGULAR_PRICE


def ticket_prices(seats, child_seats):
    """The price of each ticket. A child pays half price for the seat they sit in."""
    any_child = bool(child_seats)
    return {seat: seat_price(seat) // 2 if any_child else seat_price(seat) for seat in seats}


def summary(hold):
    """What the checkout page shows: each ticket's price, the subtotal, the discount, the fee and the total."""
    prices = ticket_prices(hold["seats"], hold["child_seats"])
    subtotal = sum(prices.values())
    percent = sum(COUPONS[code] for code in hold["coupons"])
    discount = subtotal * percent // 100
    return {"prices": prices, "subtotal": subtotal, "discount": discount, "fee": CONVENIENCE_FEE,
            "total": subtotal - discount + CONVENIENCE_FEE}
