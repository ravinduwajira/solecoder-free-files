-- Chapter 14: The people who aren't on the list

SELECT g.name, s.room, o.item
FROM stays AS s
JOIN guests AS g
  ON g.id = s.guest_id
LEFT JOIN orders AS o
  ON o.guest_id = g.id
WHERE s.check_out IS NULL
  AND o.id IS NULL;
