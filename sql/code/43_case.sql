-- Chapter 30: A table looks in the mirror

SELECT a.name, b.name AS other,
       a.phone
FROM guests AS a
JOIN guests AS b
  ON a.phone = b.phone
 AND a.id < b.id;
