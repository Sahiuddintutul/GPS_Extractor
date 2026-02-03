@echo off
REM GPS Extractor - Windows Batch Script
REM This script processes all Excel files in the Data File folder

cd /d "%~dp0Data File"

echo.
echo ========================================
echo   GPS Extractor - Windows
echo ========================================
echo.

python process_all_files.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Copying files to Output folder...
    copy *.xlsx "..\Output\" >nul
    echo.
    echo ✓ Complete! All files processed and saved to Output folder
    echo ✓ Check the Output folder for your results
) else (
    echo.
    echo ERROR: Python script failed. Make sure Python is installed.
    echo.
)

pause
