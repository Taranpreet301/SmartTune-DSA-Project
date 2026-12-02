from pathlib import Path
from backend.database import connect
from backend.dsa.searching import linear_search, binary_search
from backend.dsa.sorting import merge_sort, insertion_sort

def all_songs(sort="title", algorithm="merge"):
    allowed = {"title": "title", "artist": "artist", "album": "album", "duration": "duration", "date_added": "date_added"}
    field = allowed.get(sort, "title")
    with connect() as c:
        rows = [dict(r) for r in c.execute("SELECT * FROM songs")]
    key = lambda s: s[field]
    ordered = merge_sort(rows, key) if algorithm != "insertion" else insertion_sort(rows, key)
    return ordered

def get_song(song_id):
    with connect() as c:
        row = c.execute("SELECT * FROM songs WHERE id=?", (song_id,)).fetchone()
    return dict(row) if row else None

def add_song(data):
    duration = float(data.get("duration") or 0)
    if duration < 0: raise ValueError("Duration cannot be negative.")
    with connect() as c:
        cur = c.execute("INSERT INTO songs(title,artist,album,duration,audio_file,cover_file) VALUES (?,?,?,?,?,?)",
            (data["title"], data["artist"], data.get("album",""), duration, data.get("audio_file"), data.get("cover_file")))
        song_id = cur.lastrowid
    return get_song(song_id)

def update_song(song_id, data):
    allowed = {"title", "artist", "album"}
    fields = [(k, str(data[k]).strip()) for k in allowed if k in data]
    if any(not value for key, value in fields if key in {"title", "artist"}):
        raise ValueError("Title and artist cannot be empty.")
    if not fields: return get_song(song_id)
    with connect() as c:
        c.execute("UPDATE songs SET " + ", ".join(f"{k}=?" for k, _ in fields) + " WHERE id=?", [v for _,v in fields] + [song_id])
    return get_song(song_id)

def delete_song(song_id):
    with connect() as c:
        row = c.execute("SELECT audio_file,cover_file FROM songs WHERE id=?", (song_id,)).fetchone()
        if not row: return False
        c.execute("DELETE FROM songs WHERE id=?", (song_id,))
    # Files are deliberately retained to avoid deleting a file still referenced elsewhere by mistake.
    return True

def search_songs(query, algorithm="linear"):
    songs = all_songs("title")
    if not query: return {"songs": songs, "algorithm": "Linear search", "steps": []}
    fields = lambda s: " ".join([s["title"], s["artist"], s["album"]]).casefold()
    if algorithm == "binary":
        ordered = merge_sort(songs, lambda s: s["title"])
        result = binary_search(ordered, query, lambda s: s["title"])
        matches = [s for s in ordered if query.casefold() in fields(s)]
    else:
        result = linear_search(songs, query, lambda s: s["title"])
        matches = [s for s in songs if query.casefold() in fields(s)]
    return {"songs": matches, "algorithm": result["algorithm"], "steps": result["steps"]}
