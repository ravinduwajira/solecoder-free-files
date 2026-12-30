-- Chapter 9: Little helpers

SELECT guest_id,
  check_in, check_out,
  JULIANDAY(check_out) -
  JULIANDAY(check_in)
    AS nights
FROM stays
WHERE check_out IS NOT NULL
LIMIT 5;
