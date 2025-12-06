  DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS members;

CREATE TABLE members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first TEXT NOT NULL,
    last TEXT NOT NULL
);

CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    date TEXT NOT NULL
);

CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    member_id INTEGER NOT NULL,
    event_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

/* Seed some default events */
INSERT INTO events (name, date) VALUES
('Firemen''s Challenge', '2026-04-02'),
('First Chapter', '2026-01-25'),
('Friendsgiving', '2025-11-22'),
('Pike Formal', '2026-04-19'),
('Brotherhood BBQ', '2026-03-15');

/* Seed some default members */
INSERT INTO members (first, last) VALUES
('Dillon', 'Williams'),
('John', 'Davis'),
('Michael', 'Thompson'),
('Ethan', 'Rodriguez'),
('Austin', 'Perez');

/* Seed some attendance rows (for points page) */
INSERT INTO attendance (member_id, event_id) VALUES (1, 1);
INSERT INTO attendance (member_id, event_id) VALUES (1, 2);
INSERT INTO attendance (member_id, event_id) VALUES (1, 3);
INSERT INTO attendance (member_id, event_id) VALUES (2, 1);
INSERT INTO attendance (member_id, event_id) VALUES (2, 4);
INSERT INTO attendance (member_id, event_id) VALUES (3, 3);
