
import pandas as pd

# ==========================================
# QUESTION 7: ORDER CANCELLATION ANALYSIS
# ==========================================

# Load cleaned transactions
df = pd.read_csv("output/cleaned_transactions.csv")

# Standardize order status
df["status"] = df["status"].astype(str).str.strip().str.upper()

# Calculate order counts
total_orders = len(df)

cancelled_orders = df[
    df["status"].isin(["CANCELLED", "CANCELED"])
]

delivered_orders = df[
    df["status"] == "DELIVERED"
]

cancelled_count = len(cancelled_orders)
delivered_count = len(delivered_orders)

# Calculate cancellation percentage
cancellation_percentage = (
    (cancelled_count / total_orders) * 100
    if total_orders > 0 else 0
)

# Display results
print("\nQUESTION 7: ORDER CANCELLATION ANALYSIS")
print("----------------------------------------")

print("Total orders:", total_orders)
print("Cancelled orders:", cancelled_count)
print("Delivered orders:", delivered_count)

print(
    "Cancellation percentage:",
    round(cancellation_percentage, 2), "%"
)

# Display status breakdown
print("\nORDER STATUS BREAKDOWN:")
print(df["status"].value_counts())

# Save results
results = pd.DataFrame({
    "metric": [
        "Total orders",
        "Cancelled orders",
        "Delivered orders",
        "Cancellation percentage"
    ],
    "value": [
        total_orders,
        cancelled_count,
        delivered_count,
        round(cancellation_percentage, 2)
    ]
})

results.to_csv(
    "output/question7_cancellation_analysis.csv",
    index=False
)

print("\nQuestion 7 results saved successfully!")

