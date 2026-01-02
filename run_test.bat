@echo off
REM run_test.bat — runs tests on Windows
python -m pytest -q
exit /b %errorlevel%