-- Chapter 46: Reading a stranger's query

SELECT r.type,
       COUNT(*) AS stays,
       SUM(r.price) AS worth
FROM stays AS s
JOIN rooms AS r
  ON r.number = s.room
WHERE s.check_out IS NULL
GROUP BY r.type
HAVING COUNT(*) > 1
ORDER BY worth DESC;
