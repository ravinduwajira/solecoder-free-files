-- Chapter 32: Write it down

CREATE TABLE evidence (
  id INTEGER PRIMARY KEY,
  guest_id INTEGER NOT NULL
    REFERENCES guests(id),
  what TEXT NOT NULL,
  found_at TEXT DEFAULT '23:59',
  worth INTEGER
    CHECK (worth >= 0)
);
