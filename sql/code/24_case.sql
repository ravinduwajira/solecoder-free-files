-- Chapter 17: One pile for each door

SELECT g.city,
       SUM(o.price) AS spent
FROM orders AS o
JOIN guests AS g
  ON g.id = o.guest_id
GROUP BY g.city
ORDER BY spent DESC
LIMIT 5;
