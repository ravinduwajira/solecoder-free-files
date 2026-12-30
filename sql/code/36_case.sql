-- Chapter 24: A question inside a question

SELECT name, job
FROM staff
WHERE id = (
  SELECT made_by
  FROM cards
  WHERE at = '21:29'
);
