import sqlite3
from pathlib import Path
from backend.config import DATABASE_PATH, INSTANCE_DIR

SCHEMA = '''
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS songs (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 title TEXT NOT NULL,
 artist TEXT NOT NULL,
 album TEXT NOT NULL DEFAULT '',
 duration REAL NOT NULL DEFAULT 0,
 audio_file TEXT,
 cover_file TEXT,
 date_added TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_songs_title ON songs(title COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_songs_artist ON songs(artist COLLATE NOCASE);
CREATE TABLE IF NOT EXISTS playlists (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT NOT NULL UNIQUE COLLATE NOCASE,
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS playlist_songs (
 playlist_id INTEGER NOT NULL REFERENCES playlists(id) ON DELETE CASCADE,
 song_id INTEGER NOT NULL REFERENCES songs(id) ON DELETE CASCADE,
 position INTEGER NOT NULL DEFAULT 0,
 PRIMARY KEY (playlist_id, song_id)
);
CREATE TABLE IF NOT EXISTS playback_history (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 song_id INTEGER REFERENCES songs(id) ON DELETE SET NULL,
 played_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS settings (
 key TEXT PRIMARY KEY,
 value TEXT NOT NULL
);
'''

def connect():
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)
        count = conn.execute("SELECT COUNT(*) FROM songs").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO songs(title, artist, album, duration) VALUES (?, ?, ?, ?)",
                [
                    ("Midnight City Lights", "The Paper Satellites", "Demo Sessions", 214),
                    ("Coffee and Rain", "Mira Lane", "Quiet Mornings", 188),
                    ("Weekend Signals", "Neon Orchard", "Demo Sessions", 201),
                    ("Small Steps", "Arden Blue", "Acoustic Notes", 176),
                    ("Golden Hourglass", "The Paper Satellites", "Acoustic Notes", 229),
                ],
            )
            conn.execute("INSERT OR IGNORE INTO playlists(name) VALUES ('Favorites')")
