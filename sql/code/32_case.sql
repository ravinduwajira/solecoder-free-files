-- Chapter 22: Now you hold the torch

SELECT floor,
       COUNT(*) AS rooms
FROM rooms
GROUP BY floor;
