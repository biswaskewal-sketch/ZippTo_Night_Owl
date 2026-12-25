import pandas as pd

# Load dataset
df = pd.read_csv("output/cleaned_transactions.csv")

# Convert GMV into numeric values
df["gmv"] = pd.to_numeric(df["gmv"], errors="coerce")

# Convert date column
df["created_at_ist"] = pd.to_datetime(
    df["created_at_ist"], errors="coerce"
)

# Keep only delivered orders
delivered = df[df["status"].str.upper() == "DELIVERED"].copy()

# Remove rows with missing revenue or date
delivered = delivered.dropna(subset=["gmv", "created_at_ist"])

# Calculate total revenue and average order value
total_revenue = delivered["gmv"].sum()
total_orders = len(delivered)
average_revenue = total_revenue / total_orders

# Revenue by date
delivered["order_date"] = delivered["created_at_ist"].dt.date

daily_revenue = (
    delivered.groupby("order_date")["gmv"]
    .sum()
    .sort_values(ascending=False)
)

# Highest revenue-generating date
highest_revenue_date = daily_revenue.idxmax()
highest_revenue = daily_revenue.max()

# Revenue by weekday
delivered["day_name"] = delivered["created_at_ist"].dt.day_name()

weekday_revenue = (
    delivered.groupby("day_name")["gmv"]
    .sum()
    .sort_values(ascending=False)
)

# Display results
print("QUESTION 11: REVENUE ANALYSIS")
print("--------------------------------")
print(f"Total delivered orders: {total_orders}")
print(f"Total revenue (GMV): Rs. {total_revenue:.2f}")
print(f"Average revenue per order: Rs. {average_revenue:.2f}")
print(f"Highest revenue date: {highest_revenue_date}")
print(f"Revenue on highest date: Rs. {highest_revenue:.2f}")

print("\nRevenue by weekday:")
print(weekday_revenue)

# Save results
daily_revenue.to_csv("output/question11_daily_revenue.csv")
weekday_revenue.to_csv("output/question11_weekday_revenue.csv")

summary = pd.DataFrame({
    "Metric": [
        "Total delivered orders",
        "Total revenue (GMV)",
        "Average revenue per order",
        "Highest revenue date",
        "Revenue on highest date"
    ],
    "Value": [
        total_orders,
        total_revenue,
        average_revenue,
        str(highest_revenue_date),
        highest_revenue
    ]
})

summary.to_csv("output/question11_revenue_summary.csv", index=False)

print("\nQuestion 11 results saved successfully!")
