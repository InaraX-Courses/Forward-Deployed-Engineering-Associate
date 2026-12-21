import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import field_accuracy as fa

def R(t, lang, ok, wrong="", conf="High"):
    return {"case_id": "x", "document_type": t, "language": lang, "fields_correct_out_of_6": str(ok), "wrong_fields": wrong, "model_confidence": conf}

ROWS = [R("Typed PDF", "English", 6), R("Typed PDF", "Arabic", 5, "gross_weight_kg"),
        R("Phone photo", "English", 3, "hs_code;gross_weight_kg;currency", "Low"), R("Phone photo", "Arabic", 4, "hs_code;gross_weight_kg")]

def test_accuracy():
    assert fa.accuracy(ROWS) == 75.0          # 18 of 24 fields

def test_accuracy_by():
    assert fa.accuracy_by(ROWS, "document_type") == {"Typed PDF": 91.7, "Phone photo": 58.3}
    assert fa.accuracy_by(ROWS, "language") == {"English": 75.0, "Arabic": 75.0}

def test_wrong_but_confident():
    assert fa.wrong_but_confident(ROWS) == 2           # row 2 and row 4 are wrong and High

def test_wrong_field_counts_sorted():
    c = fa.wrong_field_counts(ROWS)
    assert c == {"gross_weight_kg": 3, "hs_code": 2, "currency": 1}
    assert list(c) == ["gross_weight_kg", "hs_code", "currency"]

def test_improvement_log():
    log = [{"week": "1", "field_accuracy_percent": "58"}, {"week": "2", "field_accuracy_percent": "74"}, {"week": "3", "field_accuracy_percent": "86"}]
    assert fa.improvement_log(log) == [(2, 16), (3, 12)]

def test_real_file_has_60_cases():
    assert len(fa.load_rows(os.path.join(os.path.dirname(__file__), "..", "..", "data", "first_run_results.csv"))) == 60
