-- Chapter 5: And, or, and a trap

SELECT door, at
FROM swipes
WHERE (door = 'Library'
   OR door = 'Front door')
  AND at > '22:30';
