-- Chapter 32: Write it down

-- Run this line first: it prepares a table
CREATE TABLE evidence (id INTEGER PRIMARY KEY, guest_id INTEGER NOT NULL REFERENCES guests(id), what TEXT NOT NULL, found_at TEXT DEFAULT '23:59', worth INTEGER CHECK (worth >= 0));

INSERT INTO evidence
  (guest_id, what, worth)
VALUES
  (23, 'The Blue Swan', 900000),
  (23, 'Copied key card', 5);

SELECT * FROM evidence;
