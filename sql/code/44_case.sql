-- Chapter 31: One question to end it

WITH clara AS (
  SELECT id, name
  FROM guests
  WHERE phone = '555-0177'
)
SELECT c.name, w.door, w.at
FROM swipes AS w
JOIN clara AS c
  ON c.id = w.guest_id
ORDER BY w.at;
