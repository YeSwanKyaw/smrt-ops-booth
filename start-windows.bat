@echo off
title SMRT Ops Centre - booth server
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  python server.py
) else (
  py server.py
)
if errorlevel 1 (
  echo.
  echo Could not start. Is Python installed? Get it from python.org and tick "Add Python to PATH".
)
pause
