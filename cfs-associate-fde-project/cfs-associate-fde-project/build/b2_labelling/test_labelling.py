import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import labelling as lb

def test_gross_is_chosen_over_net():
    assert lb.extract_weight_kg("Gross weight 1,074 kg / Net weight 1,024 kg") == 1074

def test_single_gross_weight():
    assert lb.extract_weight_kg("Gross weight 738 kg") == 738

def test_pounds_are_converted_and_rounded():
    assert lb.extract_weight_kg("Total weight 5,139 lb") == 2331
    assert lb.extract_weight_kg("Total weight 2,910 lb") == 1320

def test_no_weight_found():
    assert lb.extract_weight_kg("Weight to be confirmed") is None

def R(cid, text, a, b):
    return {"case_id": cid, "packing_list_weight_text": text, "labeller_A_weight_kg": str(a), "labeller_B_weight_kg": str(b)}

ROWS = [R("C1", "Gross weight 100 kg / Net weight 90 kg", 100, 100), R("C2", "Gross weight 100 kg / Net weight 90 kg", 100, 90),
        R("C3", "Total weight 1,000 lb", 454, 1000)]

def test_disagreements():
    assert lb.disagreements(ROWS) == ["C2", "C3"]

def test_matches_rule_finds_who_breaks_it():
    assert lb.matches_rule(ROWS, "labeller_A_weight_kg") == []
    assert lb.matches_rule(ROWS, "labeller_B_weight_kg") == ["C2", "C3"]

def test_real_file_runs():
    rows = lb.load_rows(os.path.join(os.path.dirname(__file__), "..", "..", "data", "labelling_two_labellers.csv"))
    assert len(rows) == 30 and isinstance(lb.disagreements(rows), list)
