-- Chapter 45: Three questions they always ask

SELECT MAX(price) AS second
FROM rooms
WHERE price < (
  SELECT MAX(price)
  FROM rooms
);
