from flask import Flask, send_from_directory, jsonify
from pathlib import Path
from backend.config import BASE_DIR, SONG_UPLOAD_DIR, COVER_UPLOAD_DIR, MAX_UPLOAD_BYTES
from backend.database import init_db
from backend.routes.song_routes import bp as song_bp
from backend.routes.playlist_routes import bp as playlist_bp
from backend.routes.playback_routes import bp as playback_bp
from backend.routes.dsa_routes import bp as dsa_bp

def create_app(test_config=None):
    app = Flask(__name__, static_folder=None)
    app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_BYTES
    if test_config: app.config.update(test_config)
    init_db()
    for folder in (SONG_UPLOAD_DIR, COVER_UPLOAD_DIR): folder.mkdir(parents=True, exist_ok=True)
    app.register_blueprint(song_bp); app.register_blueprint(playlist_bp)
    app.register_blueprint(playback_bp); app.register_blueprint(dsa_bp)
    @app.get("/")
    def home(): return send_from_directory(BASE_DIR / "frontend", "index.html")
    @app.get("/<path:filename>")
    def frontend_files(filename):
        path = (BASE_DIR / "frontend" / filename).resolve()
        frontend_root = (BASE_DIR / "frontend").resolve()
        if path != frontend_root and frontend_root not in path.parents: return jsonify({"error":"Not found"}),404
        if path.is_file(): return send_from_directory(BASE_DIR / "frontend", filename)
        return jsonify({"error":"Not found"}),404
    @app.errorhandler(413)
    def too_large(_): return jsonify({"error":"Upload exceeds the 25 MB limit."}),413
    return app

if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000, debug=True)
