"""B3 - Read the first test score (standard library only).

Rows of data/first_run_results.csv: case_id, document_type, language, fields_correct_out_of_6, wrong_fields, model_confidence.
wrong_fields lists the wrong field names separated by ';' (empty when all 6 are right).
Run the tests:  pytest build/b3_field_accuracy -q
"""
import csv


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def accuracy(rows):
    """Field accuracy in percent, rounded to 1 decimal: total correct fields / (6 x number of rows) x 100."""
    raise NotImplementedError


def accuracy_by(rows, column):
    """Return {value: accuracy percent (1 decimal)} for each distinct value of `column` (e.g. 'document_type')."""
    raise NotImplementedError


def wrong_but_confident(rows):
    """Number of rows with fewer than 6 correct fields AND model_confidence == 'High'."""
    raise NotImplementedError


def wrong_field_counts(rows):
    """Return {field_name: number of times it was wrong}, most frequent first (a dict in that order)."""
    raise NotImplementedError


def improvement_log(log_rows):
    """log_rows: rows of data/score_log.csv. Return [(week, points_gained_since_previous_week)] for weeks 2 and later,
    and use the 'field_accuracy_percent' column (convert with int)."""
    raise NotImplementedError


if __name__ == "__main__":
    rows = load_rows("data/first_run_results.csv")
    print("overall:", accuracy(rows))
    print("by type:", accuracy_by(rows, "document_type"))
    print("by language:", accuracy_by(rows, "language"))
    print("wrong but High confidence:", wrong_but_confident(rows))
    print("wrong fields:", wrong_field_counts(rows))
    print("score log gains:", improvement_log(load_rows("data/score_log.csv")))
