
import pandas as pd
import numpy as np

# QUESTION 17: BUSINESS IMPACT ANALYSIS

print("QUESTION 17: BUSINESS IMPACT ANALYSIS")
print("-------------------------------------")

# Step 1: Load datasets
orders = pd.read_csv(
    "output/cleaned_transactions.csv"
)

experiment = pd.read_csv(
    "data/experiment_assignment.csv"
)

# Step 2: Convert date
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

# Step 3: Select eligible night orders
night_orders = orders[
    (orders["created_at_ist"] >= "2026-09-28") &
    (orders["status"] == "DELIVERED") &
    (orders["is_test"] == False) &
    (orders["hour"] >= 0) &
    (orders["hour"] < 4)
].copy()

# Step 4: Connect orders to experiment groups
experiment_orders = night_orders.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

print("\nMatched night orders:", len(experiment_orders))

# Step 5: Aggregate group performance
results = experiment_orders.groupby(
    "experiment_group"
).agg(
    delivered_night_orders=("order_id", "count"),
    night_gmv=("gmv", "sum"),
    total_delivery_fees=("delivery_fee", "sum"),
    total_discounts=("discount", "sum")
)

# Step 6: Include all assigned customers
assigned_users = experiment.groupby(
    "experiment_group"
)["customer_id"].nunique()

results["assigned_users"] = assigned_users

# Step 7: Calculate business metrics
results["orders_per_user"] = (
    results["delivered_night_orders"] /
    results["assigned_users"]
)

results["gmv_per_user"] = (
    results["night_gmv"] /
    results["assigned_users"]
)

results["aov"] = (
    results["night_gmv"] /
    results["delivered_night_orders"]
)

results["delivery_fee_per_user"] = (
    results["total_delivery_fees"] /
    results["assigned_users"]
)

results["discount_per_user"] = (
    results["total_discounts"] /
    results["assigned_users"]
)

# Step 8: Display results
print("\nBUSINESS IMPACT RESULTS")
print(results.round(2))

# Step 9: Calculate treatment lift
control = results.loc["control"]
treatment = results.loc["free_delivery"]

print("\nTREATMENT IMPACT")
print("----------------")

for metric in [
    "orders_per_user",
    "gmv_per_user",
    "aov",
    "delivery_fee_per_user",
    "discount_per_user"
]:

    control_value = control[metric]
    treatment_value = treatment[metric]

    if control_value != 0:
        lift = (
            (treatment_value - control_value)
            / control_value
        ) * 100

        print(
            metric,
            "lift:",
            round(lift, 2),
            "%"
        )

# Step 10: Save results
results.to_csv(
    "output/question_17_business_impact.csv"
)

print("\nQuestion 17 results saved successfully!")
