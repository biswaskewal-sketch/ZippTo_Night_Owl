
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
CHART_DIR = BASE_DIR / "reports" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)


def load_csv(filename):
    return pd.read_csv(OUTPUT_DIR / filename)


def get_value(df, column, key, value_column):
    return float(
        df.loc[df[column] == key, value_column].iloc[0]
    )


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print("Created:", filename)


# ----------------------------------
# CHART 1: DAY VS NIGHT ORDERS
# ----------------------------------

orders = load_csv("question3_night_share.csv")

plt.figure(figsize=(8, 5))
plt.bar(
    orders["Category"],
    orders["Orders"]
)

plt.title("Day vs Night Order Distribution")
plt.xlabel("Order Category")
plt.ylabel("Number of Orders")

save_chart("01_day_vs_night_orders.png")


# ----------------------------------
# CHART 2: DAY VS NIGHT AOV
# ----------------------------------

aov = load_csv("question4_aov.csv")

plt.figure(figsize=(8, 5))
plt.bar(
    aov["Category"],
    aov["Average_Order_Value"]
)

plt.title("Average Order Value: Day vs Night")
plt.xlabel("Order Category")
plt.ylabel("Average Order Value (₹)")

save_chart("02_day_vs_night_aov.png")


# ----------------------------------
# CHART 3: DELIVERY PERFORMANCE
# ----------------------------------

delivery = load_csv("question5_on_time_delivery.csv")

on_time = get_value(
    delivery, "metric", "On-time orders", "value"
)

late = get_value(
    delivery, "metric", "Late orders", "value"
)

plt.figure(figsize=(7, 5))
plt.pie(
    [on_time, late],
    labels=["On-time", "Late"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Delivery Performance")
save_chart("03_delivery_performance.png")


# ----------------------------------
# CHART 4: CANCELLATION VS REFUNDS
# ----------------------------------

cancellation = load_csv(
    "question7_cancellation_analysis.csv"
)

refund = load_csv(
    "question8_refund_analysis.csv"
)

cancel_rate = get_value(
    cancellation, "metric",
    "Cancellation percentage", "value"
)

refund_rate = get_value(
    refund, "metric",
    "Refund percentage", "value"
)

plt.figure(figsize=(8, 5))

plt.bar(
    ["Cancellation Rate", "Refund Rate"],
    [cancel_rate, refund_rate]
)

plt.title("Cancellation and Refund Analysis")
plt.ylabel("Percentage (%)")

save_chart("04_cancellation_refund.png")


# ----------------------------------
# CHART 5: FREE DELIVERY EXPERIMENT
# ----------------------------------

experiment = load_csv(
    "question_12_experiment_results.csv"
)

plt.figure(figsize=(8, 5))

plt.bar(
    experiment["experiment_group"],
    experiment["night_orders_per_user"]
)

plt.title("Impact of Free Delivery on Night Orders")
plt.xlabel("Experiment Group")
plt.ylabel("Night Orders Per Assigned User")

save_chart("05_free_delivery_experiment.png")


# ----------------------------------
# CHART 6: BUSINESS IMPACT
# ----------------------------------

impact = load_csv(
    "question_17_business_impact.csv"
)

metrics = [
    "gmv_per_user",
    "discount_per_user",
    "delivery_fee_per_user"
]

labels = [
    "GMV per User",
    "Discount per User",
    "Delivery Fee per User"
]

x = range(len(metrics))
width = 0.35

plt.figure(figsize=(10, 6))

control = impact[
    impact["experiment_group"] == "control"
].iloc[0]

treatment = impact[
    impact["experiment_group"] == "free_delivery"
].iloc[0]

plt.bar(
    [i - width / 2 for i in x],
    [control[m] for m in metrics],
    width,
    label="Control"
)

plt.bar(
    [i + width / 2 for i in x],
    [treatment[m] for m in metrics],
    width,
    label="Free Delivery"
)

plt.xticks(list(x), labels)
plt.ylabel("Amount (₹)")
plt.title("Business Impact: Control vs Free Delivery")
plt.legend()
