@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 run.py
  if errorlevel 1 pause
  exit /b
)
where python >nul 2>nul
if not errorlevel 1 (
  python run.py
  if errorlevel 1 pause
  exit /b
)
echo Python 3.11 or newer is required. Install Python, then try again.
pause
exit /b 1
