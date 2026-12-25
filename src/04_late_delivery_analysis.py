
import pandas as pd

# ==========================================
# QUESTION 6: LATE DELIVERY ANALYSIS
# ==========================================

# Load cleaned dataset
df = pd.read_csv("output/cleaned_delivered_orders.csv")

# Convert columns into numeric format
df["promised_minutes"] = pd.to_numeric(
    df["promised_minutes"], errors="coerce"
)

df["delivered_minutes"] = pd.to_numeric(
    df["delivered_minutes"], errors="coerce"
)

# Remove missing delivery times
df = df.dropna(
    subset=["promised_minutes", "delivered_minutes"]
).copy()

# Calculate delivery delay
df["delay_minutes"] = (
    df["delivered_minutes"] - df["promised_minutes"]
)

# Select only late orders
late_orders = df[df["delay_minutes"] > 0]

# Calculate results
total_late_orders = len(late_orders)

if total_late_orders > 0:
    average_delay = late_orders["delay_minutes"].mean()
    maximum_delay = late_orders["delay_minutes"].max()
    minimum_delay = late_orders["delay_minutes"].min()
else:
    average_delay = 0
    maximum_delay = 0
    minimum_delay = 0

# Display results
print("\nQUESTION 6: LATE DELIVERY ANALYSIS")
print("-----------------------------------")

print("Total late orders:", total_late_orders)
print("Average delay:", round(average_delay, 2), "minutes")
print("Maximum delay:", round(maximum_delay, 2), "minutes")
print("Minimum delay:", round(minimum_delay, 2), "minutes")

# Save results
results = pd.DataFrame({
    "metric": [
        "Total late orders",
        "Average delay",
        "Maximum delay",
        "Minimum delay"
    ],
    "value": [
        total_late_orders,
        round(average_delay, 2),
        round(maximum_delay, 2),
        round(minimum_delay, 2)
    ]
})

results.to_csv(
    "output/question6_late_delivery.csv",
    index=False
)

print("\nQuestion 6 results saved successfully!")
