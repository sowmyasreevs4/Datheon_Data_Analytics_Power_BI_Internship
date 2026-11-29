# Task 2 · Interactive Power BI Executive Sales & Profit Dashboard

A 3-page interactive dashboard built in **Power BI Desktop** on a star-schema model of the Superstore data.

## Data model (star schema)

| Table | Rows | Grain | Key |
|---|---|---|---|
| FactOrders | 9,993 | order line | ProductKey, Customer ID, GeoKey, Order Date |
| DimDate | 1,461 | calendar day 2015–2018 (marked as date table) | Date |
| DimCustomer | 793 | customer | Customer ID |
| DimProduct | 1,894 | product | ProductKey (surrogate) |
| DimGeography | 632 | postal code + city | GeoKey (includes Region Manager) |

All relationships are **one-to-many, single direction**, from each dimension to FactOrders. A surrogate `ProductKey` was needed because 32 Product IDs in the source are reused for two different products.

Power Query steps: promoted headers, set data types (dates, decimals), loaded the 5 tables.

## DAX measures

Total Sales, Total Profit, Profit Margin %, Total Orders, Sales LY, YoY Sales Growth %, YoY Sales Change, Avg Discount, Profit LY, YoY Profit Growth %. See [`dax_measures.md`](dax_measures.md).

## Report pages

**1. Executive Overview:** KPI cards (Sales, Profit, Margin %, Orders), monthly sales vs last year, YoY sales change waterfall.
![](screenshots/page-1.png)

**2. Regional Performance:** sales treemap by region and state, the 10 least profitable states, a margin matrix by region × segment, and a regional manager table.
![](screenshots/page-2.png)

**3. Product Profitability:** sub-category treemap, discount-vs-margin scatter, and a category × region profitability matrix with conditional formatting.
![](screenshots/page-3.png)

**Interactivity:** date-range, region and segment slicers synced across all pages; cross-filtering between visuals; Top N filter; drill-down.

## Files

- `superstore_dashboard.pbix`: open in Power BI Desktop
- `superstore_dashboard.pdf`: exported report
- `data_model/Superstore_StarSchema.xlsx`: the source tables loaded into Power BI
- `data_model/build_star_schema.py`: builds that workbook from the cleaned Task 1 data
