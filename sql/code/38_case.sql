-- Chapter 25: How the thief got in

SELECT typed, worked, at
FROM logins
WHERE at BETWEEN '21:20'
             AND '21:30';
