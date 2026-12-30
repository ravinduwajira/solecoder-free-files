-- Chapter 45: Three questions they always ask

WITH ranked AS (
  SELECT door, at, guest_id,
    ROW_NUMBER() OVER (
      PARTITION BY door
      ORDER BY at DESC) AS n
  FROM swipes
)
SELECT door, at, guest_id
FROM ranked
WHERE n = 1;
