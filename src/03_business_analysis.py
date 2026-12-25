
import pandas as pd

# Load cleaned transactions
orders = pd.read_csv("output/cleaned_transactions.csv")

# Select delivered orders
delivered = orders[
    orders["status"] == "DELIVERED"
].copy()

# Count delivered orders
total_orders = len(delivered)

print("QUESTION 1")
print("Total delivered orders:", total_orders)



# ---------------------------------
# QUESTION 2: NET GMV BY CITY
# ---------------------------------

# Convert timestamps
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

# Launch date
launch_date = pd.Timestamp("2026-09-28")

# Get delivered orders since launch
delivered = orders[
    (orders["status"] == "DELIVERED") &
    (orders["created_at_ist"] >= launch_date)
].copy()

# Get refund transactions
refunds = orders[
    orders["status"] == "REFUNDED"
].copy()

# Link refunds to original orders
refunds["original_order_id"] = (
    refunds["order_id"].str.replace(
        r"-R$", "", regex=True
    )
)

# Keep refunds belonging to delivered orders since launch
refunds = refunds[
    refunds["original_order_id"].isin(
        delivered["order_id"]
    )
].copy()

# Calculate GMV by city
gmv_city = delivered.groupby("city")["gmv"].sum()

# Calculate refunds by original order's city
refunds = refunds.merge(
    delivered[["order_id", "city"]],
    left_on="original_order_id",
    right_on="order_id",
    suffixes=("_refund", "_original")
)

refund_city = refunds.groupby(
    "city_original"
)["gmv"].sum()

# Calculate net GMV
result = pd.DataFrame({
    "GMV": gmv_city,
    "Refunds": refund_city
}).fillna(0)

result["Net_GMV"] = (
    result["GMV"] + result["Refunds"]
)

# Rank cities
result = result.sort_values(
    "Net_GMV",
    ascending=False
)

print("\nQUESTION 2: NET GMV BY CITY")
print(result.round(2))

result.to_csv(
    "output/question2_net_gmv.csv"
)

print("Question 2 results saved successfully!")

total_orders = len(delivered)

result["Net_GMV"] = result["GMV"] + result["Refunds"]



# ---------------------------------
# QUESTION 3: SHARE OF NIGHT ORDERS
# ---------------------------------

# Get total delivered orders since launch
total_delivered = len(delivered)

# Select night orders (00:00 to 04:00)
night_orders = delivered[
    delivered["created_at_ist"].dt.hour < 4
].copy()

# Count night orders
total_night_orders = len(night_orders)

# Calculate percentage
night_share = (
    total_night_orders / total_delivered
) * 100

# Calculate day orders
day_orders = total_delivered - total_night_orders

day_share = (
    day_orders / total_delivered
) * 100

print("\nQUESTION 3: SHARE OF NIGHT ORDERS")
print("Total delivered orders:", total_delivered)
print("Night orders:", total_night_orders)
print("Day orders:", day_orders)
print("Night order share:", round(night_share, 2), "%")
print("Day order share:", round(day_share, 2), "%")

# Save results
q3_result = pd.DataFrame({
    "Category": ["Night", "Day"],
    "Orders": [total_night_orders, day_orders],
    "Share_Percentage": [night_share, day_share]
})

q3_result.to_csv(
    "output/question3_night_share.csv",
    index=False
)

print("Question 3 results saved successfully!")


# ---------------------------------
# QUESTION 4: AVERAGE ORDER VALUE
# ---------------------------------

# Calculate average GMV
night_aov = night_orders["gmv"].mean()
day_aov = day_orders["gmv"].mean() if isinstance(day_orders, pd.Series) else delivered[
    delivered["created_at_ist"].dt.hour >= 4
]["gmv"].mean()

print("\nQUESTION 4: AVERAGE ORDER VALUE")
print("Night AOV:", round(night_aov, 2))
print("Day AOV:", round(day_aov, 2))

# Save results
q4_result = pd.DataFrame({
    "Category": ["Night", "Day"],
    "Average_Order_Value": [night_aov, day_aov]
})

q4_result.to_csv(
    "output/question4_aov.csv",
    index=False
)

print("Question 4 results saved successfully!")


# ==========================================
# QUESTION 5: ON-TIME DELIVERY PERCENTAGE
# ==========================================

import pandas as pd

# Load cleaned delivered orders
df = pd.read_csv("output/cleaned_delivered_orders.csv")

# Convert delivery time columns into numeric values
df["promised_minutes"] = pd.to_numeric(
    df["promised_minutes"], errors="coerce"
)

df["delivered_minutes"] = pd.to_numeric(
    df["delivered_minutes"], errors="coerce"
)

# Keep orders with valid delivery time information
valid_orders = df.dropna(
    subset=["promised_minutes", "delivered_minutes"]
).copy()

# Calculate on-time and late orders
on_time_orders = valid_orders[
    valid_orders["delivered_minutes"] <= valid_orders["promised_minutes"]
]

late_orders = valid_orders[
    valid_orders["delivered_minutes"] > valid_orders["promised_minutes"]
]

# Calculate percentage
total_orders = len(valid_orders)
on_time_count = len(on_time_orders)
late_count = len(late_orders)

on_time_percentage = (
    (on_time_count / total_orders) * 100
    if total_orders > 0 else 0
)

# Display results
print("\nQUESTION 5: ON-TIME DELIVERY ANALYSIS")
print("--------------------------------------")
print("Total orders with valid timing:", total_orders)
print("On-time orders:", on_time_count)
print("Late orders:", late_count)
print("On-time delivery percentage:", round(on_time_percentage, 2), "%")

# Save results
results = pd.DataFrame({
    "metric": [
        "Total orders with valid timing",
        "On-time orders",
        "Late orders",
        "On-time delivery percentage"
    ],
    "value": [
        total_orders,
        on_time_count,
        late_count,
        round(on_time_percentage, 2)
    ]
})

results.to_csv(
    "output/question5_on_time_delivery.csv",
    index=False
)

print("\nQuestion 5 results saved successfully!")
