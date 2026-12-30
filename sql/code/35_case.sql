-- Chapter 23: The impossible minute

SELECT at, price,
       SUM(price) OVER
         (ORDER BY id) AS so_far
FROM orders
LIMIT 6;
