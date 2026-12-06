@echo off
setlocal enabledelayedexpansion

REM Delete the artefacts generated during installation, so the next run
REM counts as a fresh installation. This does NOT touch source files or
REM tracked resources.

cd /d "%~dp0.."

echo.
echo GalleryCleaner - Reset Installation
echo.

echo Deleting per-installation artefacts...

if exist ".venv" (
  rmdir /s /q ".venv"
  echo   deleted .venv\
) else (
  echo   .venv not found, skipping
)

if exist ".env" (
  del /q ".env"
  echo   deleted .env
) else (
  echo   .env not found, skipping
)

if exist "logs" (
  rmdir /s /q "logs"
  echo   deleted logs\
) else (
  echo   logs not found, skipping
)

echo.
echo ===============================================
echo   Per-installation artefacts removed
echo ===============================================
echo.
echo Next: scripts\setup.bat (creates a new installation)
echo.
pause
endlocal
