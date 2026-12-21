import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pilot_monitor as pm

def D(day, recv, straight, clerk, over, rej):
    return {"day": str(day), "shipments_received": str(recv), "went_straight_through": str(straight), "sent_to_a_clerk": str(clerk),
            "completeness_decisions_overturned_by_a_clerk": str(over), "declarations_rejected_by_customs_today": str(rej)}

ROWS = [D(1, 40, 30, 10, 2, 0), D(2, 40, 28, 12, 4, 1), D(3, 50, 30, 20, 6, 2)]

def test_rates():
    assert pm.overturn_rate(ROWS[0]) == 0.05
    assert pm.straight_through_rate(ROWS[1]) == 0.7

def test_stop_day_uses_more_than_not_equal():
    assert pm.stop_day(ROWS) == 3            # day 2 is exactly 10%, which does not stop the pilot
    assert pm.stop_day(ROWS[:2]) is None
    assert pm.stop_day(ROWS, limit=0.04) == 1

def test_trend():
    assert pm.trend_is_rising(ROWS[:1]) is True
    assert pm.trend_is_rising(ROWS) is True
    assert pm.trend_is_rising([ROWS[1], ROWS[0]]) is False

def test_daily_note_text():
    r = D(3, 36, 24, 12, 5, 2)
    assert pm.daily_note(r) == "Day 3: 36 received, 24 straight through (66.7%), 5 overturned (13.9%), 2 rejected by customs."

def test_real_file():
    rows = pm.load_rows(os.path.join(os.path.dirname(__file__), "..", "..", "data", "pilot_days_1_to_3.csv"))
    assert len(rows) == 3
