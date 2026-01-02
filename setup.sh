#!/bin/bash

# setup.sh - Environment setup script for Linux/macOS

set -e

echo "=================================================="
echo "Setting up Python environment for Linux/macOS"
echo "=================================================="

# Check if Python 3.11+ is installed
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create logs directory
mkdir -p logs

echo "=================================================="
echo "Setup completed successfully!"
echo "=================================================="
echo ""
echo "To activate the environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run tests, use:"
echo "  ./run_test.sh"
echo ""
echo "To run auto_test.py, use:"
echo "  python auto_test.py"
