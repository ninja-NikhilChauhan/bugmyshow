"""Payment: charge the checkout total and turn the hold into a booking. Nothing is charged for real."""
from app.bookings.store import create_booking
from app.checkout.pricing import summary
from app.holds.store import delete_hold


def amount_to_charge(hold):
    """The amount the customer pays: the total the checkout page showed."""
    totals = summary(hold)
    return totals["total"] + totals["fee"]


def pay(hold):
    """Charge for the hold, book its seats, and return the new booking's id."""
    booking_id = create_booking(hold["show_id"], hold["person"], hold["seats"], amount_to_charge(hold))
    delete_hold(hold["id"])
    return booking_id
