# Project

This repository contains a small sample application with improved code quality, tests and automation to reproduce and verify changes.

## Files added/modified

- `app/` - application package (modules: `main`, `user`, `post`, `storage`, `utils`)
- `tests/` - pytest unit and integration tests
- `report.json` - structured list of technical debt findings and proposed fixes
- `run_test.sh` - run tests on Linux/macOS and write logs to `logs/test_run.log`
- `run_test.bat` - run tests on Windows and write logs to `logs/test_run.log`
- `setup.sh` - helper for setting up a Python venv on Linux/macOS
- `setup.bat` - helper for setting up a Python venv on Windows
- `auto_test.py` - detects environment and runs appropriate test script, logs results
- `Dockerfile` - basic container image able to run tests
- `requirements.txt` - includes `pytest` and other runtime dependencies
- `logs/test_run.log` - test run logs (created when running tests)

## Setup

Linux/macOS:

1. Ensure Python 3.11+ is installed
2. Run `./setup.sh`
3. Activate the created venv via `source .venv/bin/activate`

Windows (PowerShell):

1. Ensure Python 3.11+ is installed
2. Run `.uild\setup.bat` or create a virtual environment manually

## Running tests

- Linux/macOS: `./run_test.sh`
- Windows (cmd): `run_test.bat`

All test output and a final status line will be appended to `logs/test_run.log`. Look for a final line `TEST PASSED` or `TEST FAILED` along with a UTC timestamp.

## Automatic test runner

Run `python auto_test.py` — it will detect the environment (Windows/Linux/Docker) and run the corresponding test script, appending logs to `logs/test_run.log`. The script exits with the same status code as the underlying test script.

## Notes

- Passwords are now stored as salted PBKDF2-HMAC-SHA256 hashes.
- Storage operations are protected by a basic threading lock.
- Basic unit tests and a small integration test were added.
