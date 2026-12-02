# Architecture

Browser pages in `frontend/` call REST endpoints using `frontend/js/api.js`. Flask routes validate requests and call service modules. Services use parameterized SQLite queries through `backend/database.py`. Audio and cover files are stored separately in `uploads/`; the browser streams them through Flask routes and decodes audio using the HTML5 Audio API.

## Main endpoints
- `GET /api/songs?sort=title&algorithm=merge`
- `GET /api/songs/search?q=rain&algorithm=linear`
- `POST /api/songs` (multipart form: title, artist, album, audio, optional cover)
- `PATCH /api/songs/<id>` and `DELETE /api/songs/<id>`
- `GET/POST /api/playlists`, `GET/PATCH/DELETE /api/playlists/<id>`
- `POST /api/playlists/<id>/songs`, `DELETE /api/playlists/<id>/songs/<song_id>`
- `GET /api/playback/history`, `POST /api/playback/history`
- `GET /api/playback/queue?ids=1,2`
- `GET /api/dsa/demo?kind=linked-list|queue|stack|search|binary|sort|insertion`

SQLite tables: songs, playlists, playlist_songs, playback_history, settings. Foreign keys are enabled. Playlist membership and history reference songs with appropriate delete behavior.
