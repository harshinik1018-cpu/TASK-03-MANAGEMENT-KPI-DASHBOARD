# Rebuild Task 03 outputs from the supplied CSV files
# Install: pip install pandas openpyxl numpy
import pandas as pd
import numpy as np
raw = pd.read_csv("retail-sales-raw.csv")
df = raw.drop_duplicates().copy()
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df[df["date"].notna() & df["unit_price"].notna()].copy()
for c in ["region", "category"]:
    df[c] = df[c].astype(str).str.strip().str.replace(r"\\s+", " ", regex=True).str.title()
df["net_sales"] = np.where(df["returned"].eq(1), 0, df["quantity"] * df["unit_price"])
df["gross_profit"] = np.where(df["returned"].eq(1), 0, (df["unit_price"] - df["unit_cost"]) * df["quantity"])
df["margin_pct"] = np.where(df["net_sales"].ne(0), df["gross_profit"] / df["net_sales"], 0)
df["month"] = df["date"].dt.to_period("M").astype(str)
df["date"] = df["date"].dt.strftime("%Y-%m-%d")
df.to_csv("retail-sales-cleaned.csv", index=False)
print("Cleaned rows:", len(df))
print("Net sales:", df["net_sales"].sum())
print("Gross profit:", df["gross_profit"].sum())
