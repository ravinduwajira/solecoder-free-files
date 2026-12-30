-- Chapter 26: Give your question a name

WITH corner AS (
  SELECT guest_id, at
  FROM swipes
  WHERE door = 'Computer corner'
    AND at BETWEEN '21:20'
               AND '21:30'
)
SELECT g.name, c.at
FROM corner AS c
JOIN guests AS g
  ON g.id = c.guest_id;
