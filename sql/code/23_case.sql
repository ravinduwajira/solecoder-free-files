-- Chapter 17: One pile for each door

SELECT door, COUNT(*) AS times
FROM swipes
GROUP BY door
ORDER BY times DESC;
