@echo off
REM Build script to create standalone executable
REM This rebuilds the .exe from main.py

echo ====================================
echo Notepad App - Building Executable
echo ====================================
echo.

REM Get Python executable path
for /f "tokens=*" %%i in ('where python') do set PYTHON_PATH=%%i

if "%PYTHON_PATH%"=="" (
    echo ERROR: Python not found in PATH
    echo Please ensure Python is installed and added to PATH
    pause
    exit /b 1
)

echo Python found at: %PYTHON_PATH%
echo.
echo Building executable...
echo.

REM Run PyInstaller
%PYTHON_PATH% -m PyInstaller --onefile --windowed --name "Notepad_Autofill" main.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ====================================
    echo Build completed successfully!
    echo ====================================
    echo.
    echo Your executable is at: dist\Notepad_Autofill.exe
    echo.
    pause
) else (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)
