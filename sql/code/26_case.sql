-- Chapter 18: Filter the piles

SELECT g.name,
       COUNT(*) AS cards
FROM cards AS c
JOIN guests AS g
  ON g.id = c.guest_id
GROUP BY g.id
HAVING COUNT(*) > 1;
