import pandas as pd

sales_data = pd.read_csv("sales.csv")

print("Sales Data:")
print(sales_data)

print("\nTotal Sales by Category:")
print(sales_data.groupby("Category")["Sales"].sum())

print("\nTop 3 Selling Products:")
print(sales_data.sort_values(by="Sales", ascending=False).head(3))