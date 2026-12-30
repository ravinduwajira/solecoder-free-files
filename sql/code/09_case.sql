-- Chapter 6: Put them in order

SELECT item, price, at
FROM orders
ORDER BY price DESC,
         at DESC
LIMIT 5;
