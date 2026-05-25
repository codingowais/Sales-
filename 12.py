import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("sales_data.csv")

# 2. Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Price"]

# 3. Monthly total revenue
monthly_revenue = df.groupby("Month")["Revenue"].sum()

# 4. Top-selling products
top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

# 5. Category-wise revenue
category_revenue = df.groupby("Category")["Revenue"].sum()

# 6. Line chart - Monthly sales trend
plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o', color='blue')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.grid(True)
plt.show()

# 7. Bar chart - Top products
plt.bar(top_products.index, top_products.values, color='orange')
plt.title("Top Selling Products by Revenue")
plt.ylabel("Revenue ($)")
plt.show()

# 8. Pie chart - Category revenue distribution
plt.pie(category_revenue, labels=category_revenue.index, autopct='%1.1f%%', colors=['lightblue', 'lightgreen'])
plt.title("Revenue by Category")
plt.show()

# 9. Growth calculation using NumPy
growth_rate = np.diff(monthly_revenue) / monthly_revenue[:-1] * 100
print("Monthly Growth Rate (%):", growth_rate)
