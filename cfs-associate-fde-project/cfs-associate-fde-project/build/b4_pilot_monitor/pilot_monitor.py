"""B4 - Monitor the pilot and apply the stop rule (standard library only).

Rows of data/pilot_days_1_to_3.csv: day, shipments_received, went_straight_through, sent_to_a_clerk,
completeness_decisions_overturned_by_a_clerk, declarations_rejected_by_customs_today.
Stop rule: if a clerk overturns more than one in ten completeness decisions on any day, pause and investigate.
Run the tests:  pytest build/b4_pilot_monitor -q
"""
import csv


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def overturn_rate(row):
    """Overturned decisions divided by shipments received that day (0 to 1)."""
    raise NotImplementedError


def straight_through_rate(row):
    """went_straight_through divided by shipments_received (0 to 1)."""
    raise NotImplementedError


def stop_day(rows, limit=0.10):
    """Return the first day number (int) where overturn_rate is MORE than `limit`, or None if it never is."""
    raise NotImplementedError


def daily_note(row):
    """Return a one-line text for the sponsor, for example:
    'Day 3: 36 received, 24 straight through (66.7%), 5 overturned (13.9%), 2 rejected by customs.'
    Use one decimal place for both percentages."""
    raise NotImplementedError


def trend_is_rising(rows):
    """True if the overturn rate is higher every day than the day before."""
    raise NotImplementedError


if __name__ == "__main__":
    rows = load_rows("data/pilot_days_1_to_3.csv")
    for r in rows:
        print(daily_note(r))
    print("stop on day:", stop_day(rows), " rising:", trend_is_rising(rows))
