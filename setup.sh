#!/usr/bin/env bash
# setup.sh — create venv and install requirements (Linux / macOS)
set -euo pipefail
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo "Setup complete. Activate with: source .venv/bin/activate"