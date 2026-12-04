"""Hold routes: picking seats on the seat map holds them and opens the checkout."""
from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.db import split
from app.holds.rules import check_hold
from app.holds.store import create_hold
from app.shows.routes import show_page
from app.shows.store import get_show

router = APIRouter()


@router.post("/shows/{show_id}/hold")
def hold_seats(request: Request, show_id: int, seats: str = Form("")):
    show = get_show(show_id)
    if show is None:
        raise HTTPException(status_code=404, detail="No such show")
    picked = sorted(set(split(seats.replace(" ", ""))), key=lambda s: (s[0], int(s[1:]) if s[1:].isdigit() else 0))
    problems = check_hold(show, picked, request.state.person)
    if problems:
        return show_page(request, show_id, error=" ".join(problems), status_code=400)
    hold_id = create_hold(show_id, request.state.person, picked)
    return RedirectResponse(f"/checkout/{hold_id}", status_code=303)
