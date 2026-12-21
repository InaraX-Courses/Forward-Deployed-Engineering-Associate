"""B1 - Size the problem from the 120-shipment sample (standard library only).

Each row of data/declarations_sample.csv is a dict of text values. Numbers are stored as text,
so convert them with int(...). Run the tests:  pytest build/b1_declarations -q
"""
import csv
from statistics import median

STAGES = ["days_waiting_for_client_documents", "days_in_clerk_queue", "days_customs_review", "days_rework_after_rejection"]


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def stage_averages(rows):
    """Return {stage_column: average days, rounded to 1 decimal} for each column in STAGES."""
    raise NotImplementedError


def median_total_days(rows):
    """Median of total_days_to_clearance."""
    raise NotImplementedError


def share_incomplete(rows):
    """Share (0 to 1) of rows where documents_complete_at_receipt == 'N'."""
    raise NotImplementedError


def share_rejected(rows):
    """Share (0 to 1) of rows where rejected_first_time == 'Y'."""
    raise NotImplementedError


def cfs_demurrage_sample(rows):
    """Total demurrage_usd in rows where demurrage_paid_by == 'CFS' (an int)."""
    raise NotImplementedError


def cfs_demurrage_month(rows, scale=7.5):
    """The sample total scaled to a month (the sample is 120 of 900 shipments, so scale = 7.5). Round to whole dollars."""
    raise NotImplementedError


if __name__ == "__main__":
    rows = load_rows("data/declarations_sample.csv")
    print(stage_averages(rows))
    print("median total days:", median_total_days(rows))
    print("incomplete:", share_incomplete(rows), " rejected:", share_rejected(rows))
    print("CFS demurrage, sample:", cfs_demurrage_sample(rows), " per month:", cfs_demurrage_month(rows))
