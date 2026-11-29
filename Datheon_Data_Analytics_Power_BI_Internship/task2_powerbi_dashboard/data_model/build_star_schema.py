"""Build a Power BI-ready star schema workbook from the cleaned Superstore data.
Usage: python build_star_schema.py superstore_clean.csv Superstore_StarSchema.xlsx
"""
import sys
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(src, dtype={"Postal Code": str}, parse_dates=["Order Date", "Ship Date"])

# DimCustomer: one row per customer (ID is unique)
dim_customer = (d[["Customer ID", "Customer Name", "Segment"]]
                .drop_duplicates().sort_values("Customer ID"))

# DimProduct: 32 Product IDs are reused for two different names, so add a surrogate key
dim_product = (d[["Product ID", "Product Name", "Category", "Sub-Category"]]
               .drop_duplicates().sort_values(["Category", "Sub-Category", "Product Name"])
               .reset_index(drop=True))
dim_product.insert(0, "ProductKey", dim_product.index + 1)

# DimGeography: postal code + city + state, with region and its manager
dim_geo = (d[["Postal Code", "City", "State", "Region", "Manager"]]
           .drop_duplicates().sort_values(["Region", "State", "City"]).reset_index(drop=True))
dim_geo.insert(0, "GeoKey", dim_geo.index + 1)

# DimDate: every day from 1 Jan of first year to 31 Dec of last year (no gaps)
dates = pd.date_range(f"{d['Order Date'].dt.year.min()}-01-01",
                      f"{d['Order Date'].dt.year.max()}-12-31", freq="D")
dim_date = pd.DataFrame({"Date": dates})
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Quarter"] = "Q" + dim_date["Date"].dt.quarter.astype(str)
dim_date["Month Number"] = dim_date["Date"].dt.month
dim_date["Month"] = dim_date["Date"].dt.strftime("%b")
dim_date["Year-Month"] = dim_date["Date"].dt.strftime("%Y-%m")
dim_date["Month Start"] = dim_date["Date"].values.astype("datetime64[M]")
dim_date["Weekday"] = dim_date["Date"].dt.strftime("%a")

# FactOrders: keys + numbers only
f = (d.merge(dim_product, on=["Product ID", "Product Name", "Category", "Sub-Category"])
      .merge(dim_geo, on=["Postal Code", "City", "State", "Region", "Manager"]))
assert len(f) == len(d)
fact = f[["Row ID", "Order ID", "Order Date", "Ship Date", "Ship Mode", "Customer ID",
          "ProductKey", "GeoKey", "Sales", "Quantity", "Discount", "Profit", "Returned"]] \
    .sort_values("Row ID")
fact["Returned"] = fact["Returned"].map({True: "Yes", False: "No"})

with pd.ExcelWriter(out, engine="openpyxl", datetime_format="yyyy-mm-dd") as xl:
    for name, t in [("FactOrders", fact), ("DimCustomer", dim_customer),
                    ("DimProduct", dim_product), ("DimGeography", dim_geo),
                    ("DimDate", dim_date)]:
        t.to_excel(xl, sheet_name=name, index=False)
        ws = xl.sheets[name]
        ws.freeze_panes = "A2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = max(
                10, min(40, max(len(str(c.value or "")) for c in col[:200]) + 2))
        print(f"{name}: {len(t):,} rows")
print("Total sales", round(fact.Sales.sum(), 2), "profit", round(fact.Profit.sum(), 2))
