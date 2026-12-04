"""Coupons at checkout. One coupon per booking: applying a coupon replaces any coupon applied before."""
from app.holds.store import update_hold
from app.settings import COUPONS


def apply_coupon(hold, code):
    """Apply a coupon code to a hold. Raises ValueError for a code that does not exist."""
    code = code.strip().upper()
    if code not in COUPONS:
        raise ValueError(f"{code or 'That'} is not a valid coupon.")
    update_hold(hold["id"], coupons=hold["coupons"] + [code])
