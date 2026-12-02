from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"
DATABASE_PATH = INSTANCE_DIR / "smarttune.sqlite3"
UPLOAD_DIR = BASE_DIR / "uploads"
SONG_UPLOAD_DIR = UPLOAD_DIR / "songs"
COVER_UPLOAD_DIR = UPLOAD_DIR / "covers"
MAX_UPLOAD_BYTES = 25 * 1024 * 1024
ALLOWED_AUDIO = {".mp3", ".wav", ".ogg", ".oga", ".flac", ".m4a", ".aac"}
ALLOWED_IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
