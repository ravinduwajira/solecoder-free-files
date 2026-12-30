-- Chapter 16: Squeeze many rows into one

SELECT COUNT(*) AS orders,
       SUM(price) AS total,
       ROUND(AVG(price), 2)
         AS average,
       MIN(price) AS low,
       MAX(price) AS high
FROM orders;
