@echo off
echo ========================================
echo FileWiper - Building EXE
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Install requirements
echo.
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo Failed to install dependencies
    pause
    exit /b 1
)

REM Build EXE with PyInstaller
echo.
echo Building filewiper.exe...
pyinstaller --onefile ^
    --windowed ^
    --icon=NONE ^
    --name=filewiper ^
    --distpath=./dist ^
    --buildpath=./build ^
    --specpath=./build ^
    --add-data="filewiper.py;." ^
    filewiper.py

if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build completed successfully!
echo filewiper.exe is ready in the 'dist' folder
echo ========================================
pause
