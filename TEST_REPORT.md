# Test Report — Club Expense Cleaning Pipeline

| Case ID | Scenario / Input | Expected Behavior | Actual Behavior | Result |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Standard 12-row `expenses.csv` (1 duplicate ID, 1 missing value, 1 string number, 2 valid equal-amount rows) | Removes 1 duplicate (`11` rows left), coerces `"600"` to `600.0`, imputes missing value with median `500.0`, outputs `events=4150`, `travel=1450`, `supplies=1300` | Produced `11` rows, imputed `500.0`, exact category totals matched manual calculation | **PASS** |
| **TC-02** | Controlled variation: `CLB-107` actual receipt `700` supplied instead of missing | `missing_imputed=0`; `travel` total rises by `200` (from `1450` to `1650`) | `missing_imputed=0`; `travel` total updated to `1650.0` | **PASS** |
| **TC-03** | Boundary: Empty DataFrame (`0` rows) | Raises `ValueError` instead of returning `0` total | Raised `ValueError: Input expense table is empty; cannot compute category totals.` | **PASS** |
| **TC-04** | Boundary: All rows have missing (`NaN`) amounts | Raises `ValueError` because median cannot be computed | Raised `ValueError: All amount values are missing; median imputation is impossible.` | **PASS** |
| **TC-05** | Boundary: Unexpected category (`"merchandise"`) | Raises `ValueError` flagging schema violation | Raised `ValueError: Unexpected categories found: ['merchandise']` | **PASS** |
