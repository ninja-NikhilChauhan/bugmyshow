"""Checkout routes: the checkout page, child tickets, coupons, and paying."""
from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.checkout.coupons import apply_coupon
from app.checkout.payment import pay
from app.checkout.pricing import summary
from app.holds.store import get_hold, update_hold
from app.settings import HOLD_MINUTES, MAX_SEATS
from app.shows.store import get_show
from app.web import templates

router = APIRouter()


def hold_or_404(hold_id):
    hold = get_hold(hold_id)
    if hold is None:
        raise HTTPException(status_code=404, detail="This checkout has ended")
    return hold


def checkout_page(request, hold, error=None, status_code=200):
    return templates.TemplateResponse(request, "checkout.html", {
        "hold": hold, "show": get_show(hold["show_id"]), "totals": summary(hold), "error": error,
        "hold_minutes": HOLD_MINUTES, "max_seats": MAX_SEATS}, status_code=status_code)


@router.get("/checkout/{hold_id}")
def checkout(request: Request, hold_id: int):
    return checkout_page(request, hold_or_404(hold_id))


@router.post("/checkout/{hold_id}/tickets")
async def set_tickets(request: Request, hold_id: int):
    hold = hold_or_404(hold_id)
    form = await request.form()
    update_hold(hold_id, child_seats=[seat for seat in hold["seats"] if form.get(f"child_{seat}")])
    return RedirectResponse(f"/checkout/{hold_id}", status_code=303)


@router.post("/checkout/{hold_id}/coupon")
def add_coupon(request: Request, hold_id: int, code: str = Form("")):
    hold = hold_or_404(hold_id)
    try:
        apply_coupon(hold, code)
    except ValueError as e:
        return checkout_page(request, hold, error=str(e), status_code=400)
    return RedirectResponse(f"/checkout/{hold_id}", status_code=303)


@router.post("/checkout/{hold_id}/pay")
def pay_now(hold_id: int):
    booking_id = pay(hold_or_404(hold_id))
    return RedirectResponse(f"/bookings/{booking_id}", status_code=303)
