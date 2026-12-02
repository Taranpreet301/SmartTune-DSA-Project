# SmartTune — DSA-Based Music Player

SmartTune is a Spotify-inspired educational music player built with HTML/CSS/JavaScript, Flask, and SQLite. It uses original branding and does not require paid APIs or streaming credentials.

## Run on Windows / VS Code
1. Extract `SmartTune_DSA_Project.zip`.
2. Open the `SmartTune` folder in VS Code.
3. Open **Terminal → New Terminal** in the project root.
4. Create a virtual environment: `py -m venv .venv`
5. Activate in Command Prompt: `.venv\Scripts\activate.bat` (in PowerShell use `.venv\Scripts\Activate.ps1`).
6. Install: `python -m pip install -r requirements.txt`
7. Start: `python -m backend.app`
8. Visit **http://127.0.0.1:5000**.

Alternatively, double-click `run.bat` on Windows. It creates the virtual environment if needed, installs the declared Flask dependency, and starts the server. SQLite database and tables are initialized automatically on first run. Keep the terminal window open while using SmartTune.

## Use the app
- Select a demo track and use the bottom player controls.
- Use **Add song** to upload an MP3/WAV/OGG/FLAC file (browser support varies), with title, artist, album, and optional cover image.
- Create playlists from the Playlists page and add/remove library tracks.
- Search and sort the library; the app reports the selected algorithm.
- Open DSA Lab for examples and a step-by-step demonstration.
- The sample catalog contains metadata only; no copyrighted audio is bundled. Upload audio you have the right to use.
- If installation fails, check your internet connection and run `python -m pip install -r requirements.txt` again inside the activated virtual environment.

## Database
The SQLite file is created at `instance/smarttune.sqlite3` when the server starts. Use a VS Code SQLite extension or a free SQLite viewer to open it. Uploaded audio and cover files are stored in `uploads/songs/` and `uploads/covers/`.

## Architecture
- `frontend/`: separate HTML pages, CSS, and browser JavaScript.
- `backend/routes/`: REST endpoints.
- `backend/services/`: database-backed song and playlist operations.
- `backend/dsa/`: linked list, queue, stack, search, sorting, and heap priority queue.
- `database/schema.sql`: schema reference; the runtime initializes the same schema.
- `tests/`: automated tests using Python's built-in `unittest`.
- `docs/`: project overview, DSA explanation, architecture, viva questions, presentation and troubleshooting.

## Notes / limitations
- Browser playback requires a real uploaded audio file. Sample rows intentionally have no audio file so the project does not redistribute copyrighted music.
- Audio codecs vary by browser. The upload validator accepts common audio extensions and also checks MIME hints; this is a beginner project, not a hardened public hosting service.
- There is no login or cloud synchronization; SQLite data is local to the computer running Flask.
- Run tests with `python -m unittest discover -s tests -v`.
