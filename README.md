# oswe-mini-m23a1s255 — small app

Overview
- This repo contains a tiny example app under `app/` (user/post/storage/utils).
- I fixed several technical-debt issues (secure password storage, central storage
  abstraction, consistent APIs), added unit tests and environment scripts.

Generated files (what they do)
- `report.json` — structured technical-debt report
- `tests/` — pytest unit tests that validate the fixes
- `run_test.sh` / `run_test.bat` — platform test runners
- `auto_test.py` — detects environment, runs the correct runner, writes `logs/test_run.log`
- `setup.sh` — helper to create a virtualenv and install dependencies
- `Dockerfile` — container image that can run the test-suite

Quickstart (macOS / Linux)
1. ./setup.sh
2. ./run_test.sh
3. ./auto_test.py  # writes logs/test_run.log

Quickstart (Windows)
1. python -m venv .venv
2. .venv\Scripts\pip.exe install -r requirements.txt
3. run_test.bat
4. python auto_test.py

Using Docker
- docker build -t oswe-mini .
- docker run --rm oswe-mini

Logs
- `logs/test_run.log` contains timestamped test output and a final `TEST PASSED/TEST FAILED` line.

If you want me to open a PR with these changes or run the tests here, tell me and
I will run them and fix any remaining issues. ✅
