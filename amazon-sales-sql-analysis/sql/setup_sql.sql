-- creating our database
CREATE DATABASE amazon_sales_db;
use amazon_sales_db;


-- creating Table raw_amazon_sales
CREATE TABLE raw_amazon_sales (
    order_id VARCHAR(20),
    order_date VARCHAR(20),   
    product VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    quantity INT,
    total_sales DECIMAL(12,2),
    customer_name VARCHAR(100),
    customer_location VARCHAR(50),
    payment_method VARCHAR(30),
    status VARCHAR(30)
);



CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    customer_location VARCHAR(50)
) auto_increment=1001;


INSERT INTO customers (customer_name, customer_location)
SELECT DISTINCT
    customer_name,
    customer_location
FROM raw_amazon_sales;



select * from customers;






CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
) auto_increment=5001;



INSERT INTO products (product_name, category, price)
SELECT DISTINCT
    product,
    category,
    price
FROM raw_amazon_sales;



select * from products limit 20;




CREATE TABLE orders (
    order_id VARCHAR(20) PRIMARY KEY,   
    order_date DATE,
    customer_id INT,
    payment_method VARCHAR(30),
    status VARCHAR(30)
);



INSERT INTO orders (order_id, order_date, customer_id, payment_method, status)
SELECT
    r.order_id,
    STR_TO_DATE(MIN(r.order_date), '%d-%m-%Y') AS order_date,
    MIN(c.customer_id) AS customer_id,
    MIN(r.payment_method) AS payment_method,
    MIN(r.status) AS status
FROM raw_amazon_sales r
JOIN customers c
  ON r.customer_name = c.customer_name
 AND r.customer_location = c.customer_location
GROUP BY r.order_id;


select count(*) from orders;




CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id VARCHAR(20),
    product_id INT,
    quantity INT,
    total_sales DECIMAL(12,2)
) AUTO_INCREMENT = 200001;


INSERT INTO order_items (order_id, product_id, quantity, total_sales)
SELECT
    r.order_id,
    p.product_id,
    r.quantity,
    r.total_sales
FROM raw_amazon_sales r
JOIN products p
  ON r.product = p.product_name
 AND r.category = p.category
 AND r.price = p.price;
 
 SELECT COUNT(*) FROM order_items;




