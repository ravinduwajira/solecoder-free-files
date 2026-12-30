-- Chapter 24: A question inside a question

SELECT name, job
FROM staff
WHERE id NOT IN (
  SELECT staff_id
  FROM shifts
);
