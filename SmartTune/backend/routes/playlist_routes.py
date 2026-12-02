from flask import Blueprint, jsonify, request
from sqlite3 import IntegrityError
from backend.services import playlist_service as service
bp = Blueprint("playlists", __name__, url_prefix="/api/playlists")

@bp.get("")
def listing(): return jsonify(service.list_playlists())

@bp.post("")
def create():
    data = request.get_json(silent=True) or {}
    try: return jsonify(service.create_playlist(str(data.get("name","")))), 201
    except ValueError as e: return jsonify({"error":str(e)}), 400
    except IntegrityError: return jsonify({"error":"A playlist with that name already exists."}), 409

@bp.get("/<int:pid>")
def detail(pid):
    p = service.playlist_detail(pid)
    return (jsonify(p),200) if p else (jsonify({"error":"Playlist not found."}),404)

@bp.patch("/<int:pid>")
def rename(pid):
    data = request.get_json(silent=True) or {}
    try:
        p = service.rename_playlist(pid, str(data.get("name","")))
        return (jsonify(p),200) if p else (jsonify({"error":"Playlist not found."}),404)
    except ValueError as e: return jsonify({"error":str(e)}),400
    except IntegrityError: return jsonify({"error":"A playlist with that name already exists."}),409

@bp.delete("/<int:pid>")
def delete(pid):
    return (jsonify({"deleted":True}),200) if service.delete_playlist(pid) else (jsonify({"error":"Playlist not found."}),404)

@bp.post("/<int:pid>/songs")
def add(pid):
    data = request.get_json(silent=True) or {}
    try:
        p = service.add_song(pid, int(data.get("song_id",0)))
        return (jsonify(p),200) if p else (jsonify({"error":"Playlist not found."}),404)
    except (ValueError, TypeError): return jsonify({"error":"song_id must be an integer."}),400
    except LookupError as e: return jsonify({"error":str(e)}),404
    except Exception as e:
        if "FOREIGN KEY" in str(e): return jsonify({"error":"Playlist not found."}),404
        raise

@bp.delete("/<int:pid>/songs/<int:sid>")
def remove(pid,sid):
    p = service.remove_song(pid,sid)
    return (jsonify(p),200) if p else (jsonify({"error":"Playlist not found."}),404)
