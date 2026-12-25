
import pandas as pd

# ==========================================
# QUESTION 8: REFUND ANALYSIS
# ==========================================

# Load cleaned transactions
df = pd.read_csv("output/cleaned_transactions.csv")

# Standardize status
df["status"] = df["status"].astype(str).str.strip().str.upper()

# Calculate order counts
total_orders = len(df)

refunded_orders = df[df["status"] == "REFUNDED"]

refund_count = len(refunded_orders)

# Calculate refund percentage
refund_percentage = (
    (refund_count / total_orders) * 100
    if total_orders > 0 else 0
)

# Display results
print("\nQUESTION 8: REFUND ANALYSIS")
print("----------------------------")

print("Total orders:", total_orders)
print("Refunded orders:", refund_count)
print("Refund percentage:", round(refund_percentage, 2), "%")

# Check for an amount column
amount_columns = ["refund_amount", "amount", "order_amount"]

for column in amount_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

        total_refund_amount = refunded_orders[column].sum()

        print(
            "Total refund amount:",
            round(total_refund_amount, 2)
        )
        print("Amount column used:", column)
        break

# Save results
results = pd.DataFrame({
    "metric": [
        "Total orders",
        "Refunded orders",
        "Refund percentage"
    ],
    "value": [
        total_orders,
        refund_count,
        round(refund_percentage, 2)
    ]
})

results.to_csv(
    "output/question8_refund_analysis.csv",
    index=False
)

print("\nQuestion 8 results saved successfully!")

