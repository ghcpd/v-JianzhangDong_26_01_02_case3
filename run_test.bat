@echo off
IF NOT EXIST logs mkdir logs
set LOGFILE=logs\test_run.log
for /f "tokens=*" %%i in ('powershell -command "Get-Date -Format o"') do set TS=%%i
echo [%TS%] Running pytest>>%LOGFILE%
rem Use PowerShell Tee-Object to mirror output to file and console
powershell -NoProfile -Command "pytest -q | Tee-Object -FilePath '%CD%\%LOGFILE%'"
if %ERRORLEVEL% NEQ 0 (
  for /f "tokens=*" %%i in ('powershell -command "Get-Date -Format o"') do set TS=%%i
  echo [%TS%] TEST FAILED>>%LOGFILE%
  EXIT /B 1
)
for /f "tokens=*" %%i in ('powershell -command "Get-Date -Format o"') do set TS=%%i
echo [%TS%] TEST PASSED>>%LOGFILE%
EXIT /B 0
