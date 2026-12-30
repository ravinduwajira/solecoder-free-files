-- Chapter 22: Now you hold the torch

SELECT g.name, o.at
FROM orders AS o
JOIN guests AS g
  ON g.id = o.guest_id
WHERE o.item = 'Lemon tea'
ORDER BY o.at;
