-- Chapter 17: One pile for each door

SELECT door,
       COUNT(*) AS times,
       MAX(at) AS last_used
FROM swipes
GROUP BY door
ORDER BY last_used DESC
LIMIT 6;
