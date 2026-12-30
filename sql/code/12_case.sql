-- Chapter 7: What did they see?

SELECT who, said
FROM notes
WHERE said LIKE '%dark%'
   OR said LIKE '%ran%';
