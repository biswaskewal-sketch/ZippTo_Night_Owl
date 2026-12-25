
import pandas as pd

# ==========================================
# QUESTION 10: PEAK ORDERING ANALYSIS
# ==========================================

# Load cleaned transactions
df = pd.read_csv("output/cleaned_transactions.csv")

# Find order date/time column
possible_columns = [
    "order_time",
    "order_datetime",
    "order_date",
    "created_at",
    "timestamp"
]

date_column = next(
    (col for col in possible_columns if col in df.columns),
    None
)

if date_column is None:
    raise ValueError(
        "Order date/time column not found. Check df.columns."
    )

# Convert to datetime
df[date_column] = pd.to_datetime(
    df[date_column], errors="coerce"
)

# Remove missing dates
df = df.dropna(subset=[date_column]).copy()

# Extract hour and weekday
df["order_hour"] = df[date_column].dt.hour
df["order_day"] = df[date_column].dt.day_name()

# Count orders by hour
hourly_orders = df["order_hour"].value_counts().sort_index()

# Count orders by day
daily_orders = df["order_day"].value_counts()

# Identify peak hour and busiest day
peak_hour = hourly_orders.idxmax()
peak_hour_count = hourly_orders.max()

busiest_day = daily_orders.idxmax()
busiest_day_count = daily_orders.max()

# Display results
print("\nQUESTION 10: PEAK ORDERING ANALYSIS")
print("------------------------------------")

print("Peak ordering hour:", peak_hour)
print("Orders during peak hour:", peak_hour_count)

print("Busiest day:", busiest_day)
print("Orders on busiest day:", busiest_day_count)

print("\nHOURLY ORDER BREAKDOWN:")
print(hourly_orders)

print("\nDAILY ORDER BREAKDOWN:")
print(daily_orders)

# Save results
results = pd.DataFrame({
    "metric": [
        "Peak ordering hour",
        "Orders during peak hour",
        "Busiest day",
        "Orders on busiest day"
    ],
    "value": [
        peak_hour,
        peak_hour_count,
        busiest_day,
        busiest_day_count
    ]
})

results.to_csv(
    "output/question10_peak_ordering.csv",
    index=False
)

# Save detailed breakdowns
hourly_orders.to_csv(
    "output/question10_hourly_breakdown.csv"
)

daily_orders.to_csv(
    "output/question10_daily_breakdown.csv"
)

print("\nQuestion 10 results saved successfully!")
