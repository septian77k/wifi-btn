@echo off
title Remote Click Server
color 0A

echo.
echo ========================================
echo    Remote Click - Starting Server
echo ========================================
echo.

REM Cek apakah Python terinstall
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python tidak ditemukan!
    echo Silakan install Python terlebih dahulu.
    pause
    exit /b 1
)

REM Cek apakah dependencies sudah terinstall
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Jalankan server
echo [INFO] Starting server...
echo.
python server.py

pause
