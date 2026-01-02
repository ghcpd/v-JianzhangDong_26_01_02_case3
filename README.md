# Project — environment & testing

Overview
- This repo contains a small example `app` package plus test infrastructure.
- I fixed technical debt (password storage, storage API, permission handling, utils) and added tests and automation.

Generated files
- `tests/` — unit tests (pytest)
- `run_test.sh`, `run_test.bat` — run test-suite (Linux/macOS and Windows)
- `auto_test.py` — detects OS/Docker and runs the correct test script, logs to `logs/test_run.log`
- `setup.sh` — creates virtualenv and installs requirements
- `Dockerfile` — container image that runs the test-suite
- `report.json` — structured technical-debt report

Setup
1. Linux / macOS
   - ./setup.sh
2. Windows
   - python -m venv .venv
   - .venv\Scripts\activate
   - pip install -r requirements.txt
3. Docker
   - docker build -t mini-app .
   - docker run --rm mini-app

Running tests
- Linux/macOS: ./run_test.sh
- Windows: run_test.bat
- Automatic: python auto_test.py (logs to `logs/test_run.log`)

Checking logs
- `logs/test_run.log` contains timestamped runs and a final line `TEST PASSED` or `TEST FAILED`.
