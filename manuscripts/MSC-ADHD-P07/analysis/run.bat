@echo off
cd /d "%~dp0"
python -B simulate.py %*
exit /b %errorlevel%
