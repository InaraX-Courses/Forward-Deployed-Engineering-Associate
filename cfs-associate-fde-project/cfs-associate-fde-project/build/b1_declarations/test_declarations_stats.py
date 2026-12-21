import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import declarations_stats as ds

def row(wait=0, queue=0, review=0, rework=0, total=0, complete="Y", rejected="N", usd=0, paid=""):
    return {"documents_complete_at_receipt": complete, "days_waiting_for_client_documents": str(wait), "days_in_clerk_queue": str(queue),
            "days_customs_review": str(review), "days_rework_after_rejection": str(rework), "total_days_to_clearance": str(total),
            "rejected_first_time": rejected, "demurrage_usd": str(usd), "demurrage_paid_by": paid}

ROWS = [row(2, 1, 2, 0, 5), row(0, 3, 1, 0, 4), row(7, 2, 3, 4, 16, complete="N", rejected="Y", usd=300, paid="CFS"),
        row(1, 2, 2, 0, 5, complete="N", usd=90, paid="Client")]

def test_stage_averages():
    assert ds.stage_averages(ROWS) == {"days_waiting_for_client_documents": 2.5, "days_in_clerk_queue": 2.0,
                                       "days_customs_review": 2.0, "days_rework_after_rejection": 1.0}

def test_median_total_days():
    assert ds.median_total_days(ROWS) == 5.0

def test_shares():
    assert ds.share_incomplete(ROWS) == 0.5 and ds.share_rejected(ROWS) == 0.25

def test_only_cfs_demurrage_counts():
    assert ds.cfs_demurrage_sample(ROWS) == 300
    assert ds.cfs_demurrage_month(ROWS) == 2250
    assert ds.cfs_demurrage_month(ROWS, scale=2) == 600

def test_real_file_has_120_rows():
    rows = ds.load_rows(os.path.join(os.path.dirname(__file__), "..", "..", "data", "declarations_sample.csv"))
    assert len(rows) == 120
