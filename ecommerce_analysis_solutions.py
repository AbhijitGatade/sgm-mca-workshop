"""
E-Commerce Data Analysis – MCA Workshop
Install: pip install pandas matplotlib seaborn
Keep this script in the same folder as ecommerce_orders_dataset.csv.
Run: python ecommerce_analysis_solutions.py
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data and create analysis columns
df = pd.read_csv("ecommerce_orders_dataset.csv")
df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["GrossAmount"] = df["Quantity"] * df["UnitPrice"]
df["DiscountAmount"] = df["GrossAmount"] * df["DiscountPct"] / 100
df["NetRevenue"] = df["GrossAmount"] - df["DiscountAmount"]
sales = df[df["OrderStatus"] != "Cancelled"].copy()
sns.set_theme(style="whitegrid")

# Q1. Inspect first five rows, shape, columns and data types.
print("\\nQ1: Dataset overview")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# Q2. Find missing values and duplicate order IDs.
print("\\nQ2: Data quality")
print("Missing values:\\n", df.isnull().sum())
print("Duplicate OrderIDs:", df["OrderID"].duplicated().sum())

# Q3. Calculate order count, unique customers, units sold and net revenue.
print("\\nQ3: Business KPIs")
print("Order records:", df["OrderID"].nunique())
print("Unique customers:", df["CustomerID"].nunique())
print("Units sold (excluding cancelled):", sales["Quantity"].sum())
print("Net revenue (excluding cancelled):", round(sales["NetRevenue"].sum(), 2))

# Q4. Category-wise net revenue; display a bar chart.
category_revenue = sales.groupby("ProductCategory")["NetRevenue"].sum().sort_values(ascending=False)
print("\\nQ4: Category revenue\\n", category_revenue)
plt.figure(figsize=(9,5))
sns.barplot(x=category_revenue.index, y=category_revenue.values)
plt.title("Net Revenue by Product Category")
plt.xlabel("Category"); plt.ylabel("Net Revenue (INR)")
plt.xticks(rotation=25, ha="right"); plt.tight_layout(); plt.show()

# Q5. Top 10 products by quantity sold.
top_products = sales.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(10)
print("\\nQ5: Top products\\n", top_products)
plt.figure(figsize=(9,5))
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top 10 Products by Quantity Sold")
plt.xlabel("Units Sold"); plt.ylabel("Product")
plt.tight_layout(); plt.show()

# Q6. Monthly net revenue trend.
monthly = sales.set_index("OrderDate").resample("MS")["NetRevenue"].sum()
print("\\nQ6: Monthly revenue\\n", monthly)
plt.figure(figsize=(10,5))
sns.lineplot(x=monthly.index, y=monthly.values, marker="o")
plt.title("Monthly Net Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Net Revenue (INR)")
plt.xticks(rotation=30); plt.tight_layout(); plt.show()

# Q7. Compare order count and revenue by payment method.
payment = sales.groupby("PaymentMethod").agg(
    Orders=("OrderID","nunique"), NetRevenue=("NetRevenue","sum")
).sort_values("NetRevenue",ascending=False)
print("\\nQ7: Payment analysis\\n", payment)
plt.figure(figsize=(9,5))
sns.barplot(data=payment.reset_index(), x="PaymentMethod", y="NetRevenue")
plt.title("Net Revenue by Payment Method")
plt.xlabel("Payment Method"); plt.ylabel("Net Revenue (INR)")
plt.xticks(rotation=25,ha="right"); plt.tight_layout(); plt.show()

# Q8. Top 10 cities by net revenue.
city_revenue = sales.groupby("City")["NetRevenue"].sum().sort_values(ascending=False).head(10)
print("\\nQ8: City revenue\\n", city_revenue)
plt.figure(figsize=(9,5))
sns.barplot(x=city_revenue.values, y=city_revenue.index)
plt.title("Cities by Net Revenue")
plt.xlabel("Net Revenue (INR)"); plt.ylabel("City")
plt.tight_layout(); plt.show()

# Q9. Order status distribution using Seaborn countplot.
print("\\nQ9: Order status counts\\n", df["OrderStatus"].value_counts())
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="OrderStatus", order=df["OrderStatus"].value_counts().index)
plt.title("Order Count by Status")
plt.xlabel("Order Status"); plt.ylabel("Number of Orders")
plt.tight_layout(); plt.show()

# Q10. Explore numeric relationships using scatter plot and correlation heatmap.
plt.figure(figsize=(9,5))
sns.scatterplot(data=sales, x="UnitPrice", y="NetRevenue",
                hue="ProductCategory", size="Quantity", sizes=(30,160))
plt.title("Unit Price vs Net Revenue")
plt.xlabel("Unit Price (INR)"); plt.ylabel("Net Revenue (INR)")
plt.tight_layout(); plt.show()

numeric = sales[["Age","Quantity","UnitPrice","DiscountPct","ShippingDays","NetRevenue"]].corr(numeric_only=True)
plt.figure(figsize=(8,6))
sns.heatmap(numeric, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout(); plt.show()

print("\\nAnalysis completed.")
