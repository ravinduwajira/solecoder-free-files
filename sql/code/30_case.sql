-- Chapter 20: When it says no

SELECT name, id
FROM guests
JOIN stays
  ON guest_id = guests.id;
