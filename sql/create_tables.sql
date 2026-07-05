DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS regions;

CREATE TABLE customers (

    customer_id INTEGER PRIMARY KEY,

    name TEXT,

    gender TEXT,

    age INTEGER,

    city TEXT,

    region TEXT,

    signup_date DATE

);

CREATE TABLE products (

    product_id INTEGER PRIMARY KEY,

    category TEXT,

    product_name TEXT,

    brand TEXT,

    cost REAL,

    selling_price REAL

);

CREATE TABLE regions (

    region TEXT PRIMARY KEY,

    manager TEXT,

    target_sales REAL

);

CREATE TABLE orders (

    order_id INTEGER PRIMARY KEY,

    customer_id INTEGER,

    product_id INTEGER,

    quantity INTEGER,

    unit_price REAL,

    discount REAL,

    payment_method TEXT,

    sales_channel TEXT,

    order_date DATE,

    revenue REAL,

    FOREIGN KEY(customer_id) REFERENCES customers(customer_id),

    FOREIGN KEY(product_id) REFERENCES products(product_id)

);