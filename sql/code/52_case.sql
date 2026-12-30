-- Chapter 40: How to find it fast

CREATE INDEX swipes_by_guest
ON swipes (guest_id);

EXPLAIN QUERY PLAN
SELECT * FROM swipes
WHERE guest_id = 23;
