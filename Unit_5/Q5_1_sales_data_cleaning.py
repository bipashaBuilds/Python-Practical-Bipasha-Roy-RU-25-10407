# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04",
             "2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08",
             "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15"],
    "Region": ["North", "South", "East", "West", "North", "South", "East",
               "West", "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Food",
                 "Clothing", "Electronics", "Food", "Clothing", "Electronics",
                 "Food", "Clothing", "Electronics", "Food", "Clothing"],
    "Product": ["Phone", "Shirt", "Rice", "Headphones", "Wheat", "Jeans",
                "Laptop", "Oil", "Jacket", "Tablet", "Sugar", "Shoes",
                "Speaker", "Tea", "T-shirt"],
    "Units_Sold": [2, 5, 10, np.nan, 8, 4, 1, 6, 3, 2, 12, 5, 2, 7, 4],
    "Unit_Price": [15000, 800, 60, 2500, 45, 1200, 55000, 140, 1800,
                   22000, 50, 1600, 3000, 250, np.nan]
}

df = pd.DataFrame(data)

# Add two duplicate rows as required by the practical question.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)
df.to_csv("sales_data.csv", index=False)

print("--- ORIGINAL DATA ---")
print(df)

df = df.drop_duplicates()

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic creates the Total_Sales column.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\n--- CLEANED DATA ---")
print(df)

print("\nUsing loc:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

print("\nRegion-wise summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nCategory-wise summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive statistics:")
print(df.describe())

df.to_csv("cleaned_sales_data.csv", index=False)
print("\nCreated sales_data.csv and cleaned_sales_data.csv")
