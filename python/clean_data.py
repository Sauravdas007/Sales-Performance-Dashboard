import pandas as pd
import numpy as np
from pathlib import Path
from utils import print_summary, save_quality_report

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

orders = pd.read_csv(DATA_DIR / "orders.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
products = pd.read_csv(DATA_DIR / "products.csv")

print_summary(orders, "RAW ORDERS")

quality = []

# -------------------------------------------------
# Missing Values
# -------------------------------------------------

orders.fillna(
    {
        "discount": 0,
        "payment_method": "Unknown",
        "sales_channel": "Unknown"
    },
    inplace=True,
)

customers.fillna("Unknown", inplace=True)

products.fillna("Unknown", inplace=True)

quality.append(
    {
        "Check": "Missing Values",
        "Status": "Completed"
    }
)

# -------------------------------------------------
# Remove Duplicates
# -------------------------------------------------

before = len(orders)

orders.drop_duplicates(inplace=True)

removed = before - len(orders)

quality.append(
    {
        "Check": "Duplicate Orders",
        "Removed": removed
    }
)

# -------------------------------------------------
# Date Validation
# -------------------------------------------------

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce",
)

orders = orders.dropna(subset=["order_date"])

quality.append(
    {
        "Check": "Invalid Dates",
        "Status": "Removed"
    }
)

# -------------------------------------------------
# Business Rules
# -------------------------------------------------

orders = orders[orders.quantity > 0]

orders = orders[orders.unit_price > 0]

orders["discount"] = orders["discount"].clip(0, 50)

quality.append(
    {
        "Check": "Business Rules",
        "Status": "Passed"
    }
)

# -------------------------------------------------
# Product Validation
# -------------------------------------------------

valid_categories = [
    "Electronics",
    "Fashion",
    "Home",
    "Sports",
    "Books",
    "Beauty",
    "Grocery",
    "Toys"
]

products.loc[
    ~products.category.isin(valid_categories),
    "category",
] = "Other"

quality.append(
    {
        "Check": "Category Validation",
        "Status": "Completed"
    }
)

# -------------------------------------------------
# Outlier Detection
# -------------------------------------------------

Q1 = orders.quantity.quantile(0.25)
Q3 = orders.quantity.quantile(0.75)

IQR = Q3 - Q1

upper = Q3 + 1.5 * IQR

orders = orders[
    orders.quantity <= upper
]

quality.append(
    {
        "Check": "Outlier Detection",
        "Method": "IQR"
    }
)

# -------------------------------------------------
# Revenue Column
# -------------------------------------------------

orders["revenue"] = (
    orders.quantity
    * orders.unit_price
    * (1 - orders.discount / 100)
)

# -------------------------------------------------
# Save
# -------------------------------------------------

orders.to_csv(
    DATA_DIR / "clean_orders.csv",
    index=False,
)

customers.to_csv(
    DATA_DIR / "clean_customers.csv",
    index=False,
)

products.to_csv(
    DATA_DIR / "clean_products.csv",
    index=False,
)

save_quality_report(
    quality,
    DATA_DIR / "data_quality_report.csv",
)

print("\nCleaning Completed Successfully.")