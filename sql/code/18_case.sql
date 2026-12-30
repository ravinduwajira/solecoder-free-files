-- Chapter 12: Join the dots

SELECT guests.name, swipes.at
FROM swipes
JOIN guests
  ON guests.id = swipes.guest_id
WHERE door = 'Library'
  AND at BETWEEN '22:40'
             AND '22:55';
