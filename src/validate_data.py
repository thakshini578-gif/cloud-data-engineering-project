
import pandas as pd

# Load dataset
df = pd.read_csv("data/retail_sales.csv")

print("RETAIL DATA VALIDATION")
print("-" * 40)

# Dataset information
print("Dataset shape:", df.shape)

# Display first five records
print("\nFirst five records:")
print(df.head())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate order IDs
print("\nDuplicate Order IDs:")
print(df["order_id"].duplicated().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check data types
print("\nData types:")
print(df.dtypes)

# Validation
assert df.isnull().sum().sum() == 0
assert df["order_id"].is_unique
assert (df["quantity"] > 0).all()
assert (df["unit_price"] > 0).all()
assert (df["total_sales"] > 0).all()

print("\nAll validation checks passed!")
