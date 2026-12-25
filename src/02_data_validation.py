
import pandas as pd

# Load cleaned data
orders = pd.read_csv("output/cleaned_transactions.csv")

# Check dataset size
print("Total cleaned rows:", len(orders))

# Check duplicate IDs
print("Duplicate IDs:", orders["order_id"].duplicated().sum())

# Check missing values
print("\nMissing values:")
print(orders.isnull().sum())

# Check order status
print("\nOrder status:")
print(orders["status"].value_counts())

# Check cities
print("\nCities:")
print(orders["city"].value_counts())

# Check night and day orders
print("\nNight vs Day:")
print(orders["time_category"].value_counts())

# Check timestamps
print("\nInvalid timestamps:")
print(orders["created_at_ist"].isnull().sum())
