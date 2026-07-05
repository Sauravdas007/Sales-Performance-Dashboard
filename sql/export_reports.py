import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "sales.db"
REPORT_PATH = BASE_DIR / "reports"

REPORT_PATH.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_PATH)

queries = {

    "Monthly Sales Report":

    """
    SELECT
    strftime('%Y-%m',order_date) Month,
    ROUND(SUM(revenue),2) Revenue

    FROM orders

    GROUP BY Month

    ORDER BY Month
    """,

    "Regional Sales Report":

    """
    SELECT

    c.region,

    ROUND(SUM(o.revenue),2) Revenue

    FROM orders o

    JOIN customers c

    ON o.customer_id=c.customer_id

    GROUP BY c.region

    ORDER BY Revenue DESC
    """,

    "Product Performance":

    """
    SELECT

    p.product_name,

    p.brand,

    SUM(o.quantity) Units_Sold,

    ROUND(SUM(o.revenue),2) Revenue

    FROM orders o

    JOIN products p

    ON o.product_id=p.product_id

    GROUP BY p.product_name,p.brand

    ORDER BY Revenue DESC
    """,

    "Executive KPI Report":

    """
    SELECT

    ROUND(SUM(revenue),2) Total_Revenue,

    COUNT(order_id) Total_Orders,

    COUNT(DISTINCT customer_id) Customers,

    ROUND(AVG(revenue),2) Average_Order_Value

    FROM orders
    """

}

for report_name, query in queries.items():

    df = pd.read_sql(query, conn)

    file = REPORT_PATH / f"{report_name}.xlsx"

    with pd.ExcelWriter(file, engine="openpyxl") as writer:

        df.to_excel(writer, index=False, sheet_name="Report")

print("\nReports Generated Successfully.")

conn.close()