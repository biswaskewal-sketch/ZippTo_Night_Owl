
import pandas as pd

# ==========================================
# QUESTION 9: CUSTOMER ANALYSIS
# ==========================================

# Load cleaned transactions
df = pd.read_csv("output/cleaned_transactions.csv")

# Identify customer ID column
possible_columns = [
    "customer_id",
    "customerid",
    "user_id",
    "userid"
]

customer_column = next(
    (col for col in possible_columns if col in df.columns),
    None
)

if customer_column is None:
    raise ValueError(
        "Customer ID column not found. Check dataset columns."
    )

# Remove missing customer IDs
df = df.dropna(subset=[customer_column]).copy()

# Calculate customer order counts
customer_orders = df.groupby(customer_column).size()

# Calculate metrics
total_orders = len(df)
unique_customers = customer_orders.count()

average_orders = (
    total_orders / unique_customers
    if unique_customers > 0 else 0
)

repeat_customers = (customer_orders > 1).sum()

repeat_percentage = (
    (repeat_customers / unique_customers) * 100
    if unique_customers > 0 else 0
)

# Display results
print("\nQUESTION 9: CUSTOMER ANALYSIS")
print("--------------------------------")

print("Total orders:", total_orders)
print("Unique customers:", unique_customers)
print("Average orders per customer:", round(average_orders, 2))
print("Repeat customers:", repeat_customers)
print("Repeat customer percentage:", round(repeat_percentage, 2), "%")

# Save results
results = pd.DataFrame({
    "metric": [
        "Total orders",
        "Unique customers",
        "Average orders per customer",
        "Repeat customers",
        "Repeat customer percentage"
    ],
    "value": [
        total_orders,
        unique_customers,
        round(average_orders, 2),
        repeat_customers,
        round(repeat_percentage, 2)
    ]
})

results.to_csv(
    "output/question9_customer_analysis.csv",
    index=False
)

print("\nQuestion 9 results saved successfully!")

