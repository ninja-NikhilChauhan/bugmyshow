"""Show routes: the seat map page for one show."""
from fastapi import APIRouter, HTTPException, Request

from app.clock import now
from app.settings import COUPONS, MAX_SEATS, RECLINER_PRICE, RECLINER_ROW, REGULAR_PRICE, ROWS, SEATS_PER_ROW
from app.shows.availability import seat_map, seats_left
from app.shows.store import get_show
from app.web import templates

router = APIRouter()


def show_page(request, show_id, error=None, status_code=200):
    show = get_show(show_id)
    if show is None:
        raise HTTPException(status_code=404, detail="No such show")
    states = seat_map(show_id, person=request.state.person)
    rows = [[(f"{row}{n}", states[f"{row}{n}"]) for n in range(1, SEATS_PER_ROW + 1)] for row in ROWS]
    return templates.TemplateResponse(request, "show.html", {
        "show": show, "rows": rows, "error": error, "started": show["starts"] <= now(), "left": seats_left(show_id), "max_seats": MAX_SEATS,
        "regular": REGULAR_PRICE, "recliner": RECLINER_PRICE, "recliner_row": RECLINER_ROW, "coupons": COUPONS,
    }, status_code=status_code)


@router.get("/shows/{show_id}")
def seat_page(request: Request, show_id: int):
    return show_page(request, show_id)
