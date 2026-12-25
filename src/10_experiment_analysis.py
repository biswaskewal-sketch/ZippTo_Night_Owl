
import pandas as pd

# QUESTION 12: EXPERIMENT ANALYSIS

print("QUESTION 12: EXPERIMENT ANALYSIS")
print("----------------------------------")

# Step 1: Load datasets
orders = pd.read_csv("output/cleaned_transactions.csv")
experiment = pd.read_csv("data/experiment_assignment.csv")

# Step 2: Convert IST date into datetime
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

# Step 3: Filter delivered, non-test orders
orders = orders[
    (orders["status"] == "DELIVERED") &
    (orders["is_test"] == False)
].copy()

# Step 4: Filter orders since launch
launch_date = pd.Timestamp("2026-09-28")

orders = orders[
    orders["created_at_ist"] >= launch_date
].copy()

# Step 5: Select night orders (00:00 to 04:00 IST)
night_orders = orders[
    (orders["hour"] >= 0) &
    (orders["hour"] < 4)
].copy()

# Step 6: Count night orders per customer
customer_orders = (
    night_orders.groupby("customer_id")
    .size()
    .reset_index(name="night_orders")
)

# Step 7: Connect experiment users with night orders
experiment_data = experiment.merge(
    customer_orders,
    on="customer_id",
    how="left"
)

# Customers with zero night orders
experiment_data["night_orders"] = (
    experiment_data["night_orders"].fillna(0)
)

# Step 8: Calculate group results
results = experiment_data.groupby(
    "experiment_group"
).agg(
    assigned_users=("customer_id", "nunique"),
    total_night_orders=("night_orders", "sum")
)

results["night_orders_per_user"] = (
    results["total_night_orders"] /
    results["assigned_users"]
)

# Step 9: Get group values
free_orders = results.loc[
    "free_delivery", "night_orders_per_user"
]

control_orders = results.loc[
    "control", "night_orders_per_user"
]

# Step 10: Calculate percentage lift
lift = (
    (free_orders - control_orders) /
    control_orders
) * 100

# Step 11: Display results
print("\nEXPERIMENT RESULTS")
print(results)

print("\nFree-delivery orders per user:",
      round(free_orders, 4))

print("Control orders per user:",
      round(control_orders, 4))

print("Percentage lift:",
      round(lift, 2), "%")

# Step 12: Save results
results.to_csv(
    "output/question_12_experiment_results.csv"
)

experiment_data.to_csv(
    "output/question_12_customer_results.csv",
    index=False
)

print("\nQuestion 12 results saved successfully!")
