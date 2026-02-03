@echo off
REM GPS Extractor - One-Click Installer for Windows
REM This script installs Python and all required packages

title GPS Extractor - Installation

echo.
echo ========================================
echo   GPS EXTRACTOR - ONE CLICK INSTALLER
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Python is not installed or not in PATH!
    echo.
    echo Please install Python first:
    echo 1. Go to: https://www.python.org/downloads/
    echo 2. Download Python 3.10 or higher
    echo 3. During installation, CHECK "Add Python to PATH"
    echo 4. Click "Install Now"
    echo 5. Restart your computer
    echo 6. Run this installer again
    echo.
    pause
    exit /b 1
)

echo ✓ Python found!
python --version
echo.

echo Installing required packages...
echo (This may take a few minutes)
echo.

REM Install required packages
pip install pandas openpyxl

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo ✓ INSTALLATION COMPLETE!
    echo ========================================
    echo.
    echo You are all set! Now you can:
    echo.
    echo 1. Add your Excel files to: Data File folder
    echo 2. Double-click: run_extraction.bat
    echo 3. Check results in: Output folder
    echo.
    echo.
) else (
    echo.
    echo ERROR: Installation failed!
    echo Please try again or check your internet connection.
    echo.
)

pause
