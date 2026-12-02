import uuid
from pathlib import Path
from flask import Blueprint, jsonify, request, current_app, send_from_directory
from werkzeug.utils import secure_filename
from backend.config import ALLOWED_AUDIO, ALLOWED_IMAGES, MAX_UPLOAD_BYTES, SONG_UPLOAD_DIR, COVER_UPLOAD_DIR
from backend.services import song_service

bp = Blueprint("songs", __name__, url_prefix="/api/songs")

def error(message, status=400):
    return jsonify({"error": message}), status

@bp.get("")
def list_songs():
    return jsonify(song_service.all_songs(request.args.get("sort","title"), request.args.get("algorithm","merge")))

@bp.get("/search")
def search():
    return jsonify(song_service.search_songs(request.args.get("q","").strip(), request.args.get("algorithm","linear")))

@bp.post("")
def create_song():
    title, artist = request.form.get("title","").strip(), request.form.get("artist","").strip()
    if not title or not artist: return error("Title and artist are required.")
    if request.content_length and request.content_length > MAX_UPLOAD_BYTES: return error("Upload exceeds 25 MB.", 413)
    audio = request.files.get("audio")
    cover = request.files.get("cover")
    audio_name = cover_name = None
    audio_ext = Path(secure_filename(audio.filename)).suffix.lower() if audio and audio.filename else None
    cover_ext = Path(secure_filename(cover.filename)).suffix.lower() if cover and cover.filename else None
    if audio_ext and audio_ext not in ALLOWED_AUDIO: return error("Unsupported audio type.")
    if cover_ext and cover_ext not in ALLOWED_IMAGES: return error("Unsupported cover image type.")
    if audio and audio.filename:
        ext = audio_ext
        audio_name = f"{uuid.uuid4().hex}{ext}"
        SONG_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        audio.save(SONG_UPLOAD_DIR / audio_name)
    if cover and cover.filename:
        ext = cover_ext
        cover_name = f"{uuid.uuid4().hex}{ext}"
        COVER_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        cover.save(COVER_UPLOAD_DIR / cover_name)
    try:
        song = song_service.add_song({"title":title,"artist":artist,"album":request.form.get("album","").strip(),
        "duration":request.form.get("duration",0),"audio_file":audio_name,"cover_file":cover_name})
    except (TypeError, ValueError):
        for folder, filename in ((SONG_UPLOAD_DIR, audio_name), (COVER_UPLOAD_DIR, cover_name)):
            if filename:
                (folder / filename).unlink(missing_ok=True)
        return error("Duration must be a valid non-negative number.")
    return jsonify(song), 201

@bp.patch("/<int:song_id>")
def edit_song(song_id):
    data = request.get_json(silent=True) or {}
    try:
        song = song_service.update_song(song_id, data)
    except ValueError as exc:
        return error(str(exc))
    return (jsonify(song), 200) if song else error("Song not found.", 404)

@bp.delete("/<int:song_id>")
def remove_song(song_id):
    return (jsonify({"deleted":True}), 200) if song_service.delete_song(song_id) else error("Song not found.",404)

@bp.get("/<int:song_id>/audio")
def audio(song_id):
    song = song_service.get_song(song_id)
    if not song: return error("Song not found.",404)
    if not song.get("audio_file"): return error("This demo track has no audio file. Upload an audio file to play it.",404)
    return send_from_directory(SONG_UPLOAD_DIR, song["audio_file"], conditional=True)

@bp.get("/<int:song_id>/cover")
def cover(song_id):
    song = song_service.get_song(song_id)
    if not song or not song.get("cover_file"): return error("Cover not found.",404)
    return send_from_directory(COVER_UPLOAD_DIR, song["cover_file"])
