#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Create venv if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate
source .venv/bin/activate

# Install/update dependencies
pip install -q -e .

# Launch
echo "Starting Auf Deutsch at http://127.0.0.1:8000"
auf-deutsch
