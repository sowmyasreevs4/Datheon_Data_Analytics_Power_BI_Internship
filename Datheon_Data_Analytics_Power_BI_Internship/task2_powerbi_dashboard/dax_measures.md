# DAX Measures

All measures live in the `FactOrders` table.

## Core KPIs

```dax
Total Sales = SUM ( FactOrders[Sales] )
```
```dax
Total Profit = SUM ( FactOrders[Profit] )
```
```dax
Profit Margin % = DIVIDE ( [Total Profit], [Total Sales], 0 )
```
`DIVIDE` returns 0 instead of an error when sales are zero.

```dax
Total Orders = DISTINCTCOUNT ( FactOrders[Order ID] )
```
Counts unique orders, because one order can have several lines.

## Time intelligence

```dax
Sales LY = CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( DimDate[Date] ) )
```
```dax
YoY Sales Growth % = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
```
No fallback value, so the first year (2015) shows blank rather than a misleading 0%.

```dax
YoY Sales Change = [Total Sales] - [Sales LY]
```
```dax
Profit LY = CALCULATE ( [Total Profit], SAMEPERIODLASTYEAR ( DimDate[Date] ) )
```
```dax
YoY Profit Growth % = DIVIDE ( [Total Profit] - [Profit LY], [Profit LY] )
```

## Other

```dax
Avg Discount = AVERAGE ( FactOrders[Discount] )
```

## Validation (no filters)

| Measure | Value |
|---|---|
| Total Sales | $2,296,919 |
| Total Profit | $286,409 |
| Profit Margin % | 12.47% |
| Total Orders | 5,009 |
| YoY Sales Growth % (2018) | 20.4% |

These match the independent Python analysis in Task 1.
