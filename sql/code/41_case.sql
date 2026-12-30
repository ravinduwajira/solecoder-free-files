-- Chapter 29: If this, then that

SELECT g.name, r.floor,
  CASE
    WHEN r.floor = 3
      THEN 'fits the sleeve'
    ELSE 'does not fit'
  END AS clue
FROM guests AS g
JOIN stays AS s
  ON s.guest_id = g.id
JOIN rooms AS r
  ON r.number = s.room
WHERE g.id IN (17, 23);
