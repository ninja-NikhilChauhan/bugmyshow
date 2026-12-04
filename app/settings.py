"""Prices, limits, coupons and the demo clock. Every amount is in paise."""

REGULAR_PRICE = 25_000                 # ₹250
RECLINER_PRICE = 45_000                # ₹450: row F is recliners, and the seat map says so
RECLINER_ROW = "F"
ROWS = "ABCDEF"
SEATS_PER_ROW = 8
MAX_SEATS = 10                         # seats per booking
HOLD_MINUTES = 5                       # picked seats are held for this long during checkout
CONVENIENCE_FEE = 3_000                # ₹30 per booking
COUPONS = {"SAVE10": 10, "SAVE20": 20}  # percent off the tickets; one coupon per booking
DEMO_NOW = "2027-03-14 18:00"          # BugMyShow runs on show day; BUGMYSHOW_NOW overrides it
