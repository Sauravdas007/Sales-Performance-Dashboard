import pandas as pd
import numpy as np
from faker import Faker
import random
from pathlib import Path

fake = Faker("en_IN")
random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent

# --------------------------
# CONFIG
# --------------------------

NUM_CUSTOMERS = 5000
NUM_PRODUCTS = 200
NUM_ORDERS = 100000

regions = [
    "North",
    "South",
    "East",
    "West",
    "Central",
    "North-East",
    "North-West",
    "South-East",
    "South-West",
    "Metro"
]

cities = {
    "North": ["Delhi","Chandigarh","Jaipur"],
    "South": ["Bengaluru","Chennai","Hyderabad"],
    "East": ["Kolkata","Bhubaneswar","Patna"],
    "West": ["Mumbai","Pune","Ahmedabad"],
    "Central": ["Bhopal","Indore","Nagpur"],
    "North-East": ["Guwahati","Shillong","Agartala"],
    "North-West": ["Amritsar","Jammu","Dehradun"],
    "South-East": ["Visakhapatnam","Vijayawada","Raipur"],
    "South-West": ["Kochi","Mysuru","Mangalore"],
    "Metro": ["Delhi","Mumbai","Bengaluru"]
}

categories = [
    "Electronics",
    "Fashion",
    "Home",
    "Sports",
    "Books",
    "Beauty",
    "Grocery",
    "Toys"
]

brands = [
    "Samsung","Apple","Sony","Nike","Adidas",
    "Puma","Boat","LG","Lenovo","HP"
]

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "Wallet"
]

sales_channels = [
    "Website",
    "Mobile App",
    "Retail Store"
]

# --------------------------
# Customers
# --------------------------

customers = []

for cid in range(1, NUM_CUSTOMERS + 1):

    region = random.choice(regions)

    customers.append({
        "customer_id": cid,
        "name": fake.name(),
        "gender": random.choice(["Male","Female"]),
        "age": random.randint(18,65),
        "city": random.choice(cities[region]),
        "region": region,
        "signup_date": fake.date_between("-4y","today")
    })

customers_df = pd.DataFrame(customers)

# --------------------------
# Products
# --------------------------

products = []

for pid in range(1, NUM_PRODUCTS + 1):

    category = random.choice(categories)

    cost = random.randint(100,4000)

    selling = round(cost * random.uniform(1.15,1.8),2)

    products.append({
        "product_id": pid,
        "category": category,
        "product_name": f"{category} Product {pid}",
        "brand": random.choice(brands),
        "cost": cost,
        "selling_price": selling
    })

products_df = pd.DataFrame(products)

# --------------------------
# Regions
# --------------------------

regions_df = pd.DataFrame({
    "region": regions,
    "manager":[fake.name() for _ in regions],
    "target_sales":[random.randint(400000,900000) for _ in regions]
})

# --------------------------
# Orders
# --------------------------

orders = []

for oid in range(1, NUM_ORDERS + 1):

    product = products_df.sample(1).iloc[0]

    orders.append({

        "order_id": oid,

        "customer_id": random.randint(1,NUM_CUSTOMERS),

        "product_id": int(product.product_id),

        "quantity": random.randint(1,5),

        "unit_price": product.selling_price,

        "discount": random.choice([0,5,10,15,20]),

        "payment_method": random.choice(payment_methods),

        "sales_channel": random.choice(sales_channels),

        "order_date": fake.date_between("-2y","today")
    })

orders_df = pd.DataFrame(orders)

# --------------------------
# Save
# --------------------------

customers_df.to_csv(BASE_DIR/"customers.csv",index=False)
products_df.to_csv(BASE_DIR/"products.csv",index=False)
orders_df.to_csv(BASE_DIR/"orders.csv",index=False)
regions_df.to_csv(BASE_DIR/"regions.csv",index=False)

print("\nDatasets Generated Successfully!\n")
print(customers_df.shape)
print(products_df.shape)
print(orders_df.shape)
print(regions_df.shape)