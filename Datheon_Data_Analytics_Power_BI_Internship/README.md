# Datheon Data Analytics & Power BI Internship

Two completed projects on the **Superstore Sales** dataset: a Python exploratory analysis (Task 1) and an interactive Power BI executive dashboard (Task 2).

| Task | Project | Tools | Folder |
|---|---|---|---|
| 1 | Superstore Sales EDA: cleaning, aggregation, sales velocity, discount vs profit | Python, Pandas, Matplotlib, Seaborn, Jupyter | [`task1_superstore_eda/`](task1_superstore_eda/) |
| 2 | Interactive Executive Sales & Profit Dashboard (3 pages) | Power BI Desktop, Power Query, DAX | [`task2_powerbi_dashboard/`](task2_powerbi_dashboard/) |

![Executive Overview page](task2_powerbi_dashboard/screenshots/page-1.png)

## Key findings

- **$2.30M sales, $286K profit, 12.5% margin** across 5,009 orders (2015–2018). Sales grew 52% from 2015 to 2018, and profit grew 89%.
- **Discounts above 20% lose money.** About 97% of order lines discounted 30% or more are loss-making, totalling about −$135K.
- **Furniture** is 32% of sales but only 6% of profit. **Tables** (−$17.7K) and **Bookcases** are the loss-makers.
- **Central region** (manager Kelly Williams) has the lowest margin (7.9%) and the highest average discount (24% vs 11% in the West). **Texas** is the least profitable state (−$25.7K).
- **Strong seasonality:** Q4 brings in about 38% of annual sales, and Jan–Feb are the troughs.

Full write-up: [`task1_superstore_eda/outputs/business_observations.md`](task1_superstore_eda/outputs/business_observations.md)

## Repository structure

```
├── README.md
├── requirements.txt
├── data/
│   └── superstore_sales.csv              # raw dataset (Orders + appended People/Returns tables)
├── task1_superstore_eda/
│   ├── README.md
│   ├── superstore_eda.ipynb              # step-by-step analysis notebook (with outputs)
│   ├── superstore_analysis.py            # reproducible pipeline script
│   └── outputs/
│       ├── business_observations.md      # findings & recommendations
│       └── *.png                         # charts
└── task2_powerbi_dashboard/
    ├── README.md
    ├── superstore_dashboard.pbix         # Power BI report (open in Power BI Desktop)
    ├── superstore_dashboard.pdf          # exported report
    ├── dax_measures.md                   # all DAX measures, explained
    ├── data_model/
    │   ├── Superstore_StarSchema.xlsx    # star-schema tables loaded into Power BI
    │   └── build_star_schema.py          # script that builds the star schema
    └── screenshots/                      # one PNG per report page
```

## How to run

```bash
pip install -r requirements.txt

# Task 1: notebook
cd task1_superstore_eda
jupyter notebook superstore_eda.ipynb

# Task 1: or the script (writes charts + tables to outputs/)
python superstore_analysis.py ../data/superstore_sales.csv outputs

# Task 2: rebuild the star-schema workbook from the cleaned data
python ../task2_powerbi_dashboard/data_model/build_star_schema.py outputs/superstore_clean.csv star.xlsx
```

Open `task2_powerbi_dashboard/superstore_dashboard.pbix` in **Power BI Desktop** (Windows) to explore the dashboard interactively.

## Data note

The source CSV contains the **Orders** table with the **People** (regional managers) and **Returns** tables appended below it. The cleaning step separates these and joins them back as `Manager` and `Returned` columns, instead of dropping them as nulls.
