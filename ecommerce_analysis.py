# ============================================================
# E-COMMERCE SALES & CUSTOMER ANALYSIS
# Python + MySQL + Pandas + Matplotlib
# ============================================================

# ------------------------------------------------------------
# 1. IMPORT LIBRARIES
# ------------------------------------------------------------

import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 2. CONNECT PYTHON TO MYSQL
# ------------------------------------------------------------

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="ecommerce_db"
    )

    print("======================================")
    print("MySQL Database Connected Successfully")
    print("======================================")

except mysql.connector.Error as error:
    print("Error connecting to MySQL:", error)
    exit()


# ------------------------------------------------------------
# 3. FUNCTION TO RUN SQL QUERY
# ------------------------------------------------------------

def get_data(query):
    return pd.read_sql(query, connection)


# ============================================================
# ANALYSIS 1: TOTAL SALES
# ============================================================

query_total_sales = """
SELECT
    SUM(od.quantity * od.price) AS total_sales
FROM Orders o
JOIN Order_Details od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Delivered';
"""

total_sales_df = get_data(query_total_sales)

total_sales = total_sales_df["total_sales"].iloc[0]

print("\nTotal Sales:")
print("Rs.", round(total_sales, 2))


# ============================================================
# ANALYSIS 2: TOTAL ORDERS
# ============================================================

query_total_orders = """
SELECT
    COUNT(*) AS total_orders
FROM Orders
WHERE order_status = 'Delivered';
"""

total_orders_df = get_data(query_total_orders)

total_orders = total_orders_df["total_orders"].iloc[0]

print("\nTotal Orders:")
print(total_orders)


# ============================================================
# ANALYSIS 3: TOTAL CUSTOMERS
# ============================================================

query_customers = """
SELECT
    COUNT(*) AS total_customers
FROM Customers;
"""

customers_df = get_data(query_customers)

total_customers = customers_df["total_customers"].iloc[0]

print("\nTotal Customers:")
print(total_customers)


# ============================================================
# ANALYSIS 4: AVERAGE ORDER VALUE
# ============================================================

query_aov = """
SELECT
    SUM(od.quantity * od.price) /
    COUNT(DISTINCT o.order_id) AS average_order_value
FROM Orders o
JOIN Order_Details od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Delivered';
"""

aov_df = get_data(query_aov)

average_order_value = aov_df["average_order_value"].iloc[0]

print("\nAverage Order Value:")
print("Rs.", round(average_order_value, 2))


# ============================================================
# ANALYSIS 5: MONTHLY REVENUE
# ============================================================

query_monthly_revenue = """
SELECT
    DATE_FORMAT(o.order_date, '%Y-%m') AS month,
    SUM(od.quantity * od.price) AS revenue
FROM Orders o
JOIN Order_Details od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Delivered'
GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
ORDER BY month;
"""

monthly_df = get_data(query_monthly_revenue)

print("\n======================================")
print("Monthly Revenue")
print("======================================")

print(monthly_df)


# ------------------------------------------------------------
# CHART 1: MONTHLY REVENUE
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_df["month"],
    monthly_df["revenue"],
    marker="o"
)

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("monthly_revenue.png")

plt.close()


# ============================================================
# ANALYSIS 6: BEST-SELLING PRODUCTS
# ============================================================

query_products = """
SELECT
    p.product_name,
    SUM(od.quantity) AS quantity_sold,
    SUM(od.quantity * od.price) AS revenue
FROM Products p
JOIN Order_Details od
    ON p.product_id = od.product_id
JOIN Orders o
    ON od.order_id = o.order_id
WHERE o.order_status = 'Delivered'
GROUP BY p.product_id, p.product_name
ORDER BY quantity_sold DESC;
"""

products_df = get_data(query_products)

print("\n======================================")
print("Best-Selling Products")
print("======================================")

print(products_df)


# ------------------------------------------------------------
# CHART 2: TOP 10 PRODUCTS
# ------------------------------------------------------------

top_products = products_df.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_products["product_name"],
    top_products["quantity_sold"]
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("top_products.png")

plt.close()


# ============================================================
# ANALYSIS 7: TOP CUSTOMERS
# ============================================================

query_top_customers = """
SELECT
    c.customer_name,
    COUNT(DISTINCT o.order_id) AS number_of_orders,
    SUM(od.quantity * od.price) AS total_spent
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
JOIN Order_Details od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Delivered'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC;
"""

top_customers_df = get_data(query_top_customers)

print("\n======================================")
print("Top Customers")
print("======================================")

print(top_customers_df)


# ------------------------------------------------------------
# CHART 3: TOP 10 CUSTOMERS
# ------------------------------------------------------------

top_10_customers = top_customers_df.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_10_customers["customer_name"],
    top_10_customers["total_spent"]
)

plt.title("Top 10 Customers by Spending")
plt.xlabel("Customer")
plt.ylabel("Total Spent (Rs.)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("top_customers.png")

plt.close()


# ============================================================
# ANALYSIS 8: SALES BY CATEGORY
# ============================================================

query_category = """
SELECT
    cat.category_name,
    SUM(od.quantity * od.price) AS total_sales
FROM Categories cat
JOIN Products p
    ON cat.category_id = p.category_id
JOIN Order_Details od
    ON p.product_id = od.product_id
JOIN Orders o
    ON od.order_id = o.order_id
WHERE o.order_status = 'Delivered'
GROUP BY cat.category_id, cat.category_name
ORDER BY total_sales DESC;
"""

category_df = get_data(query_category)

print("\n======================================")
print("Sales by Category")
print("======================================")

print(category_df)


# ------------------------------------------------------------
# CHART 4: SALES BY CATEGORY
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    category_df["category_name"],
    category_df["total_sales"]
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales (Rs.)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("sales_by_category.png")

plt.close()


# ============================================================
# ANALYSIS 9: CUSTOMER PURCHASE FREQUENCY
# ============================================================

query_frequency = """
SELECT
    c.customer_name,
    COUNT(o.order_id) AS order_count
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'Delivered'
GROUP BY c.customer_id, c.customer_name
ORDER BY order_count DESC;
"""

frequency_df = get_data(query_frequency)

print("\n======================================")
print("Customer Purchase Frequency")
print("======================================")

print(frequency_df)


# ============================================================
# ANALYSIS 10: HIGHEST REVENUE CITIES
# ============================================================

query_city = """
SELECT
    c.city,
    SUM(od.quantity * od.price) AS revenue
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
JOIN Order_Details od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Delivered'
GROUP BY c.city
ORDER BY revenue DESC;
"""

city_df = get_data(query_city)

print("\n======================================")
print("Revenue by City")
print("======================================")

print(city_df)


# ------------------------------------------------------------
# CHART 5: REVENUE BY CITY
# ------------------------------------------------------------

top_cities = city_df.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_cities["city"],
    top_cities["revenue"]
)

plt.title("Top Cities by Revenue")
plt.xlabel("City")
plt.ylabel("Revenue (Rs.)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("revenue_by_city.png")

plt.close()


# ============================================================
# ANALYSIS 11: REPEAT CUSTOMERS
# ============================================================

query_repeat = """
SELECT
    c.customer_name,
    COUNT(o.order_id) AS order_count
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'Delivered'
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(o.order_id) > 1
ORDER BY order_count DESC;
"""

repeat_customers_df = get_data(query_repeat)

print("\n======================================")
print("Repeat Customers")
print("======================================")

print(repeat_customers_df)


# ============================================================
# ANALYSIS 12: PAYMENT METHOD ANALYSIS
# ============================================================

query_payment = """
SELECT
    payment_method,
    COUNT(*) AS number_of_payments,
    SUM(amount) AS total_amount
FROM Payments
WHERE payment_status = 'Completed'
GROUP BY payment_method
ORDER BY total_amount DESC;
"""

payment_df = get_data(query_payment)

print("\n======================================")
print("Payment Method Analysis")
print("======================================")

print(payment_df)


# ------------------------------------------------------------
# CHART 6: PAYMENT METHODS
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    payment_df["payment_method"],
    payment_df["total_amount"]
)

plt.title("Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Amount (Rs.)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("payment_methods.png")

plt.close()


# ============================================================
# ANALYSIS 13: ORDER STATUS
# ============================================================

query_status = """
SELECT
    order_status,
    COUNT(*) AS order_count
FROM Orders
GROUP BY order_status
ORDER BY order_count DESC;
"""

status_df = get_data(query_status)

print("\n======================================")
print("Order Status Analysis")
print("======================================")

print(status_df)


# ------------------------------------------------------------
# CHART 7: ORDER STATUS
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    status_df["order_status"],
    status_df["order_count"]
)

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("order_status.png")

plt.close()


# ============================================================
# ANALYSIS 14: MONTHLY SALES GROWTH
# ============================================================

monthly_df["previous_revenue"] = monthly_df["revenue"].shift(1)

monthly_df["growth_percentage"] = (
    (monthly_df["revenue"] - monthly_df["previous_revenue"])
    / monthly_df["previous_revenue"]
) * 100

print("\n======================================")
print("Monthly Sales Growth")
print("======================================")

print(monthly_df)


# ------------------------------------------------------------
# CHART 8: SALES GROWTH
# ------------------------------------------------------------

growth_df = monthly_df.dropna()

plt.figure(figsize=(10, 5))

plt.plot(
    growth_df["month"],
    growth_df["growth_percentage"],
    marker="o"
)

plt.title("Monthly Sales Growth")
plt.xlabel("Month")
plt.ylabel("Growth (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("monthly_sales_growth.png")

plt.close()


# ============================================================
# 15. SAVE ANALYSIS RESULTS TO EXCEL
# ============================================================

with pd.ExcelWriter("ecommerce_analysis_results.xlsx") as writer:

    monthly_df.to_excel(
        writer,
        sheet_name="Monthly Revenue",
        index=False
    )

    products_df.to_excel(
        writer,
        sheet_name="Products",
        index=False
    )

    top_customers_df.to_excel(
        writer,
        sheet_name="Customers",
        index=False
    )

    category_df.to_excel(
        writer,
        sheet_name="Categories",
        index=False
    )

    frequency_df.to_excel(
        writer,
        sheet_name="Frequency",
        index=False
    )

    city_df.to_excel(
        writer,
        sheet_name="Cities",
        index=False
    )

    repeat_customers_df.to_excel(
        writer,
        sheet_name="Repeat Customers",
        index=False
    )

    payment_df.to_excel(
        writer,
        sheet_name="Payments",
        index=False
    )

    status_df.to_excel(
        writer,
        sheet_name="Order Status",
        index=False
    )

print("\n======================================")
print("Excel Report Created Successfully")
print("File: ecommerce_analysis_results.xlsx")
print("======================================")


# ============================================================
# 16. CREATE SUMMARY REPORT
# ============================================================#
print("\n")
print("================================================")
print("       E-COMMERCE ANALYSIS SUMMARY")
print("================================================")

print(f"Total Sales       : Rs.{total_sales:,.2f}")
print(f"Total Orders      : {total_orders}")
print(f"Total Customers   : {total_customers}")
print(f"Average Order     : Rs.{average_order_value:,.2f}")

print("\nTop Product:")

if len(products_df) > 0:
    print(products_df.iloc[0]["product_name"])

print("\nTop Category:")

if len(category_df) > 0:
    print(category_df.iloc[0]["category_name"])

print("\nTop Customer:")

if len(top_customers_df) > 0:
    print(top_customers_df.iloc[0]["customer_name"])

print("\nTop City:")

if len(city_df) > 0:
    print(city_df.iloc[0]["city"])

print("================================================")


# ============================================================
# 17. CLOSE DATABASE CONNECTION
# ============================================================

connection.close()

print("\nMySQL connection closed.")
print("Project completed successfully!")