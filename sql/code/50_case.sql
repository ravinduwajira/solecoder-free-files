-- Chapter 35: All or nothing

BEGIN;

UPDATE stays
SET check_out = '2026-11-13';

ROLLBACK;

SELECT COUNT(*) AS still_here
FROM stays
WHERE check_out IS NULL;
