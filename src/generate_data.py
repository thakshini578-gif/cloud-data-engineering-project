
# ------------------------------------------
# CLOUD DATA ENGINEERING COURSEWORK
# Retail Sales Synthetic Dataset Generator
# ------------------------------------------

import pandas as pd
import random
from faker import Faker
from pathlib import Path

# Initialize Faker
fake = Faker()

# Set seeds for reproducibility
random.seed(123)
Faker.seed(123)

# Ensure the data folder exists
Path("data").mkdir(exist_ok=True)

# Product details: Product, Category, Unit Price (LKR)
products = {
    "Laptop": ("Electronics", 150000),
    "Mouse": ("Electronics", 4500),
    "Keyboard": ("Electronics", 8500),
    "Phone": ("Electronics", 95000),
    "Chair": ("Furniture", 25000),
    "Desk": ("Furniture", 55000),
    "Notebook": ("Stationery", 800),
    "Pen": ("Stationery", 250),
    "Water Bottle": ("Accessories", 1500),
    "Bag": ("Accessories", 7500)
}

# Locations
locations = [
    "Colombo",
    "Negombo",
    "Kandy",
    "Galle",
    "Jaffna",
    "Kurunegala",
    "Matara",
    "Batticaloa"
]

# Payment methods
payment_methods = [
    "Cash",
    "Card",
    "Bank Transfer"
]

records = []

# Generate 500 synthetic retail orders
for i in range(1, 501):

    # Select a random product
    product = random.choice(list(products.keys()))

    # Get product category and unit price
    category, price = products[product]

    # Generate random quantity
    quantity = random.randint(1, 5)

    # Create order record
    record = {
        "order_id": f"ORD{i:05d}",
        "order_date": fake.date_between(
            start_date="-1y",
            end_date="today"
        ).isoformat(),
        "product": product,
        "category": category,
        "quantity": quantity,
        "unit_price": price,
        "total_sales": quantity * price,
        "customer_location": random.choice(locations),
        "payment_method": random.choice(payment_methods)
    }

    records.append(record)

# Convert records into a Pandas DataFrame
df = pd.DataFrame(records)

# Save the dataset as CSV
output_file = "data/retail_sales.csv"
df.to_csv(output_file, index=False)

# Display results
print("=" * 50)
print("RETAIL DATA GENERATION SUCCESSFUL")
print("=" * 50)

print("Dataset file:", output_file)
print("Number of records:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nTotal retail sales (LKR):")
print(df["total_sales"].sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate Order IDs:")
print(df["order_id"].duplicated().sum())
