-- Chapter 4: Only the rows that matter

SELECT *
FROM swipes
WHERE door = 'Library'
  AND at > '22:00';
