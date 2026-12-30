-- Chapter 27: Two lists become one

SELECT guest_id
FROM swipes
WHERE door = 'Computer corner'
  AND at BETWEEN '21:20'
             AND '21:30'
INTERSECT
SELECT guest_id
FROM orders
WHERE item = 'Lemon tea';
