
import pandas as pd
import numpy as np
import os

# ---------------------------------
# 1. LOAD DATA
# ---------------------------------

orders = pd.read_csv("data/orders.csv")

print("Original dataset:", orders.shape)

# ---------------------------------
# 2. CHECK DATA QUALITY
# ---------------------------------

print("\nMissing values:")
print(orders.isnull().sum())

print("\nDuplicate order rows:")
print(orders.duplicated("order_id").sum())

print("\nOrder status:")
print(orders["status"].value_counts())

# ---------------------------------
# 3. REMOVE DUPLICATES
# ---------------------------------

before_duplicates = len(orders)

orders = orders.drop_duplicates(
    subset="order_id",
    keep="first"
).copy()

duplicates_removed = before_duplicates - len(orders)

print("\nDuplicates removed:", duplicates_removed)

# ---------------------------------
# 4. REMOVE TEST ORDERS
# ---------------------------------

before_test = len(orders)

orders = orders[
    orders["is_test"] == False
].copy()

test_orders_removed = before_test - len(orders)

print("Test orders removed:", test_orders_removed)

# ---------------------------------
# 5. STANDARDIZE CITY NAMES
# ---------------------------------

city_mapping = {
    "mumbai": "Mumbai",
    "bombay": "Mumbai",
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "gurgaon": "Gurugram",
    "gurugram": "Gurugram",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad"
}

orders["city"] = (
    orders["city"]
    .str.strip()
    .str.lower()
    .map(city_mapping)
)

print("\nCity names:")
print(orders["city"].value_counts(dropna=False))

# ---------------------------------
# 6. FIX TIMESTAMPS
# ---------------------------------

legacy = orders["source_system"] == "legacy_pos"

orders["created_at_ist"] = pd.NaT

# Legacy POS timestamps are UTC
orders.loc[legacy, "created_at_ist"] = (
    pd.to_datetime(
        orders.loc[legacy, "created_at"],
        utc=True
    )
    .dt.tz_convert("Asia/Kolkata")
    .dt.tz_localize(None)
)

# App timestamps are already IST
orders.loc[~legacy, "created_at_ist"] = (
    pd.to_datetime(
        orders.loc[~legacy, "created_at"],
        errors="coerce"
    )
)

print("\nTimestamp conversion completed.")

# ---------------------------------
# 7. CREATE NIGHT AND DAY CATEGORIES
# ---------------------------------

orders["hour"] = orders["created_at_ist"].dt.hour

orders["time_category"] = np.where(
    orders["hour"].between(0, 3),
    "Night",
    "Day"
)

print("\nNight vs Day:")
print(orders["time_category"].value_counts())

# ---------------------------------
# 8. SAVE CLEANED TRANSACTIONS
# ---------------------------------

os.makedirs("output", exist_ok=True)

orders.to_csv(
    "output/cleaned_transactions.csv",
    index=False
)

# ---------------------------------
# 9. CREATE DELIVERED DATASET
# ---------------------------------

delivered = orders[
    orders["status"] == "DELIVERED"
].copy()

delivered.to_csv(
    "output/cleaned_delivered_orders.csv",
    index=False
)

print("\nFINAL RESULTS")
print("----------------------------")
print("Duplicates removed:", duplicates_removed)
print("Test orders removed:", test_orders_removed)
print("Cleaned transactions:", len(orders))
print("Delivered orders:", len(delivered))
print("----------------------------")
print("Data cleaning completed!")
