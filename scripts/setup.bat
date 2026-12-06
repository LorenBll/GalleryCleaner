@echo off
setlocal enabledelayedexpansion

REM Set up GalleryCleaner on Windows.

echo.
echo GalleryCleaner - Windows Setup
echo.

cd /d "%~dp0.."

REM Check Python 3.10+.
where python >nul 2>&1
if errorlevel 1 (
  echo ERROR: Python not installed or not on PATH.
  echo Install Python 3.10+ from https://www.python.org/downloads/
  echo Check "Add Python to PATH" during installation.
  echo.
  pause
  exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Found Python %PYTHON_VERSION%

for /f "tokens=1,2 delims=." %%a in ("%PYTHON_VERSION%") do (
  set MAJOR=%%a
  set MINOR=%%b
)

if not defined MAJOR (
  echo ERROR: Could not determine Python version.
  echo.
  pause
  exit /b 1
)

if "%MAJOR%" lss "3" (
  echo ERROR: Python 3.10+ required; found %PYTHON_VERSION%
  echo.
  pause
  exit /b 1
)

if "%MAJOR%" equ "3" if "%MINOR%" lss "10" (
  echo ERROR: Python 3.10+ required; found %PYTHON_VERSION%
  echo.
  pause
  exit /b 1
)

echo Python version is compatible.
echo.

REM Virtual environment.
if exist ".venv" (
  echo Virtual environment exists.
  choice /C YN /M "Recreate it"
  if errorlevel 2 goto use_venv
  if errorlevel 1 (
    rmdir /s /q .venv
  )
)

:use_venv
if not exist ".venv" (
  python -m venv .venv || (
    echo ERROR: Failed to create virtual environment.
    echo.
    pause
    exit /b 1
  )
)

call .venv\Scripts\activate.bat
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt || (
  echo ERROR: Failed to install dependencies.
  echo.
  pause
  exit /b 1
)
echo Dependencies installed.

echo.
echo Setup complete.
echo.
echo Next: scripts\run.bat
echo.
pause
endlocal
