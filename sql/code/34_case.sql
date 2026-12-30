-- Chapter 23: The impossible minute

SELECT door, at,
       LAG(at) OVER
         (ORDER BY at) AS before
FROM swipes
WHERE guest_id = 12;
