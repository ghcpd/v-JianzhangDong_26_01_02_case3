@echo off
REM Run the pytest test-suite using the current Python interpreter so the
REM repository root is available on sys.path.
python -m pytest -q
IF %ERRORLEVEL% EQU 0 (
    echo TESTS PASSED
    exit /b 0
) ELSE (
    echo TESTS FAILED
    exit /b 1
)
