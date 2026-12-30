-- Chapter 30: A table looks in the mirror

SELECT p.name AS person,
       b.name AS boss
FROM staff AS p
LEFT JOIN staff AS b
  ON b.id = p.boss_id;
