-- Chapter 12: Join the dots

SELECT g.name, w.at
FROM swipes AS w
JOIN guests AS g
  ON g.id = w.guest_id
WHERE w.door = 'Library'
  AND w.at BETWEEN '22:40'
               AND '22:55'
ORDER BY w.at;
