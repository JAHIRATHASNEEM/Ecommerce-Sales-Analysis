# E-Commerce Sales & Customer Analysis

## Project Overview

This project analyzes e-commerce sales and customer data using MySQL, SQL, Python, Pandas, Matplotlib, Excel, and Power BI.

The project focuses on understanding sales performance, customer behavior, product performance, revenue trends, payment methods, and order status.

---

## Objectives

- Analyze total sales and orders
- Identify best-selling products
- Identify top customers
- Analyze sales by category
- Analyze revenue by city
- Calculate average order value
- Analyze repeat customers
- Analyze payment methods
- Analyze order status
- Calculate monthly revenue and sales growth
- Create an interactive Power BI dashboard

---

## Technologies Used

- MySQL
- SQL
- Python
- Pandas
- NumPy
- Matplotlib
- Excel
- Power BI
- VS Code
- Git & GitHub

---

## Project Workflow

MySQL Database  
↓  
SQL Queries  
↓  
Python + MySQL Connection  
↓  
Pandas Data Analysis  
↓  
Matplotlib Visualizations  
↓  
Excel Report  
↓  
Power BI Dashboard

---

## Analysis & Dashboard

The project includes:

- Total Sales
- Total Orders
- Total Customers
- Average Order Value
- Monthly Revenue Trend
- Top Products
- Top Customers
- Sales by Category
- Revenue by City
- Payment Method Analysis
- Order Status Analysis
- Monthly Sales Growth
- Repeat Customer Analysis

An interactive Power BI dashboard was created to present the results.

---

## Project Structure

Ecommerce_Sales_Analysis/
│
├── ecommerce_analysis.py
├── monthly_revenue.png
├── top_products.png
├── top_customers.png
├── sales_by_category.png
├── revenue_by_city.png
├── payment_methods.png
├── order_status.png
├── monthly_sales_growth.png
├── ecommerce_analysis_results.xlsx
└── README.md

## How to Run

1. Install required libraries
        pip install pandas numpy matplotlib mysql-connector-python openpyxl

2. Configure MySQL
Update the MySQL connection details in ecommerce_analysis.py
        connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="ecommerce_db"
)

3. Run the Python program
        python ecommerce_analysis.py
The program generates the charts and Excel analysis report.


## Key Insights

- Electronics was the top-performing category.
- Arun Kumar was the top customer based on spending.
- Chennai generated the highest revenue.
- Monthly revenue varied across different months.

---

## Author

**Jahira Thasneem**
B.Tech Computer Science and Business System

## 📊 Power BI Dashboard

![E-Commerce Sales Dashboard](powerbi_dashboard.png)

