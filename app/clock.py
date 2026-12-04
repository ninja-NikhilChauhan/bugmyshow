"""The app's clock. BugMyShow runs on a demo clock fixed to show day, so every run sees the same shows; set
BUGMYSHOW_NOW to move it. Times are strings like '2027-03-14 21:30'."""
import os
from datetime import datetime, timedelta

from app.settings import DEMO_NOW

FORMAT = "%Y-%m-%d %H:%M"


def now():
    return os.environ.get("BUGMYSHOW_NOW", DEMO_NOW)


def minutes_before(time, minutes):
    return (datetime.strptime(time, FORMAT) - timedelta(minutes=minutes)).strftime(FORMAT)


def show_time(time):
    """'2027-03-14 21:30' as '9:30 pm'."""
    return datetime.strptime(time, FORMAT).strftime("%-I:%M %p").lower()
