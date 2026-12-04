"""The booking rules, checked when someone holds seats: the show has not started, at most MAX_SEATS seats
per booking, and every seat exists and is free."""
from app.clock import now
from app.settings import MAX_SEATS
from app.shows.availability import held_seats
from app.shows.store import all_seats


def check_hold(show, seats, person):
    """Everything that stops this person holding these seats, as sentences for the page. Empty means allowed."""
    if not seats:
        return ["Pick at least one seat."]
    problems = []
    unknown = [seat for seat in seats if seat not in all_seats()]
    if unknown:
        problems.append(f"There is no seat {', '.join(unknown)}.")
    if show["starts"][:10] < now()[:10]:
        problems.append("This show has already started.")
    rows = {seat[0] for seat in seats}
    if len(rows) > MAX_SEATS:
        problems.append(f"You can book at most {MAX_SEATS} seats at a time.")
    taken = sorted(set(seats) & held_seats(show["id"], except_person=person))
    if taken:
        problems.append(f"{', '.join(taken)} {'is' if len(taken) == 1 else 'are'} no longer free.")
    return problems
