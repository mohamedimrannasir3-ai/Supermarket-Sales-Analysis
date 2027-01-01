import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

==========================================

SUPERMARKET SALES ANALYSIS

==========================================

print("=" * 50)
print("SUPERMARKET SALES ANALYSIS")
print("=" * 50)

Create sample supermarket dataset

data = {
"Invoice_ID": range(1001, 1021),
"Branch": [
"A", "B", "C", "A", "B", "C", "A", "B", "C", "A",
"B", "C", "A", "B", "C", "A", "B", "C", "A", "B"
],
"Product_Line": [
"Food", "Electronics", "Fashion", "Food", "Health",
"Fashion", "Electronics", "Food", "Health", "Fashion",
"Food", "Electronics", "Health", "Fashion", "Food",
"Electronics", "Health", "Food", "Fashion", "Electronics"
],
"Quantity": [
5, 3, 4, 6, 2, 7, 3, 8, 4, 5,
6, 2, 3, 4, 7, 5, 2, 6, 3, 4
],
"Unit_Price": [
20, 150, 50, 30, 100, 40, 200, 25, 80, 60,
35, 180, 90, 45, 20, 160, 110, 30, 55, 140
],
"Payment": [
"Cash", "Card", "Online", "Cash", "Online",
"Card", "Cash", "Online", "Card", "Cash",
"Online", "Card", "Cash", "Online", "Card",
"Cash", "Online", "Card", "Cash", "Online"
]
}

df = pd.DataFrame(data)

Calculate total sales

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

Display dataset

print("\nFirst Five Records:")
print(df.head())

Dataset information

print("\nDataset Information:")
print(df.info())

Statistical summary

print("\nStatistical Summary:")
print(df.describe())

Total sales

total_sales = df["Total_Sales"].sum()

print("\nTotal Sales:", total_sales)

Average sales

print("Average Sales:", df["Total_Sales"].mean())

Total quantity sold

print("Total Quantity Sold:", df["Quantity"].sum())

Sales by branch

print("\nSales by Branch:")
print(df.groupby("Branch")["Total_Sales"].sum())

Sales by product line

print("\nSales by Product Line:")
print(df.groupby("Product_Line")["Total_Sales"].sum())

Sales by payment method

print("\nSales by Payment Method:")
print(df.groupby("Payment")["Total_Sales"].sum())

Best selling product category

best_category = df.groupby(
"Product_Line"
)["Total_Sales"].sum().idxmax()

print("\nBest Performing Product Category:", best_category)

Best performing branch

best_branch = df.groupby(
"Branch"
)["Total_Sales"].sum().idxmax()

print("Best Performing Branch:", best_branch)

==========================================

DATA VISUALIZATION

==========================================

1. Sales by Branch

plt.figure(figsize=(7, 5))
df.groupby("Branch")["Total_Sales"].sum().plot(kind="bar")
plt.title("Total Sales by Branch")
plt.xlabel("Branch")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_branch.png")
plt.show()

2. Sales by Product Line

plt.figure(figsize=(8, 5))
df.groupby("Product_Line")["Total_Sales"].sum().plot(kind="bar")
plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()

3. Payment Method Distribution

plt.figure(figsize=(7, 5))
df["Payment"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("payment_distribution.png")
plt.show()

4. Quantity Sold Distribution

plt.figure(figsize=(7, 5))
plt.hist(df["Quantity"], bins=6)
plt.title("Quantity Sold Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("quantity_distribution.png")
plt.show()

==========================================

FINAL REPORT

==========================================

print("\n" + "=" * 50)
print("SUPERMARKET SALES ANALYSIS COMPLETED")
print("=" * 50)

print("Total Sales:", total_sales)
print("Average Sales:", round(df["Total_Sales"].mean(), 2))
print("Best Branch:", best_branch)
print("Best Product Category:", best_category)

print("\nAll analysis completed successfully!")
