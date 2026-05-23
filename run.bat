@echo off
title Desktop Activity Tracker

:: Check Python
python --version >nul 2>&1 || (
    echo ERROR: Python not found. Install Python 3.11+ from python.org
    pause & exit /b 1
)

:: Create venv if missing
if not exist venv\ (
    echo [Setup] Creating virtual environment...
    python -m venv venv
)

:: Activate
call venv\Scripts\activate

:: Install deps
echo [Setup] Installing dependencies...
pip install -q -r requirements.txt

:: Copy env if missing
if not exist .env (
    copy .env.example .env >nul
    echo [Setup] Created .env from template. Edit it to connect to backend.
)

:: Launch
echo [Launch] Starting Desktop Activity Tracker...
python main.py
