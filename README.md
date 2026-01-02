# Project README

## Overview

This project is a simple user and post management system. It includes modules for user registration/login and post creation/listing. All technical debt issues have been identified and fixed as per the report.json.

Generated files:
- report.json: JSON file containing identified technical debt issues and fixes.
- Dockerfile: For containerized testing.
- setup.sh: Setup script for Linux/macOS.
- run_test.sh: Test runner for Linux/macOS.
- run_test.bat: Test runner for Windows.
- auto_test.py: Automatic test execution script that detects environment and runs appropriate tests.
- logs/test_run.log: Log file for test outputs.

## Setup Instructions

### Prerequisites
- Python 3.9+
- pip

### Installation
1. Clone or download the project.
2. Run the setup script based on your OS:
   - Linux/macOS: `./setup.sh`
   - Windows: `pip install -r requirements.txt` (no setup.bat, use pip directly)

### For Docker
Build the image: `docker build -t myapp .`
Run tests: `docker run myapp`

## Running Tests

### Manual
- Linux/macOS: `./run_test.sh`
- Windows: `run_test.bat`

### Automatic
Run `python auto_test.py` to automatically detect the environment (Windows/Linux) and execute the corresponding test script. It will log all output to `logs/test_run.log` with a timestamp and final status (TEST PASSED or TEST FAILED).

## Checking Logs
After running tests via `auto_test.py`, check `logs/test_run.log` for detailed output. The final line will indicate TEST PASSED or TEST FAILED based on the test script's exit code.