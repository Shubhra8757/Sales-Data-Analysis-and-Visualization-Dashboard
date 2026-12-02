# ==========================================================
# SALES DASHBOARD DATA CLEANING & ANALYSIS
# ==========================================================

import pandas as pd
import os

# ==========================================================
# 1. LOAD DATASET
# ==========================================================

input_file = r"D:\Sales Dashboard\Dataset\Sales Dashboard.csv"

df = pd.read_csv(input_file)

print("=" * 60)
print("SALES DASHBOARD ANALYSIS")
print("=" * 60)

print("\nDataset Loaded Successfully")

print("Rows :", df.shape[0])
print("Columns :", df.shape[1])

# ==========================================================
# 2. DATA INFORMATION
# ==========================================================

print("\nDataset Information\n")

print(df.info())

print("\nMissing Values\n")

print(df.isnull().sum())

# ==========================================================
# 3. REMOVE DUPLICATES
# ==========================================================

duplicate_rows = df.duplicated().sum()

print("\nDuplicate Rows :", duplicate_rows)

df.drop_duplicates(inplace=True)

# ==========================================================
# 4. REMOVE MISSING VALUES
# ==========================================================

df.dropna(inplace=True)

# ==========================================================
# 5. CONVERT DATATYPE
# ==========================================================

df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

df.dropna(inplace=True)

# ==========================================================
# 6. FEATURE ENGINEERING
# ==========================================================

df["Year"] = df["Order_Date"].dt.year

df["Month"] = df["Order_Date"].dt.month_name()

df["Month_Number"] = df["Order_Date"].dt.month

df["Quarter"] = df["Order_Date"].dt.quarter

df["Weekday"] = df["Order_Date"].dt.day_name()

df["Profit_Margin"] = round((df["Profit"] / df["Sales"]) * 100, 2)

# ==========================================================
# 7. KPI
# ==========================================================

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_orders = df["Order_ID"].nunique()

total_quantity = df["Quantity"].sum()

average_order = round(total_sales / total_orders, 2)

profit_margin = round((total_profit / total_sales) * 100, 2)

print("\n================ KPIs ================")

print("Total Sales :", round(total_sales, 2))

print("Total Profit :", round(total_profit, 2))

print("Total Orders :", total_orders)

print("Total Quantity :", total_quantity)

print("Average Order Value :", average_order)

print("Profit Margin :", profit_margin, "%")

# ==========================================================
# 8. SALES BY REGION
# ==========================================================

print("\n=========== SALES BY REGION ===========")

print(df.groupby("Region")["Sales"].sum())

# ==========================================================
# 9. SALES BY CATEGORY
# ==========================================================

print("\n=========== SALES BY CATEGORY =========")

print(df.groupby("Category")["Sales"].sum())

# ==========================================================
# 10. SALES BY SEGMENT
# ==========================================================

print("\n=========== SALES BY SEGMENT ==========")

print(df.groupby("Segment")["Sales"].sum())

# ==========================================================
# 11. MONTHLY SALES
# ==========================================================

print("\n=========== MONTHLY SALES =============")

monthly_sales = df.groupby(
    ["Year", "Month_Number", "Month"]
)["Sales"].sum().reset_index()

monthly_sales = monthly_sales.sort_values(
    ["Year", "Month_Number"]
)

print(monthly_sales)

# ==========================================================
# 12. TOP 10 SALES
# ==========================================================

print("\n=========== TOP 10 SALES ==============")

print(df.sort_values("Sales", ascending=False).head(10))

# ==========================================================
# 13. TOP 10 PROFIT
# ==========================================================

print("\n=========== TOP 10 PROFIT =============")

print(df.sort_values("Profit", ascending=False).head(10))

# ==========================================================
# 14. SAVE CLEANED DATASET
# ==========================================================

output_file = r"D:\Sales Dashboard\Dataset\Sales Dashboard Cleaned.csv"

df.to_csv(output_file, index=False)

# ==========================================================
# 15. VERIFY FILE
# ==========================================================

print("\n=======================================")

if os.path.exists(output_file):
    print("Cleaned Dataset Saved Successfully")
    print("Location:")
    print(output_file)
else:
    print(" Failed to Save Dataset")

print("\nFinal Dataset Shape :", df.shape)

print("\nProgram Completed Successfully")