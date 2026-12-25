
import pandas as pd

# QUESTION 13: EXPERIMENT READOUT

print("QUESTION 13: EXPERIMENT READOUT")
print("--------------------------------")

# Step 1: Load experiment results
results = pd.read_csv(
    "output/question_12_experiment_results.csv",
    index_col="experiment_group"
)

# Step 2: Display results
print("\nExperiment Group Results:")
print(results)

# Step 3: Extract group values
free_orders = results.loc[
    "free_delivery", "night_orders_per_user"
]

control_orders = results.loc[
    "control", "night_orders_per_user"
]

# Step 4: Calculate difference
difference = free_orders - control_orders

# Step 5: Calculate percentage lift
lift = (difference / control_orders) * 100

# Step 6: Display readout
print("\nEXPERIMENT READOUT")
print("------------------")

print("Free Delivery Group:",
      round(free_orders, 4))

print("Control Group:",
      round(control_orders, 4))

print("Absolute Difference:",
      round(difference, 4))

print("Percentage Lift:",
      round(lift, 2), "%")

# Step 7: Save results
readout = pd.DataFrame({
    "metric": [
        "Free Delivery Orders Per User",
        "Control Orders Per User",
        "Absolute Difference",
        "Percentage Lift"
    ],
    "value": [
        free_orders,
        control_orders,
        difference,
        lift
    ]
})

readout.to_csv(
    "output/question_13_experiment_readout.csv",
    index=False
)

print("\nQuestion 13 results saved successfully!")
