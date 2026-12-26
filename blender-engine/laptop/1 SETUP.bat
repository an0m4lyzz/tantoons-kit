@echo off
title Tantoons setup
call "%~dp0tools\env.bat"
cd /d "%~dp0tools"
echo Downloading Python, Blender and ffmpeg into this folder. About 500 MB, needs internet.
echo.
if exist uv.exe goto haveuv
curl.exe -fL --retry 3 -o uv.zip https://files.pythonhosted.org/packages/bf/58/06a44d31faa6c149eb8ff52b5f8788a1a7ab49a99600d648c49c96d0f53d/uv-0.14.0-py3-none-win_amd64.whl || goto fail
certutil -hashfile uv.zip SHA256 | findstr /i bf2aa77b0798ddc74520593c4a89f37deca603761eec08a792587a934f42ecb3 >nul || goto badhash
if not exist uvx mkdir uvx
tar.exe -xf uv.zip -C uvx || goto fail
for /r uvx %%F in (uv.exe) do if exist "%%F" copy /y "%%F" uv.exe >nul
del uv.zip
if not exist uv.exe goto fail
:haveuv
if not exist "%PY%" uv.exe venv --python 3.13 env || goto fail
uv.exe pip install --python "%PY%" bpy==5.3.1 numpy opencv-python-headless pycairo pillow imageio-ffmpeg==0.8.2 || goto fail
echo.
echo Checking the graphics card...
"%PY%" check_gpu.py
echo.
echo SETUP FINISHED. Next: "2 TEST 10 seconds".
pause
exit /b 0
:badhash
echo The download does not match what was expected, so it was not used.
del uv.zip
:fail
echo.
echo SETUP DID NOT FINISH. Take a photo of this window.
pause
exit /b 1
