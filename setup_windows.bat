@echo off
REM One-time setup. Needs Python 3.10+ from python.org ("Add python.exe to PATH" ticked).
cd /d "%~dp0"
py -3 -m venv .venv || goto :err
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt || goto :err
echo.
echo Setup finished. Double-click run_windows.bat to start the app.
pause & exit /b 0
:err
echo Setup failed - see messages above. & pause & exit /b 1
