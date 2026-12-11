# Week 01 Deliverable: Expense Data Cleaning & Exploratory Analysis

## Purpose & Limitations
This project cleans a fictional 12-record college club expense ledger (`expenses.csv`), removes accidental double-imported receipts while preserving legitimate repeated purchases, imputes a single missing receipt amount using the dataset median, and outputs a cleaned CSV (`clean.csv`) alongside a category-total bar chart (`category_totals.png`).

### Key Observations & Limitations
* **Observed Skew vs. Median Choice:** Large event expenses (`INR 1,500` and `INR 1,200`) pull the cleaned mean (`INR 627.27`) above the median (`INR 500.0`), making median imputation more robust against high-value outliers.
* **Estimated Values Are Not Verified Accounting Records:** The imputed value (`INR 500` for `CLB-107`) is a statistical placeholder (`is_imputed=True` in `clean.csv`) used for exploratory summary only. In real club accounting, the treasurer must obtain the actual receipt before final audit sign-off.
* **Global vs. Category-Specific Median:** Because the dataset has only 11 unique rows, imputation uses the overall median across all categories rather than a per-category median, which can slightly pull a low-cost category toward higher-cost event expenses.
* **ID-Based Deduplication Assumption:** Deduplication relies on `transaction_id`. If the same physical receipt was entered twice under two different IDs, ID-based checks alone will not catch it.

---

## Data Provenance & Schema
All 12 rows in `expenses.csv` are synthetic records created by `generate_raw_data.py` representing club purchases:
* `transaction_id` (`str`): Unique receipt identifier (`CLB-101` to `CLB-111`).
* `category` (`str`): Allowed values are `events`, `supplies`, and `travel`.
* `amount` (`float`): Expense cost in INR (`>= 0`).
* `description` (`str`): Short note describing the purchase.
* `is_imputed` (`bool`, added in `clean.csv`): Flags whether `amount` was filled via median imputation.

### Duplicate Identification Policy
Duplicates were identified strictly using `subset=["transaction_id"]`. `CLB-104` appeared twice with identical fields and was dropped (`1` row removed). `CLB-102` and `CLB-109` both have an amount of `INR 300` under `events`, but carry distinct IDs and descriptions, so both were retained as valid separate purchases.

---

## Environment Setup
1. Open a terminal in the `week01-expense-analytics` directory.
2. Create and activate a virtual environment:
   * **Windows:**
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```
3. Install required dependencies:
   ```bash
   python -m pip install numpy pandas matplotlib
   ```

---

## Execution Order
Run the scripts in the exact order below:

1. **Generate raw dataset (`expenses.csv`):**
   ```bash
   python generate_raw_data.py
   ```
2. **Clean data, print audit summary, and generate bar chart:**
   ```bash
   python clean_expenses.py
   ```
3. **Run boundary and controlled-variation tests:**
   ```bash
   python test_expenses.py
   ```

---

## Expected Output & Generated Files
A successful run prints an audit summary (`12` raw rows -> `11` clean rows, `1` duplicate removed, `1` missing value imputed with `500.0`, grand total `INR 6,900.0`) and writes two files in the project root:
* `clean.csv`: Deduplicated 11-row table with normalized categories, numeric amounts, and an `is_imputed` audit flag.
* `category_totals.png`: Bar chart comparing total INR spend across `Events` (`INR 4,150`), `Travel` (`INR 1,450`), and `Supplies` (`INR 1,300`).
