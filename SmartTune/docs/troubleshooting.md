# Troubleshooting

- **`py` is not recognized:** install Python 3.10+ from python.org and enable the PATH option, or use `python -m venv .venv`.
- **Activation blocked in PowerShell:** use Command Prompt and `.venv\Scripts\activate.bat`, or see your local PowerShell execution policy.
- **ModuleNotFoundError: flask:** activate the environment and run `python -m pip install -r requirements.txt`.
- **Port 5000 is busy:** stop the other process or change the port at the bottom of `backend/app.py`.
- **A demo song will not play:** demo rows contain metadata only. Upload an audio file; browser support depends on its codec.
- **Upload rejected:** use an allowed extension and keep the request below 25 MB.
- **Cover image missing:** covers are optional; upload PNG, JPG, WEBP, or GIF.
- **Database looks empty:** start the app once; it initializes `instance/smarttune.sqlite3` automatically.
- **Run tests:** `python -m unittest discover -s tests -v`.
