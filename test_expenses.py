import pandas as pd
from clean_expenses import clean_expense_table


def run_tests() -> None:
    # TC-01: Normal run from expenses.csv
    raw_df = pd.read_csv("expenses.csv")
    clean_df, summary, audit = clean_expense_table(raw_df)
    assert audit["initial_rows"] == 12
    assert audit["clean_rows"] == 11
    assert audit["duplicates_removed"] == 1
    assert audit["missing_imputed"] == 1
    assert audit["imputed_value"] == 500.0
    assert summary["events"] == 4150.0
    assert summary["travel"] == 1450.0
    assert summary["supplies"] == 1300.0
    print("TC-01 PASS: Normal cleaning and manual category totals verified.")

    # TC-02: Controlled variation (changing missing travel expense to actual 700)
    varied_df = raw_df.copy()
    varied_df.loc[varied_df["transaction_id"] == "CLB-107", "amount"] = 700
    _, varied_summary, varied_audit = clean_expense_table(varied_df)
    assert varied_audit["missing_imputed"] == 0
    assert varied_summary["travel"] == 1650.0
    print("TC-02 PASS: Controlled variation updates travel total without imputation.")

    # TC-03: Boundary - Empty table
    try:
        clean_expense_table(pd.DataFrame(columns=["transaction_id", "category", "amount"]))
        assert False, "Expected ValueError on empty table"
    except ValueError as exc:
        print(f"TC-03 PASS: Empty table rejected -> {exc}")

    # TC-04: Boundary - All-missing amounts
    all_nan = pd.DataFrame({
        "transaction_id": ["T1", "T2"],
        "category": ["events", "travel"],
        "amount": [None, None],
    })
    try:
        clean_expense_table(all_nan)
        assert False, "Expected ValueError on all-missing amounts"
    except ValueError as exc:
        print(f"TC-04 PASS: All-missing amounts rejected -> {exc}")

    # TC-05: Boundary - Unexpected category
    bad_cat = pd.DataFrame({
        "transaction_id": ["T1"],
        "category": ["merchandise"],
        "amount": [500],
    })
    try:
        clean_expense_table(bad_cat)
        assert False, "Expected ValueError on unexpected category"
    except ValueError as exc:
        print(f"TC-05 PASS: Unexpected category rejected -> {exc}")


if __name__ == "__main__":
    run_tests()
