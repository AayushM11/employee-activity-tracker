@echo off
title Build — Desktop Activity Tracker

call venv\Scripts\activate 2>nul || (
    python -m venv venv && call venv\Scripts\activate
)

echo [Build] Installing build tools...
pip install -q pyinstaller

echo [Build] Compiling...
pyinstaller tracker.spec --clean --noconfirm

echo.
echo =========================================
echo  Done!
echo  EXE: dist\DesktopActivityTracker.exe
echo =========================================
pause
