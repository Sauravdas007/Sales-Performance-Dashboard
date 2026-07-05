--------------------------------------------------
-- Total Revenue
--------------------------------------------------

SELECT
ROUND(SUM(revenue),2) AS Total_Revenue
FROM orders;

--------------------------------------------------
-- Total Orders
--------------------------------------------------

SELECT
COUNT(order_id) AS Total_Orders
FROM orders;

--------------------------------------------------
-- Average Order Value
--------------------------------------------------

SELECT
ROUND(AVG(revenue),2) AS Average_Order_Value
FROM orders;

--------------------------------------------------
-- Monthly Revenue
--------------------------------------------------

SELECT

strftime('%Y-%m',order_date) AS Month,

ROUND(SUM(revenue),2) AS Revenue

FROM orders

GROUP BY Month

ORDER BY Month;

--------------------------------------------------
-- Top 10 Products
--------------------------------------------------

SELECT

p.product_name,

SUM(o.quantity) AS Units_Sold,

ROUND(SUM(o.revenue),2) AS Revenue

FROM orders o

JOIN products p

ON o.product_id=p.product_id

GROUP BY p.product_name

ORDER BY Revenue DESC

LIMIT 10;

--------------------------------------------------
-- Regional Performance
--------------------------------------------------

SELECT

c.region,

ROUND(SUM(o.revenue),2) Revenue

FROM orders o

JOIN customers c

ON o.customer_id=c.customer_id

GROUP BY c.region

ORDER BY Revenue DESC;

--------------------------------------------------
-- Category Performance
--------------------------------------------------

SELECT

p.category,

ROUND(SUM(o.revenue),2) Revenue

FROM orders o

JOIN products p

ON o.product_id=p.product_id

GROUP BY p.category

ORDER BY Revenue DESC;

--------------------------------------------------
-- Brand Performance
--------------------------------------------------

SELECT

brand,

ROUND(SUM(revenue),2) Revenue

FROM orders

JOIN products

USING(product_id)

GROUP BY brand

ORDER BY Revenue DESC;

--------------------------------------------------
-- Customer Retention
--------------------------------------------------

SELECT

customer_id,

COUNT(order_id) Total_Orders,

ROUND(SUM(revenue),2) Total_Spent

FROM orders

GROUP BY customer_id

HAVING COUNT(order_id)>=2

ORDER BY Total_Spent DESC;

--------------------------------------------------
-- Sales Channel
--------------------------------------------------

SELECT

sales_channel,

ROUND(SUM(revenue),2) Revenue

FROM orders

GROUP BY sales_channel;


--------------------------------------------------
-- Executive KPIs
--------------------------------------------------

SELECT

ROUND(SUM(revenue),2) AS Total_Revenue,

ROUND(SUM(
(quantity*unit_price) -
(quantity*unit_price*discount/100)
),2) AS Gross_Sales,

COUNT(order_id) AS Total_Orders,

COUNT(DISTINCT customer_id) AS Total_Customers,

ROUND(AVG(revenue),2) AS Average_Order_Value

FROM orders;