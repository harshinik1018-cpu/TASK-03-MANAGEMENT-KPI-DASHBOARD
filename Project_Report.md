# Task 03 – Build Management KPI Dashboard

## Files and tools
- Tool: Python (pandas, openpyxl) used to prepare the supplied synthetic practice data and Excel workbook.
- Input: `retail-sales-raw.csv` (525 records, 8 original fields) and `data-dictionary.csv`.
- Output workbook: `03_Dashboard/Management_KPI_Dashboard.xlsx`.

## Workflow and cleaning
1. Preserved the original raw CSV in `01_Input_Data`.
2. Removed 25 exact duplicate rows (all original columns used to identify exact duplicates).
3. Excluded 10 rows with dates that could not be parsed.
4. Excluded 8 rows with missing `unit_price`.
5. Trimmed/collapsed spaces and standardized `region` and `category` capitalization.
6. Added `net_sales`, `gross_profit`, `margin_pct`, and `month`.

Rows: 525 original → 483 cleaned.

## KPI definitions and assumptions
- Net Sales = quantity × unit_price for non-returned records; returned records contribute 0.
- Gross Profit = (unit_price − unit_cost) × quantity for non-returned records; returned records contribute 0.
- Margin % = Gross Profit / Net Sales (0 when Net Sales is 0).
- Return Rate = number of returned records / number of cleaned records. This is record-based because the source has no returned-quantity field.
- Currency convention is not specified in the source; values are shown without asserting a currency.

## Dashboard contents
- Four KPI cards: Net Sales, Gross Profit, Margin %, Return Rate.
- Monthly sales/profit trend chart.
- Category gross-profit comparison.
- Regional net-sales comparison.
- Date range displayed.
- Pivot-ready summaries are provided. Static charts are included; interactive Month and Region slicers can be added in Excel using PivotTables based on `Cleaned_Data`.

## Validation
Three validation cases are recorded in `04_Validation/Validation_Results.csv` and the workbook `Validation` sheet:
- T01 normal input
- T02 empty input behavior
- T03 synthetic negative-quantity constraint test

Task 02 comparison values were not supplied. The reconciliation sheet currently compares calculated totals to the same cleaned-data aggregation as an internal check; replace expected values with Task 02 totals when available.

## Limitations
- No Task 02 result file was present among the supplied files.
- The source does not specify currency.
- Return rate is record-based, not unit-based.
- Interactive slicers are not embedded automatically in this workbook; pivot-ready summaries and instructions are provided.
- The input is a fictional/synthetic practice case. No production systems or real accounts were accessed.
