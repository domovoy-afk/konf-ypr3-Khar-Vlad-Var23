@echo off
setlocal
cd /d "%~dp0"
if not defined PYTHON set "PYTHON=python"
if /i "%~1"=="test" (
    "%PYTHON%" -m unittest discover -s tests -v
) else (
    "%PYTHON%" -m src %*
)
exit /b %ERRORLEVEL%
