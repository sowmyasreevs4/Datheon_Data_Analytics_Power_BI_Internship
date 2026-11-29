# Task 1 · Superstore Sales Exploratory Data Analysis

**Goal:** clean the Superstore Sales data, aggregate Sales & Profit by product category, region and customer segment, visualise sales velocity and the discount-profit relationship, and document business observations.

## Steps

| Step | What was done |
|---|---|
| 1. Load | Read `../data/superstore_sales.csv` (10,800 rows) |
| 2. Clean | Found 806 "null" rows: the appended People and Returns tables, which were split out and joined back as `Manager` and `Returned`. Filled 11 missing Postal Codes (Burlington, VT, 05401), removed 1 duplicate, fixed numeric types |
| 3. Dates | Parsed `Order Date` / `Ship Date` (`%m/%d/%Y`) and extracted `Year`, `Month`, `Year-Month` |
| 4. Aggregate | `groupby` / `pivot_table` for Sales, Profit, Margin % and Avg Discount by Category, Region, Segment, and all three combined |
| 5. Visualise | Monthly sales with a 3-month rolling average, month-over-month velocity, seasonality by year, discount-vs-profit scatter, margin by discount level, profit heatmap |
| 6. Document | [`outputs/business_observations.md`](outputs/business_observations.md) |

## Charts

| Monthly sales velocity | Discount vs profit |
|---|---|
| ![](outputs/monthly_sales_velocity.png) | ![](outputs/discount_vs_profit.png) |
| **Seasonality by year** | **Profit by category & region** |
| ![](outputs/seasonality_by_year.png) | ![](outputs/profit_category_region.png) |

## Files

- `superstore_eda.ipynb`: the analysis, step by step with explanations (outputs included)
- `superstore_analysis.py`: the same pipeline as one script: `python superstore_analysis.py ../data/superstore_sales.csv outputs`
- `outputs/`: charts and the business observations report
