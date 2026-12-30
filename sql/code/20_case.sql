-- Chapter 13: Three tables at once

SELECT g.name, s.room, r.floor
FROM swipes AS w
JOIN guests AS g
  ON g.id = w.guest_id
JOIN stays AS s
  ON s.guest_id = g.id
JOIN rooms AS r
  ON r.number = s.room
WHERE w.door = 'Library'
  AND w.at BETWEEN '22:40'
               AND '22:55';
