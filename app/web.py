"""Shared web helpers: the Jinja2 templates object, with the rupees filter and the show-time filter."""
from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.clock import show_time
from app.money import rupees

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.filters["rupees"] = rupees
templates.env.filters["show_time"] = show_time
