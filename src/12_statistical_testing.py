
import pandas as pd
import numpy as np

# QUESTION 14: STATISTICAL SIGNIFICANCE TESTING

print("QUESTION 14: STATISTICAL TESTING")
print("--------------------------------")

# Step 1: Load customer-level experiment data
data = pd.read_csv(
    "output/question_12_customer_results.csv"
)

# Step 2: Validate customer assignments
print("\nDATA VALIDATION")

print("Total records:", len(data))
print("Unique customers:", data["customer_id"].nunique())

if data["customer_id"].duplicated().any():
    raise ValueError(
        "Duplicate customer assignments found!"
    )

if set(data["experiment_group"].unique()) != {
    "control", "free_delivery"
}:
    raise ValueError("Unexpected experiment groups!")

# Step 3: Separate experiment groups
control = data.loc[
    data["experiment_group"] == "control",
    "night_orders"
].to_numpy(dtype=float)

treatment = data.loc[
    data["experiment_group"] == "free_delivery",
    "night_orders"
].to_numpy(dtype=float)

# Step 4: Calculate observed difference
control_mean = np.mean(control)
treatment_mean = np.mean(treatment)

observed_difference = treatment_mean - control_mean

print("\nGROUP AVERAGES")
print("Control:", round(control_mean, 4))
print("Free delivery:", round(treatment_mean, 4))
print("Difference:", round(observed_difference, 4))

# Step 5: Bootstrap 95% confidence interval
rng = np.random.default_rng(42)

bootstrap_differences = []

for _ in range(10000):

    control_sample = rng.choice(
        control,
        size=len(control),
        replace=True
    )

    treatment_sample = rng.choice(
        treatment,
        size=len(treatment),
        replace=True
    )

    difference = (
        np.mean(treatment_sample)
        - np.mean(control_sample)
    )

    bootstrap_differences.append(difference)

lower_ci, upper_ci = np.percentile(
    bootstrap_differences,
    [2.5, 97.5]
)

print("\n95% CONFIDENCE INTERVAL")
print("Lower:", round(lower_ci, 4))
print("Upper:", round(upper_ci, 4))

# Step 6: Permutation test
combined = np.concatenate([control, treatment])

n_control = len(control)
permutation_results = []

for _ in range(10000):

    shuffled = rng.permutation(combined)

    shuffled_control = shuffled[:n_control]
    shuffled_treatment = shuffled[n_control:]

    difference = (
        np.mean(shuffled_treatment)
        - np.mean(shuffled_control)
    )

    permutation_results.append(difference)

permutation_results = np.array(permutation_results)

p_value = (
    np.sum(
        np.abs(permutation_results)
        >= abs(observed_difference)
    ) + 1
) / (len(permutation_results) + 1)

print("\nPERMUTATION TEST")
print("P-value:", round(p_value, 5))

# Step 7: Final interpretation
print("\nFINAL EXPERIMENT DECISION")

if p_value < 0.05 and lower_ci > 0:
    print("Statistically significant positive result.")

elif p_value < 0.05 and upper_ci < 0:
    print("Statistically significant negative result.")

else:
    print("No statistically significant difference.")

# Step 8: Save results
summary = pd.DataFrame({
    "metric": [
        "Control Mean",
        "Free Delivery Mean",
        "Observed Difference",
        "95% CI Lower",
        "95% CI Upper",
        "Permutation P-value"
    ],
    "value": [
        control_mean,
        treatment_mean,
        observed_difference,
        lower_ci,
        upper_ci,
        p_value
    ]
})

summary.to_csv(
    "output/question_14_statistical_results.csv",
    index=False
)

print("\nQuestion 14 results saved successfully!")
