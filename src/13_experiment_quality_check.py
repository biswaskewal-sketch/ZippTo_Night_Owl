
import pandas as pd
import numpy as np

# QUESTION 15: EXPERIMENT QUALITY CHECK

print("QUESTION 15: EXPERIMENT QUALITY CHECK")
print("--------------------------------------")

# Step 1: Load datasets
experiment = pd.read_csv(
    "data/experiment_assignment.csv"
)

orders = pd.read_csv(
    "output/cleaned_transactions.csv"
)

# Step 2: Check assignment quality
print("\n1. ASSIGNMENT VALIDATION")

print("Total assignments:", len(experiment))
print("Unique customers:", experiment["customer_id"].nunique())

print("Missing customer IDs:",
      experiment["customer_id"].isna().sum())

print("Duplicate assignments:",
      experiment["customer_id"].duplicated().sum())

print("\nGroup distribution:")
print(experiment["experiment_group"].value_counts())

# Step 3: Check assignment dates
experiment["assigned_at"] = pd.to_datetime(
    experiment["assigned_at"]
)

print("\nAssignment dates:")
print(experiment["assigned_at"].value_counts())

# Step 4: Check group proportions
group_counts = experiment["experiment_group"].value_counts()

total = len(experiment)

for group, count in group_counts.items():
    print(
        group,
        "share:",
        round(count / total * 100, 2),
        "%"
    )

# Step 5: Calculate pre-experiment customer activity
print("\n2. PRE-EXPERIMENT BALANCE CHECK")

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

orders["is_test"] = (
    orders["is_test"]
    .astype(str)
    .str.lower()
    .isin(["true", "1", "yes"])
)

launch_date = pd.Timestamp("2026-09-28")

previous_orders = orders[
    (orders["created_at_ist"] < launch_date) &
    (orders["status"] == "DELIVERED") &
    (~orders["is_test"])
].copy()

# Count previous orders per customer
customer_history = (
    previous_orders.groupby("customer_id")
    .size()
    .reset_index(name="previous_orders")
)

# Connect previous activity with experiment groups
balance_data = experiment.merge(
    customer_history,
    on="customer_id",
    how="left"
)

balance_data["previous_orders"] = (
    balance_data["previous_orders"].fillna(0)
)

# Step 6: Compare historical activity
balance = balance_data.groupby(
    "experiment_group"
).agg(
    assigned_users=("customer_id", "nunique"),
    average_previous_orders=("previous_orders", "mean"),
    median_previous_orders=("previous_orders", "median")
)

print("\nHistorical customer activity:")
print(balance)

# Step 7: Calculate standardized mean difference
control = balance_data.loc[
    balance_data["experiment_group"] == "control",
    "previous_orders"
]

treatment = balance_data.loc[
    balance_data["experiment_group"] == "free_delivery",
    "previous_orders"
]

pooled_sd = np.sqrt(
    (control.var(ddof=1) + treatment.var(ddof=1)) / 2
)

if pooled_sd > 0:
    smd = (
        treatment.mean() - control.mean()
    ) / pooled_sd
else:
    smd = 0.0

print("\nStandardized Mean Difference:",
      round(smd, 4))

print("Absolute SMD:",
      round(abs(smd), 4))

if abs(smd) < 0.1:
    print("Historical order activity appears well balanced.")
else:
    print("Historical order activity may be imbalanced.")

# Step 8: Save results
balance.to_csv(
    "output/question_15_group_balance.csv"
)

balance_data.to_csv(
    "output/question_15_customer_quality.csv",
    index=False
)

print("\nQuestion 15 results saved successfully!")
