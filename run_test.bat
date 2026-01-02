@echo off
REM run_test.bat - Test execution script for Windows

echo Running tests on Windows...
echo ================================

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Run main application to verify setup
echo Verifying application setup...
python -m app.main
if errorlevel 1 (
    echo Test failed with exit code %errorlevel%
    exit /b 1
)

REM Run syntax check on all Python files
echo.
echo Running Python syntax checks...
python -m py_compile app\__init__.py
python -m py_compile app\main.py
python -m py_compile app\post.py
python -m py_compile app\user.py
python -m py_compile app\storage.py
python -m py_compile app\utils.py
if errorlevel 1 (
    echo Syntax check failed with exit code %errorlevel%
    exit /b 1
)

echo.
echo ================================
echo All tests passed successfully!
exit /b 0
