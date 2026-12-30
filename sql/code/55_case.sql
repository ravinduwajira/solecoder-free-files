-- Chapter 43: Things that happen by themselves

-- Run this line first: it prepares a table
CREATE TABLE alarms (id INTEGER PRIMARY KEY, guest_id INTEGER, at TEXT);

CREATE TRIGGER new_card
AFTER INSERT ON cards
BEGIN
  INSERT INTO alarms
    (guest_id, at)
  VALUES (NEW.guest_id, NEW.at);
END;

INSERT INTO cards
VALUES (99, 12, 2, '21:29');

SELECT * FROM alarms;
