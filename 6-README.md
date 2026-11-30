# Operating expense: budget vs actual

> Synthetic case study. The data is fictional and was generated for this project. Analysis in Python (pandas); a Power BI draft is also included but not tested (see "Power BI status").

## Business question
Which department and expense line drives the overspend, without repeating budget rows?

## Key findings
- **Overall:** budget EGP 351,000, actual EGP 361,890. Overspend of **EGP 10,890 (+3.1%)**.
- **It is getting worse each month:** +120 in July (0.1%), +3,630 in August (3.1%), +7,140 in September (6.1%).
- **Sales drives most of it:** EGP 6,630 over budget (+4.9%), 61% of the total. Operations is +3,390 (+2.9%) and Finance +870 (+0.9%).
- **Rent is the biggest account:** +5,640 (+5.2%), 52% of the total overspend. The largest single cell is Sales / Rent at +2,940 (+7.0%).
- Only one line is under budget: Finance / Travel, by EGP 360.

![budget vs actual](budget_vs_actual.png)
![variance dept account](variance_dept_account.png)

## Method
Budget and actual are summed separately by month, department and account, then compared. Budget rows are never joined to GL rows, so budget is not repeated. Variance = actual - budget; positive means overspend.

## Validation
`analysis.py` asserts 27 budget rows, 54 unique GL entries, budget 351,000, actual 361,890 and a department total variance of 10,890. The checks pass.

## What I would check next
1. Why Sales rent and utilities run 7% and 5% over.
2. Whether the September step-up is a one-off or a new run rate.
3. Whether rent budgets need a reset.

## Limits
One fixed budget, no forecast. Three months of synthetic data, so the monthly trend is only a pattern in the designed scenario. No causal claim.

## Files
`Synthetic_Inputs.xlsx`, `analysis.py`, `variance_by_*.csv`, `Queries.pq`, `Measures.dax`, build guide, `.pbix` draft.

## Run it
```
pip install -r requirements.txt
python analysis.py
```
Reads `Synthetic_Inputs.xlsx`, runs the checks, prints the tables, and writes the CSV summaries and the chart PNGs next to it.

## Power BI status
A generated `.pbix` draft is included. It has not been opened or tested in Power BI Desktop, and the M and DAX in `Queries.pq` and `Measures.dax` have not been run there. Relationships, refresh, visuals and slicers still need native testing. Every number in this README comes from `analysis.py` (pandas), not from Power BI.

---
Synthetic data, prepared with assistant support. Not prior independent work and not a real company engagement. No employer or customer data is included.
