CREATE DATABASE IF NOT EXISTS ecommerce_db;

USE ecommerce_db;

SHOW TABLES;

CREATE TABLE Customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50),
    registration_date DATE
);

CREATE TABLE Categories (
    category_id INT PRIMARY KEY AUTO_INCREMENT,
    category_name VARCHAR(100)
);

CREATE TABLE Products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    category_id INT,
    price DECIMAL(10,2),
    stock INT,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);

CREATE TABLE Orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    order_date DATE,
    order_status VARCHAR(30),
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
);

CREATE TABLE Order_Details (
    order_detail_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

CREATE TABLE Payments (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    payment_date DATE,
    payment_method VARCHAR(30),
    payment_status VARCHAR(30),
    amount DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id)
);

INSERT INTO Categories (category_name)
VALUES
('Electronics'),
('Clothing'),
('Books'),
('Home Appliances'),
('Beauty');

INSERT INTO Customers
(customer_name, email, city, state, registration_date)
VALUES
('Arun Kumar','arun@gmail.com','Chennai','Tamil Nadu','2025-01-10'),
('Priya Sharma','priya@gmail.com','Bangalore','Karnataka','2025-02-15'),
('Rahul Singh','rahul@gmail.com','Mumbai','Maharashtra','2025-03-20'),
('Divya Raj','divya@gmail.com','Chennai','Tamil Nadu','2025-04-05'),
('Aisha Khan','aisha@gmail.com','Hyderabad','Telangana','2025-05-12');

INSERT INTO Products
(product_name, category_id, price, stock)
VALUES
('Laptop',1,55000,20),
('Smartphone',1,25000,30),
('T-Shirt',2,800,50),
('Jeans',2,1500,40),
('Python Book',3,600,25),
('Mixer Grinder',4,3500,15),
('Face Cream',5,450,35);

INSERT INTO Order_Details
(order_id, product_id, quantity, price)
VALUES
(1, 1, 1, 55000.00),
(1, 5, 2, 600.00),

(2, 2, 1, 25000.00),
(2, 3, 2, 800.00),

(3, 4, 1, 1500.00),
(3, 7, 2, 450.00),

(4, 6, 1, 3500.00),
(4, 5, 1, 600.00),

(5, 1, 1, 55000.00),
(5, 7, 1, 450.00),

(6, 2, 2, 25000.00),

(7, 3, 3, 800.00),

(8, 5, 3, 600.00),
(8, 7, 2, 450.00),

(9, 4, 2, 1500.00),
(9, 3, 2, 800.00),

(10, 6, 1, 3500.00),
(10, 7, 2, 450.00),

(11, 1, 1, 55000.00),
(11, 5, 1, 600.00),

(12, 2, 1, 25000.00),
(12, 4, 2, 1500.00),

(13, 6, 2, 3500.00),

(14, 3, 2, 800.00),

(15, 1, 1, 55000.00),
(15, 7, 2, 450.00),

(16, 2, 1, 25000.00),
(16, 5, 2, 600.00),

(17, 4, 2, 1500.00),
(17, 3, 1, 800.00),

(18, 6, 1, 3500.00),
(18, 7, 3, 450.00),

(19, 5, 4, 600.00),

(20, 2, 1, 25000.00),
(20, 3, 2, 800.00);

INSERT INTO Payments
(order_id, payment_date, payment_method, payment_status, amount)
VALUES
(1, '2025-01-15', 'UPI', 'Completed', 56200.00),
(2, '2025-01-20', 'Credit Card', 'Completed', 26600.00),
(3, '2025-02-05', 'UPI', 'Completed', 2400.00),
(4, '2025-02-12', 'Debit Card', 'Completed', 4100.00),
(5, '2025-02-18', 'Credit Card', 'Completed', 55450.00),
(6, '2025-03-03', 'UPI', 'Completed', 50000.00),
(7, '2025-03-10', 'Credit Card', 'Refunded', 2400.00),
(8, '2025-03-15', 'UPI', 'Completed', 2700.00),
(9, '2025-04-01', 'Debit Card', 'Completed', 4600.00),
(10, '2025-04-08', 'UPI', 'Completed', 4400.00),
(11, '2025-04-20', 'Credit Card', 'Completed', 55600.00),
(12, '2025-05-05', 'UPI', 'Completed', 28000.00),
(13, '2025-05-12', 'Debit Card', 'Completed', 7000.00),
(14, '2025-05-20', 'UPI', 'Refunded', 1600.00),
(15, '2025-06-02', 'Credit Card', 'Completed', 55900.00),
(16, '2025-06-15', 'UPI', 'Completed', 26200.00),
(17, '2025-07-01', 'Debit Card', 'Completed', 3800.00),
(18, '2025-07-10', 'UPI', 'Completed', 4850.00),
(19, '2025-07-18', 'Credit Card', 'Completed', 2400.00),
(20, '2025-08-05', 'UPI', 'Completed', 26600.00);

SELECT 
    SUM(quantity * price) AS total_sales
FROM Order_Details;

SELECT
    c.customer_name,
    SUM(od.quantity * od.price) AS total_spent
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
JOIN Order_Details od
    ON o.order_id = od.order_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC;

SELECT
    SUM(od.quantity * od.price) / COUNT(DISTINCT o.order_id)
    AS average_order_value
FROM Orders o
JOIN Order_Details od
    ON o.order_id = od.order_id;
    
    SELECT
    c.customer_name,
    COUNT(o.order_id) AS number_of_orders
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY number_of_orders DESC;

SELECT
    c.city,
    SUM(od.quantity * od.price) AS revenue
FROM Customers c
JOIN Orders o
    ON c.customer_id = o.customer_id
JOIN Order_Details od
    ON o.order_id = od.order_id
GROUP BY c.city
ORDER BY revenue DESC;

SELECT COUNT(*) AS total_orders
FROM Orders;

