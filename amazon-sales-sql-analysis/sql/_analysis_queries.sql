SELECT COUNT(*) AS total_orders
FROM orders;



SELECT 
    SUM(oi.total_sales) / COUNT(DISTINCT o.order_id) AS avg_order_value
FROM orders o
JOIN order_items oi 
    ON o.order_id = oi.order_id;



SELECT 
    p.product_name,
    SUM(oi.total_sales) AS revenue
FROM order_items oi
JOIN products p 
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 5;




SELECT 
    c.customer_name,
    SUM(oi.total_sales) AS total_spent
FROM customers c
JOIN orders o 
    ON c.customer_id = o.customer_id
JOIN order_items oi 
    ON o.order_id = oi.order_id
GROUP BY c.customer_name
ORDER BY total_spent DESC
LIMIT 10;



SELECT 
    DATE_FORMAT(o.order_date, '%Y-%m') AS month,
    SUM(oi.total_sales) AS monthly_sales
FROM orders o
JOIN order_items oi 
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;


