@echo off
REM Meeting Transcriber Launcher for Windows
setlocal EnableDelayedExpansion

echo ================================
echo Meeting Transcriber Launcher
echo ================================
echo.

REM Check if Python is installed and get version
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Verify Python 3.8+
for /f "tokens=2 delims= " %%v in ('python --version 2^>^&1') do set PYVER=%%v
for /f "tokens=1,2 delims=." %%a in ("!PYVER!") do (
    set PYMAJOR=%%a
    set PYMINOR=%%b
)

if !PYMAJOR! LSS 3 (
    echo ERROR: Python !PYVER! detected. Requires Python 3.8+
    pause
    exit /b 1
)
if !PYMAJOR! EQU 3 if !PYMINOR! LSS 8 (
    echo ERROR: Python !PYVER! detected. Requires Python 3.8+
    pause
    exit /b 1
)

echo [OK] Python !PYVER!

REM Change to script directory
cd /d "%~dp0"

REM Check if requirements are installed
set NEEDS_INSTALL=0
python -c "import sounddevice" >nul 2>&1 || set NEEDS_INSTALL=1
python -c "import numpy" >nul 2>&1 || set NEEDS_INSTALL=1
python -c "import openai" >nul 2>&1 || set NEEDS_INSTALL=1

if !NEEDS_INSTALL! EQU 1 (
    echo.
    echo Some required packages are missing.
    set /p CONFIRM="Install them now? (y/n): "
    if /i "!CONFIRM!"=="y" (
        pip install -r requirements.txt
        if errorlevel 1 (
            echo ERROR: Failed to install packages
            pause
            exit /b 1
        )
    ) else (
        echo Please run: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

REM Check for API key
if "%OPENAI_API_KEY%"=="" (
    echo.
    echo ERROR: OpenAI API key not found!
    echo.
    echo Please set your API key:
    echo   set OPENAI_API_KEY=sk-your-key-here
    echo.
    echo Or set it permanently in System Environment Variables:
    echo   1. Search "Environment Variables" in Start Menu
    echo   2. Click "Edit system environment variables"
    echo   3. Click "Environment Variables" button
    echo   4. Under "User variables", click "New"
    echo   5. Variable name: OPENAI_API_KEY
    echo   6. Variable value: sk-your-key-here
    pause
    exit /b 1
)

echo [OK] API key configured
echo.

REM Run the transcriber
python meeting_transcriber.py

if errorlevel 1 (
    echo.
    echo Transcriber exited with an error.
)

pause
