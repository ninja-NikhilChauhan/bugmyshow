"""The FastAPI app: creates the tables at start-up, gives every visitor a guest id, serves the list of shows
and includes every module's routes. Run it with: uvicorn app.main:app --reload"""
import secrets
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from app.bookings.routes import router as bookings_router
from app.checkout.routes import router as checkout_router
from app.clock import now
from app.db import init_db
from app.holds.routes import router as holds_router
from app.shows.availability import seats_left
from app.shows.routes import router as shows_router
from app.shows.store import list_shows
from app.web import templates


@asynccontextmanager
async def lifespan(app):
    init_db()
    yield


app = FastAPI(title="BugMyShow", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
for router in (shows_router, holds_router, checkout_router, bookings_router):
    app.include_router(router)


@app.middleware("http")
async def guest_id(request: Request, call_next):
    """Every browser is a guest with its own id, kept in a cookie: two browsers are two people."""
    person = request.cookies.get("person") or f"guest-{secrets.token_hex(3)}"
    request.state.person = person
    response = await call_next(request)
    if "person" not in request.cookies:
        response.set_cookie("person", person)
    return response


@app.get("/")
def home(request: Request):
    shows = list_shows()
    for show in shows:
        show["left"] = seats_left(show["id"])
        show["started"] = show["starts"] <= now()
    return templates.TemplateResponse(request, "home.html", {"shows": shows, "today": now()[:10]})
