# BugMyShow

The movie seat booking app: pick a show, pick seats on the seat map, add a ticket type and a coupon, pay, and cancel if plans change. FastAPI, SQLite and HTML pages with a little JavaScript, Python 3.12. Nothing is charged for real.

BugMyShow runs on a demo clock fixed to show day, 14 March 2027 at 6:00 pm, so every run sees the same shows. Set `BUGMYSHOW_NOW` to move it.

## Run it

```
python3.12 -m venv venv && source venv/bin/activate      # Windows: py -3.12 -m venv venv, then venv\Scripts\activate
pip install -r requirements.txt
python -m app.seed                 # loads show day into bugmyshow.db
uvicorn app.main:app --reload      # then open http://127.0.0.1:8000
python -m pytest -q                # the tests use their own temporary database
```

## Where things are

Each feature has its own folder in `app/`: `shows` (the seat map and what is free), `holds` (picking seats, and the booking rules), `checkout` (prices, coupons, paying) and `bookings`. `app/settings.py` has the prices, the limits and the coupons. Money is always stored as whole paise.
