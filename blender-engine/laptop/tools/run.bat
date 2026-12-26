@echo off
call "%~dp0env.bat"
if not exist "%PY%" (
  echo Run "1 SETUP" first.
  pause
  exit /b 1
)
"%PY%" "%~dp0render.py" %*
echo.
pause
