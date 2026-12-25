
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
| Total delivered orders | 316,981 |
| Total GMV | ₹179,631,206.20 |
| Average revenue per order | ₹566.69 |
| Unique customers | 40,402 |
| Repeat customer rate | 93.72% |
| Night order share | 16.89% |

### 4. Customer and Order Analysis

The analysis shows that repeat customers represent
93.72% of the customer base.

Night orders contribute 16.89% of the
orders in the analysed day/night dataset.

Average order values:

- Night AOV: ₹475.08
- Day AOV: ₹575.30

### 5. Delivery Performance

| Metric | Result |
|---|---:|
| On-time delivery rate | 67.82% |
| Cancellation rate | 2.58% |
| Refund rate | 2.98% |

Delivery performance is an important improvement area.
The business should investigate reasons for late deliveries
and improve operational efficiency.

### 6. Ordering Patterns

The peak ordering hour was 14:00.

Understanding peak ordering periods can help the business
plan delivery partners, staffing and operational capacity.

### 7. Free Delivery Experiment

The experiment compared two groups:

| Metric | Result |
|---|---:|
| Control orders per user | 0.6501 |
| Free delivery orders per user | 0.7467 |
| Percentage lift | 14.85% |
| 95% CI lower | 0.0666 |
| 95% CI upper | 0.1259 |
| Permutation p-value | 0.000100 |

The free-delivery group recorded higher night orders
per assigned user than the control group.

The confidence interval is positive, and the permutation
test provides strong evidence of a difference between
the observed groups.

### 8. Experiment Quality Check

Average historical orders per assigned customer:

- Control: 3.4141
- Free delivery: 3.4076

The historical averages are similar. However, this
comparison alone does not establish that assignment
was randomized or that all possible confounding factors
were controlled.

### 9. Business Impact

| Metric | Per user |
|---|---:|
| Additional GMV | ₹46.57 |
| Additional discount | ₹0.87 |
| Foregone delivery fees | ₹16.25 |
| Illustrative adjusted difference | ₹29.44 |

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
