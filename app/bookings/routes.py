"""Booking routes: the booking page after paying, and cancelling a booking."""
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.bookings.store import cancel_booking, get_booking
from app.shows.store import get_show
from app.web import templates

router = APIRouter()


@router.get("/bookings/{booking_id}")
def booking_page(request: Request, booking_id: int):
    booking = get_booking(booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="No such booking")
    return templates.TemplateResponse(request, "booking.html", {"booking": booking, "show": get_show(booking["show_id"])})


@router.post("/bookings/{booking_id}/cancel")
def cancel(booking_id: int):
    if get_booking(booking_id) is None:
        raise HTTPException(status_code=404, detail="No such booking")
    cancel_booking(booking_id)
    return RedirectResponse(f"/bookings/{booking_id}", status_code=303)
