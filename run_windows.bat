@echo off
REM Starts the LOCAL server (127.0.0.1 only) and opens the app in your browser. Close this window to stop.
cd /d "%~dp0backend"
call ..\.venv\Scripts\activate.bat
python -m hyphae
