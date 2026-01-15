@echo off
setlocal enabledelayedexpansion

cls
color 0A
echo ================================================================================
echo                  SoilWise - Force Rebuild System
echo ================================================================================
echo.

REM Kill ALL Python and SoilWise processes
echo [*] Force killing all related processes...
taskkill /F /IM SoilWise.exe 2>nul
taskkill /F /IM python.exe 2>nul
taskkill /F /IM pythonw.exe 2>nul
timeout /t 2 /nobreak >nul

REM Try multiple times to remove directories
echo [*] Removing old build directories...
for /L %%i in (1,1,3) do (
    if exist "dist" (
        rmdir /s /q dist 2>nul
        timeout /t 1 /nobreak >nul
    )
    if exist "build" (
        rmdir /s /q build 2>nul
        timeout /t 1 /nobreak >nul
    )
)

if exist "dist" (
    echo [ERROR] Could not remove dist folder - something is still using it!
    echo Please close ALL applications and try again.
    echo.
    pause
    exit /b 1
)

echo [OK] Directories cleaned
echo.

REM Now run the normal rebuild with --noconfirm flag
echo [*] Starting rebuild...
echo.

REM Activate virtual environment
call soilwise_env\Scripts\activate.bat

REM Build with --noconfirm to skip the prompt
python -m PyInstaller --clean --noconfirm soilwise.spec

if errorlevel 1 (
    color 0C
    echo.
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Build complete!
echo.
pause