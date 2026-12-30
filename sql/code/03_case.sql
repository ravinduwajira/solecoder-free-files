-- Chapter 3: Your first question

SELECT number, type, price,
       price * 7 AS week
FROM rooms
LIMIT 5;
