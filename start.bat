@echo off
title Employee Management System - Start Script

echo.
echo ========================================
echo Starting MongoDB Service...
echo ========================================
net start MongoDB >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ MongoDB service started.
) else (
    echo ⚠️ MongoDB may already be running or failed to start.
)

echo.
echo ========================================
echo Starting FastAPI Server...
echo ========================================
cd /d "%~dp0"
uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause