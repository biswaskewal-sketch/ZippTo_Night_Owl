
import pandas as pd

# QUESTION 18: FINAL BUSINESS RECOMMENDATION

print("QUESTION 18: FINAL BUSINESS RECOMMENDATION")
print("------------------------------------------")

# Step 1: Load business results
results = pd.read_csv(
    "output/question_17_business_impact.csv"
)

results = results.set_index("experiment_group")

control = results.loc["control"]
treatment = results.loc["free_delivery"]

# Step 2: Compare per-user performance
metrics = [
    "orders_per_user",
    "gmv_per_user",
    "delivery_fee_per_user",
    "discount_per_user"
]

print("\nPER CUSTOMER COMPARISON")

for metric in metrics:

    control_value = control[metric]
    treatment_value = treatment[metric]

    difference = treatment_value - control_value

    print("\n", metric)
    print("Control:", round(control_value, 2))
    print("Free delivery:", round(treatment_value, 2))
    print("Difference:", round(difference, 2))

# Step 3: Estimate incremental financial impact
incremental_gmv = (
    treatment["gmv_per_user"]
    - control["gmv_per_user"]
)

additional_discount = (
    treatment["discount_per_user"]
    - control["discount_per_user"]
)

foregone_delivery_fee = (
    control["delivery_fee_per_user"]
    - treatment["delivery_fee_per_user"]
)

# This is not profit.
estimated_revenue_before_delivery_costs = (
    incremental_gmv
    - additional_discount
    - foregone_delivery_fee
)

print("\nINCREMENTAL ECONOMIC ANALYSIS")
print("--------------------------------")

print("Additional GMV per user:",
      round(incremental_gmv, 2))

print("Additional discount per user:",
      round(additional_discount, 2))

print("Foregone delivery fees per user:",
      round(foregone_delivery_fee, 2))

print("Revenue difference before delivery costs:",
      round(estimated_revenue_before_delivery_costs, 2))

# Step 4: Business interpretation
print("\nFINAL BUSINESS INTERPRETATION")
print("--------------------------------")

if incremental_gmv > 0:
    print("Free delivery increased GMV per assigned customer.")
else:
    print("Free delivery did not increase GMV per assigned customer.")

if estimated_revenue_before_delivery_costs > 0:
    print("Revenue improvement remains positive before delivery costs.")
else:
    print("Revenue improvement is not positive after these adjustments.")

print("\nIMPORTANT LIMITATION")
print("Profitability cannot be confirmed without")
print("delivery operating costs and contribution margins.")

# Step 5: Save recommendation metrics
summary = pd.DataFrame({
    "metric": [
        "Additional GMV per user",
        "Additional discount per user",
        "Foregone delivery fees per user",
        "Revenue difference before delivery costs"
    ],
    "value": [
        incremental_gmv,
        additional_discount,
        foregone_delivery_fee,
        estimated_revenue_before_delivery_costs
    ]
})

summary.to_csv(
    "output/question_18_final_recommendation.csv",
    index=False
)

print("\nQuestion 18 results saved successfully!")
