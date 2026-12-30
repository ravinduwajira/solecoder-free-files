-- Chapter 5: And, or, and a trap

SELECT door, at
FROM swipes
WHERE door IN
  ('Library', 'Front door')
  AND at BETWEEN '22:40'
             AND '22:55';
