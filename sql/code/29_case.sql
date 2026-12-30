-- Chapter 20: When it says no

SELECT door
FROM swipes
WHERE COUNT(*) > 10
GROUP BY door;
