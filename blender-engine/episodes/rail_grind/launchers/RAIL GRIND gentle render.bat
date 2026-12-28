@echo off
title Tantoons - The Rail Grind render (gentle)
cd /d "%~dp0rail_grind"
set PYTHONUTF8=1
"%~dp0env\Scripts\python.exe" render.py gentle
echo.
pause
