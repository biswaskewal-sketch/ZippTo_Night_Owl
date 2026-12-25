
import pandas as pd

# QUESTION 16: CUSTOMER BEHAVIOUR ANALYSIS

print("QUESTION 16: CUSTOMER BEHAVIOUR ANALYSIS")
print("-----------------------------------------")

# Step 1: Load datasets
orders = pd.read_csv(
    "output/cleaned_transactions.csv"
)

experiment = pd.read_csv(
    "data/experiment_assignment.csv"
)

# Step 2: Convert dates
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

launch_date = pd.Timestamp("2026-09-28")

# Step 3: Select historical delivered orders
historical = orders[
    (orders["created_at_ist"] < launch_date) &
    (orders["status"] == "DELIVERED") &
    (orders["is_test"] == False)
].copy()

# Step 4: Calculate customer-level behaviour
customer_metrics = historical.groupby(
    "customer_id"
).agg(
    historical_orders=("order_id", "count"),
    historical_gmv=("gmv", "sum"),
    historical_night_orders=(
        "hour",
        lambda x: ((x >= 0) & (x < 4)).sum()
    )
).reset_index()

# Step 5: Calculate average order value
customer_metrics["historical_aov"] = (
    customer_metrics["historical_gmv"] /
    customer_metrics["historical_orders"]
)

# Step 6: Connect experiment groups
analysis = experiment.merge(
    customer_metrics,
    on="customer_id",
    how="left"
)

# Step 7: Fill missing historical activity
metric_columns = [
    "historical_orders",
    "historical_gmv",
    "historical_night_orders"
]

analysis[metric_columns] = (
    analysis[metric_columns].fillna(0)
)

analysis["historical_aov"] = (
    analysis["historical_aov"].fillna(0)
)

# Step 8: Group comparison
results = analysis.groupby(
    "experiment_group"
).agg(
    customers=("customer_id", "nunique"),
    avg_historical_orders=("historical_orders", "mean"),
    avg_historical_gmv=("historical_gmv", "mean"),
    avg_historical_aov=("historical_aov", "mean"),
    avg_historical_night_orders=(
        "historical_night_orders", "mean"
    )
)

# Step 9: Display results
print("\nCUSTOMER BEHAVIOUR COMPARISON")
print(results.round(3))

# Step 10: Save results
results.to_csv(
    "output/question_16_customer_behaviour.csv"
)

analysis.to_csv(
    "output/question_16_customer_level.csv",
    index=False
)

print("\nQuestion 16 results saved successfully!")
