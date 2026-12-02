from flask import Blueprint, jsonify, request
from backend.database import connect
from backend.services.song_service import get_song
bp = Blueprint("playback", __name__, url_prefix="/api/playback")

@bp.post("/history")
def add_history():
    data = request.get_json(silent=True) or {}
    try: sid = int(data.get("song_id"))
    except (ValueError, TypeError): return jsonify({"error":"song_id is required."}),400
    if not get_song(sid): return jsonify({"error":"Song not found."}),404
    with connect() as c: c.execute("INSERT INTO playback_history(song_id) VALUES (?)",(sid,))
    return jsonify({"saved":True}),201

@bp.get("/history")
def history():
    with connect() as c:
        rows = c.execute('''SELECT s.*, h.played_at FROM playback_history h JOIN songs s ON s.id=h.song_id
            ORDER BY h.id DESC LIMIT 30''').fetchall()
    return jsonify([dict(r) for r in rows])

@bp.get("/queue")
def queue():
    ids = request.args.get("ids","")
    result = []
    for token in ids.split(","):
        if token.strip().isdigit():
            song = get_song(int(token))
            if song: result.append(song)
    return jsonify({"queue":result,"count":len(result)})
