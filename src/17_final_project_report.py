
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Load result files
def load_csv(filename):
    return pd.read_csv(OUTPUT_DIR / filename)


revenue = load_csv("question11_revenue_summary.csv")
night = load_csv("question3_night_share.csv")
aov = load_csv("question4_aov.csv")
delivery = load_csv("question5_on_time_delivery.csv")
cancellation = load_csv("question7_cancellation_analysis.csv")
refund = load_csv("question8_refund_analysis.csv")
customers = load_csv("question9_customer_analysis.csv")
peak = load_csv("question10_peak_ordering.csv")
experiment = load_csv("question_13_experiment_readout.csv")
statistics = load_csv("question_14_statistical_results.csv")
balance = load_csv("question_15_group_balance.csv")
impact = load_csv("question_17_business_impact.csv")
recommendation = load_csv("question_18_final_recommendation.csv")


# Helper functions
def get_value(df, key_column, key, value_column):
    result = df.loc[df[key_column] == key, value_column]
    return float(result.iloc[0])


def money(value):
    return f"₹{value:,.2f}"


# Extract business results
total_orders = get_value(
    revenue, "Metric", "Total delivered orders", "Value"
)

total_gmv = get_value(
    revenue, "Metric", "Total revenue (GMV)", "Value"
)

average_revenue = get_value(
    revenue, "Metric", "Average revenue per order", "Value"
)

night_share = get_value(
    night, "Category", "Night", "Share_Percentage"
)

night_aov = get_value(
    aov, "Category", "Night", "Average_Order_Value"
)

day_aov = get_value(
    aov, "Category", "Day", "Average_Order_Value"
)

on_time_rate = get_value(
    delivery, "metric", "On-time delivery percentage", "value"
)

cancellation_rate = get_value(
    cancellation, "metric", "Cancellation percentage", "value"
)

refund_rate = get_value(
    refund, "metric", "Refund percentage", "value"
)

repeat_rate = get_value(
    customers, "metric", "Repeat customer percentage", "value"
)

unique_customers = get_value(
    customers, "metric", "Unique customers", "value"
)

peak_hour = get_value(
    peak, "metric", "Peak ordering hour", "value"
)

order_lift = get_value(
    experiment, "metric", "Percentage Lift", "value"
)

control_orders = get_value(
    experiment, "metric", "Control Orders Per User", "value"
)

treatment_orders = get_value(
    experiment, "metric", "Free Delivery Orders Per User", "value"
)

p_value = get_value(
    statistics, "metric", "Permutation P-value", "value"
)

ci_lower = get_value(
    statistics, "metric", "95% CI Lower", "value"
)

ci_upper = get_value(
    statistics, "metric", "95% CI Upper", "value"
)

additional_gmv = get_value(
    recommendation, "metric", "Additional GMV per user", "value"
)

additional_discount = get_value(
    recommendation, "metric", "Additional discount per user", "value"
)

foregone_fees = get_value(
    recommendation, "metric", "Foregone delivery fees per user", "value"
)

adjusted_difference = get_value(
    recommendation, "metric",
    "Revenue difference before delivery costs", "value"
)


# Group balance
control_balance = get_value(
    balance, "experiment_group", "control", "average_previous_orders"
)

treatment_balance = get_value(
    balance, "experiment_group", "free_delivery",
    "average_previous_orders"
)


# Create report
report = f"""
# ZippTo – Night Owl
## End-to-End Python Data Analytics Project

### 1. Project Overview

ZippTo – Night Owl is a data analytics project focused on
understanding business performance, customer behaviour,
delivery operations, revenue trends and the impact of
free delivery on night-time orders.

The project uses Python and Pandas to clean, analyse,
validate and interpret transaction data.

### 2. Business Objectives

- Analyse overall business performance.
- Understand day and night ordering patterns.
- Evaluate revenue and average order value.
- Analyse delivery performance.
- Identify cancellation and refund trends.
- Understand customer purchasing behaviour.
- Evaluate the impact of free delivery.
- Provide data-driven business recommendations.

### 3. Business Performance

| Metric | Result |
|---|---:|
| Total delivered orders | {total_orders:,.0f} |
| Total GMV | {money(total_gmv)} |
| Average revenue per order | {money(average_revenue)} |
| Unique customers | {unique_customers:,.0f} |
| Repeat customer rate | {repeat_rate:.2f}% |
| Night order share | {night_share:.2f}% |

### 4. Customer and Order Analysis

The analysis shows that repeat customers represent
{repeat_rate:.2f}% of the customer base.

Night orders contribute {night_share:.2f}% of the
orders in the analysed day/night dataset.

Average order values:

- Night AOV: {money(night_aov)}
- Day AOV: {money(day_aov)}

### 5. Delivery Performance

| Metric | Result |
|---|---:|
| On-time delivery rate | {on_time_rate:.2f}% |
| Cancellation rate | {cancellation_rate:.2f}% |
| Refund rate | {refund_rate:.2f}% |

Delivery performance is an important improvement area.
The business should investigate reasons for late deliveries
and improve operational efficiency.

### 6. Ordering Patterns

The peak ordering hour was {int(peak_hour):02d}:00.

Understanding peak ordering periods can help the business
plan delivery partners, staffing and operational capacity.

### 7. Free Delivery Experiment

The experiment compared two groups:

| Metric | Result |
|---|---:|
| Control orders per user | {control_orders:.4f} |
| Free delivery orders per user | {treatment_orders:.4f} |
| Percentage lift | {order_lift:.2f}% |
| 95% CI lower | {ci_lower:.4f} |
| 95% CI upper | {ci_upper:.4f} |
| Permutation p-value | {p_value:.6f} |

The free-delivery group recorded higher night orders
per assigned user than the control group.

The confidence interval is positive, and the permutation
test provides strong evidence of a difference between
the observed groups.

### 8. Experiment Quality Check

Average historical orders per assigned customer:

- Control: {control_balance:.4f}
- Free delivery: {treatment_balance:.4f}

The historical averages are similar. However, this
comparison alone does not establish that assignment
was randomized or that all possible confounding factors
were controlled.

### 9. Business Impact

| Metric | Per user |
|---|---:|
| Additional GMV | {money(additional_gmv)} |
| Additional discount | {money(additional_discount)} |
| Foregone delivery fees | {money(foregone_fees)} |
| Illustrative adjusted difference | {money(adjusted_difference)} |

The adjusted difference is calculated as:

Additional GMV - Additional discounts
- Foregone delivery fees.

This is not confirmed profit.

Delivery operating costs, contribution margins and
other relevant costs must be included before making
a final profitability decision.

### 10. Business Recommendations

1. Investigate opportunities to increase night-time orders.
2. Evaluate targeted free-delivery offers.
3. Monitor discounts and delivery-fee revenue.
4. Improve late-delivery performance.
5. Investigate cancellation and refund reasons.
6. Monitor customer retention and repeat purchases.
7. Conduct further controlled experiments before
   expanding free delivery across all customers.

### 11. Tools and Technologies

- Python
- Pandas
- CSV Data Analysis
- Statistical Testing
- Data Cleaning
- Exploratory Data Analysis
- Business Analytics
- A/B Experiment Analysis

### 12. Final Conclusion

The analysis identifies opportunities to improve
night-time ordering, customer experience and business
performance.

The free-delivery experiment shows a positive difference
in night orders per assigned user.

However, the business should evaluate complete delivery
costs and contribution margins before deciding whether
free delivery is financially sustainable.

This project demonstrates an end-to-end analytical
workflow, from data preparation and business analysis
to statistical evaluation and business recommendations.

---

**Project:** ZippTo – Night Owl

**Created using:** Python and Pandas
"""

# Save report
report_path = REPORT_DIR / "final_project_report.md"

report_path.write_text(report, encoding="utf-8")

print("FINAL PROJECT REPORT CREATED SUCCESSFULLY!")
print("------------------------------------------")
print("Report location:", report_path)
print("Report saved successfully!")
