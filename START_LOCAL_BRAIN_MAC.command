#!/bin/bash

# Wechsel zum Verzeichnis des Skripts
cd "$(dirname "$0")"

echo "=========================================="
echo "   Local AI Brain - Mac Startup"
echo "=========================================="
echo ""

# 1. Check if Python3 is installed
if ! command -v python3 &> /dev/null
then
    echo "[ERROR] Python3 was not found."
    echo "Please install Python from python.org"
    exit
fi

# 2. Setup Virtual Environment
echo "[1/2] Setting up virtual environment and checking libraries..."
echo "(This may take a minute over slow connections...)"

if [ ! -d ".venv" ]; then
    echo "Creating new virtual environment (.venv)..."
    python3 -m venv .venv
fi

# Activate the virtual environment
source .venv/bin/activate

# Upgrade pip and install requirements (with visible output)
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

# 3. Start
echo "[2/2] Starting Local AI Brain..."
echo ""
echo "Your browser will open automatically."
python3 -m streamlit run app.py
