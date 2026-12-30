-- Chapter 9: Little helpers

SELECT SUBSTR(name, 1, 1)
         || '.' AS initial,
       UPPER(city) AS city,
       LENGTH(name) AS letters
FROM guests
LIMIT 5;
