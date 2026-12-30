-- Chapter 45: Three questions they always ask

SELECT phone, COUNT(*) AS times
FROM guests
GROUP BY phone
HAVING COUNT(*) > 1;
