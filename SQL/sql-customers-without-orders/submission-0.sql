-- Write your query below
SELECT name FROM customers WHERE name NOT IN (
SELECT name FROM customers INNER JOIN orders ON orders.customer_id=customers.id )