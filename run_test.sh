#!/bin/bash

# run_test.sh - Test execution script for Linux/macOS

set -e

echo "Running tests on Linux/macOS..."
echo "================================"

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "Virtual environment not activated. Activating..."
    source venv/bin/activate
fi

# Run main application to verify setup
echo "Verifying application setup..."
python -m app.main

# Run syntax check on all Python files
echo ""
echo "Running Python syntax checks..."
python -m py_compile app/*.py

echo ""
echo "================================"
echo "All tests passed successfully!"
exit 0
