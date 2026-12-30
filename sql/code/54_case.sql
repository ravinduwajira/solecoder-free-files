-- Chapter 42: A report for the manager

SELECT item,
  SUM(CASE WHEN at < '20:00'
      THEN 1 ELSE 0 END)
    AS early,
  SUM(CASE WHEN at >= '20:00'
      THEN 1 ELSE 0 END)
    AS late
FROM orders
GROUP BY item
ORDER BY late DESC
LIMIT 6;
