# Superstore Sales: Business Observations

**Dataset:** Superstore Sales (US), order lines from 3 Jan 2015 to 30 Dec 2018
**Scope:** 9,993 clean order lines · 5,009 orders · 793 customers · $2.30M sales · $286.4K profit (12.5% margin)
**Reproduce:** `python superstore_analysis.py ../data/superstore_sales.csv outputs` (run from `task1_superstore_eda/`)

---

## 1. Data preparation

| Step | What was found | Action |
|---|---|---|
| Structure check | 10,800 rows, but 806 were "null" in every order column | These turned out to be two **other tables appended under the Orders data**: *People* (4 regional managers) and *Returns* (800 rows, 296 unique returned orders). I split them out and joined them back as `Manager` and `Returned` columns instead of dropping them. |
| Missing values | 11 missing `Postal Code`, all for Burlington, Vermont | Filled with `05401` (Burlington's ZIP). Restored leading zeros on the other New England ZIPs, which had been read in as floats. |
| Duplicates | 1 exact duplicate order line (same values, different Row ID) | Removed |
| Dates | `Order Date` / `Ship Date` stored as `M/D/YYYY` text | Parsed to datetime; derived `Year-Month` (period), `Year` and `Ship Days` |
| Derived fields | — | `Profit Margin = Profit / Sales` |
| Validation | 0 nulls remain; 1,871 lines have negative profit (real losses, kept) | — |

Output files: `superstore_clean.csv`, plus aggregate tables `agg_by_*.csv`, `monthly_sales.csv` and `discount_levels.csv`.

---

## 2. Aggregate performance

### By category
| Category | Sales | Profit | Margin | Avg discount |
|---|---:|---:|---:|---:|
| Technology | $836.2K | $145.5K | **17.4%** | 13% |
| Furniture | $741.7K | $18.5K | **2.5%** | 17% |
| Office Supplies | $719.0K | $122.5K | **17.0%** | 16% |

### By region
| Region (manager) | Sales | Profit | Margin | Avg discount |
|---|---:|---:|---:|---:|
| West (Anna Andreadi) | $725.5K | $108.4K | 14.9% | 11% |
| East (Chuck Magee) | $678.5K | $91.5K | 13.5% | 15% |
| Central (Kelly Williams) | $501.2K | $39.7K | **7.9%** | **24%** |
| South (Cassandra Brandow) | $391.7K | $46.7K | 11.9% | 15% |

### By customer segment
| Segment | Sales | Profit | Margin |
|---|---:|---:|---:|
| Consumer | $1,161.4K | $134.1K | 11.5% |
| Corporate | $706.1K | $92.0K | 13.0% |
| Home Office | $429.4K | $60.3K | 14.1% |

![Profit by category and region](profit_category_region.png)

The full Category × Region × Segment breakdown (36 groups) is in `agg_by_category_region_segment.csv`.

---

## 3. Sales velocity

![Monthly sales velocity](monthly_sales_velocity.png)
![Seasonality by year](seasonality_by_year.png)

| Year | Sales | YoY growth | Profit | Margin |
|---|---:|---:|---:|---:|
| 2015 | $484.0K | — | $49.6K | 10.2% |
| 2016 | $470.5K | −2.8% | $61.6K | 13.1% |
| 2017 | $609.2K | +29.5% | $81.8K | 13.4% |
| 2018 | $733.2K | +20.4% | $93.4K | 12.7% |

---

## 4. Discount vs profit

![Discount vs profit](discount_vs_profit.png)

| Discount band | Lines | Avg margin | Total profit |
|---|---:|---:|---:|
| 0% | 4,798 | +34.0% | +$321.0K |
| 10–20% | 3,803 | +3% to +18% | +$100.8K |
| 30–80% | 1,392 | −12% to −183% | **−$135.4K** |

Discount and profit margin are strongly negatively correlated (r = −0.86 at the line level).

---

## 5. Key observations

1. **Discounts above 20% lose money almost every time.** 96.8% of lines discounted 30% or more are loss-making. Together they wipe out **$135K**, close to half of total profit. Every band from 30% upward has a negative average margin, so 20% looks like the practical break-even ceiling.

2. **Furniture is a high-volume, near-zero-profit category.** It brings in 32% of sales but only 6% of profit. *Tables* (−$17.7K, 26% average discount) and *Bookcases* (−$3.5K) are the loss drivers, and *Chairs* earns only 8.1%.

3. **Central's problem is discounting, not demand.** Central has the highest average discount (24%, against West's 11%) and the lowest margin (7.9%). Its Furniture discounts average 30% and Office Supplies 25%, about double other regions. Furniture in Central is the only category–region cell with a loss (−$2.9K). State level shows the same picture: Texas (−$25.7K) and Illinois (−$12.6K) are among the five worst states.

4. **Machines, and Binders at deep discounts, need pricing review.** Machines sell well ($189K) but average 31% discount for a 1.8% margin. Binders average 37% discount. They stay profitable overall only because their undiscounted lines earn so much.

5. **Copiers, Paper, Labels and Envelopes are the margin stars** (37–44%). Copiers make $55.6K profit, the most of any sub-category, from only 68 orders.

6. **Growth is strong and profit grew faster than sales.** Sales rose 51% from 2015 to 2018 and profit rose 89%. Order count grew 74%, so the growth comes from more orders, not bigger baskets.

7. **Seasonality is pronounced and predictable.** Q4 brings in 38% of annual sales and Q1 only 16%. September, November and December are reliable peaks; January and February are reliable troughs. The single best month was November 2018 ($118K). Month-over-month swings of ±50–200% are normal, so use the 3-month rolling average or year-over-year comparisons, not MoM, to judge momentum.

8. **Segments differ more in size than in profitability.** Consumer is half of all sales. Home Office is the smallest but has the best margin (14.1%), and discount levels are similar across segments (15–16%). Segment is a weaker profit lever than category or region.

9. **Returns matter.** 8% of order lines (296 orders, $180.5K of sales) were returned. Profit figures here are *before* returns, so true profit is lower.

---

## 6. Recommendations

- **Cap standard discounts at 20%.** Require approval above that, starting with Furniture and Machines.
- **Audit Central's discounting**, especially Furniture and Office Supplies in Texas and Illinois.
- **Reprice or rethink Tables and Bookcases.** Either raise the price floor or stop promoting them at a loss.
- **Plan inventory and staffing for Sep–Dec.** Push promotions (within the 20% cap) into the Jan–Feb trough.
- **Grow the high-margin lines.** Bundle Copiers, Paper and Accessories with lower-margin Technology purchases.
- **Next analysis:** profit net of returns, and customer-level lifetime value by segment.
