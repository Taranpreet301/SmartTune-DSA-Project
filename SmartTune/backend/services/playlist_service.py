from backend.database import connect

def list_playlists():
    with connect() as c:
        rows = c.execute('''SELECT p.*, COUNT(ps.song_id) AS song_count FROM playlists p
            LEFT JOIN playlist_songs ps ON ps.playlist_id=p.id GROUP BY p.id ORDER BY p.name''').fetchall()
        return [dict(r) for r in rows]

def playlist_detail(pid):
    with connect() as c:
        p = c.execute("SELECT * FROM playlists WHERE id=?", (pid,)).fetchone()
        if not p: return None
        songs = c.execute('''SELECT s.* FROM songs s JOIN playlist_songs ps ON ps.song_id=s.id
            WHERE ps.playlist_id=? ORDER BY ps.position, ps.rowid''', (pid,)).fetchall()
        result = dict(p); result["songs"] = [dict(s) for s in songs]
        return result

def create_playlist(name):
    name = name.strip()
    if not name: raise ValueError("Playlist name is required")
    with connect() as c:
        cur = c.execute("INSERT INTO playlists(name) VALUES (?)", (name,))
        playlist_id = cur.lastrowid
    return playlist_detail(playlist_id)

def rename_playlist(pid, name):
    name = name.strip()
    if not name: raise ValueError("Playlist name is required")
    with connect() as c:
        cur = c.execute("UPDATE playlists SET name=? WHERE id=?", (name, pid))
        if cur.rowcount == 0: return None
    return playlist_detail(pid)

def delete_playlist(pid):
    with connect() as c:
        cur = c.execute("DELETE FROM playlists WHERE id=?", (pid,))
        return cur.rowcount > 0

def add_song(pid, sid):
    with connect() as c:
        if not c.execute("SELECT 1 FROM playlists WHERE id=?", (pid,)).fetchone(): return None
        exists = c.execute("SELECT 1 FROM songs WHERE id=?", (sid,)).fetchone()
        if not exists: raise LookupError("Song not found")
        pos = c.execute("SELECT COALESCE(MAX(position), -1)+1 FROM playlist_songs WHERE playlist_id=?", (pid,)).fetchone()[0]
        c.execute("INSERT OR IGNORE INTO playlist_songs(playlist_id,song_id,position) VALUES (?,?,?)", (pid,sid,pos))
    return playlist_detail(pid)

def remove_song(pid, sid):
    with connect() as c: c.execute("DELETE FROM playlist_songs WHERE playlist_id=? AND song_id=?", (pid,sid))
    return playlist_detail(pid)
