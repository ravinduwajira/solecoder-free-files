-- Chapter 41: A window with curtains

CREATE VIEW in_house AS
SELECT g.name, s.room
FROM stays AS s
JOIN guests AS g
  ON g.id = s.guest_id
WHERE s.check_out IS NULL;

SELECT * FROM in_house
WHERE room BETWEEN 100 AND 119
ORDER BY room;
