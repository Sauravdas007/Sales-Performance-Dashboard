import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "database"

DB_DIR.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_DIR / "sales.db")

customers = pd.read_csv(DATA_DIR / "clean_customers.csv")
products = pd.read_csv(DATA_DIR / "clean_products.csv")
orders = pd.read_csv(DATA_DIR / "clean_orders.csv")
regions = pd.read_csv(DATA_DIR / "regions.csv")

customers.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

products.to_sql(
    "products",
    conn,
    if_exists="replace",
    index=False
)

orders.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

regions.to_sql(
    "regions",
    conn,
    if_exists="replace",
    index=False
)

print("Database Loaded Successfully")

for table in [
    "customers",
    "products",
    "orders",
    "regions"
]:
    count = pd.read_sql(
        f"SELECT COUNT(*) AS rows FROM {table}",
        conn
    )
    print(f"{table}:")
    print(count)

conn.close()