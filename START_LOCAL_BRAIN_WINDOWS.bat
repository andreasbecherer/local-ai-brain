@echo off
title Local AI Brain - Setup & Start
setlocal enabledelayedexpansion

:: 1. Enter script directory
cd /d "%~dp0"

echo ==========================================
echo    Local AI Brain - Setup & Start
echo ==========================================
echo.

:: 2. Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python was not found!
    echo Please install Python from python.org and check the box "Add to PATH".
    pause
    exit /b
)

:: 3. Setup Virtual Environment
echo [1/2] Setting up virtual environment and checking libraries...
echo (This may take a minute over slow connections...)

if not exist ".venv" (
    echo Creating new virtual environment (.venv)...
    python -m venv .venv
)

:: Activate the virtual environment
call .venv\Scripts\activate

:: Upgrade pip and install requirements (with visible output)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

:: 4. Start the App
echo.
echo ==========================================
echo    NO VIRUS WARNING: 
echo    If you see yellow warnings regarding "watchmedo.exe":
echo    This is part of Streamlit 
echo    and completely harmless!
echo ==========================================
echo.
echo [2/2] Starting the user interface...
python -m streamlit run app.py

pause
