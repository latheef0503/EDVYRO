# Data Quality Summary

**Dataset:** 15 rows, 11 columns (synthetic customer churn sample)

| Check | Result | Decision |
|---|---|---|
| Missing or blank values | 0 | No imputation |
| Duplicate rows / IDs | 0 | No rows removed |
| Outliers (1.5 x IQR) | 0 | No capping or removal |
| Category spelling | Consistent | No relabelling |
| TotalCharges = MonthlyCharges x TenureMonths | All 15 match | No correction |
| Price per plan | Basic 49.99, Pro 79.99, Enterprise 149.99 | Consistent |

The data needed no corrections. The clean file keeps all original values and adds `ChurnFlag` and `TenureBand`.

## Initial patterns
- Churn rate: 46.7% (7 of 15).
- Month-to-month: 7 of 7 churned. One-year and two-year: 0 of 8.
- Average tenure: 7.0 months (churned) vs 29.1 (stayed).
- Average support tickets: 4.3 (churned) vs 1.0 (stayed).

## Limitations
The sample is tiny and synthetic, and contract, tenure and tickets move together. These patterns are hypotheses, not proof of what causes churn.
