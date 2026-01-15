@echo off
setlocal enabledelayedexpansion

REM ============================================================================
REM  SoilWise - Complete Rebuild Script
REM  This script rebuilds both the application and installer
REM ============================================================================

cls
color 0A
echo.
echo ================================================================================
echo                    SoilWise - Complete Build System
echo ================================================================================
echo  Version: 1.0.0
echo  Date: %date% %time%
echo ================================================================================
echo.

REM Check if running in correct directory
if not exist "soilwise.spec" (
    color 0C
    echo [ERROR] soilwise.spec not found!
    echo Please run this script from the project root directory.
    echo.
    pause
    exit /b 1
)

REM ============================================================================
REM Step 1: Activate Virtual Environment
REM ============================================================================
echo [1/6] Activating virtual environment...
echo.

if not exist "soilwise_env\Scripts\activate.bat" (
    color 0C
    echo [ERROR] Virtual environment not found!
    echo Expected location: soilwise_env\Scripts\activate.bat
    echo.
    echo Please create virtual environment first:
    echo   python -m venv soilwise_env
    echo   soilwise_env\Scripts\activate.bat
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

call soilwise_env\Scripts\activate.bat
if errorlevel 1 (
    color 0C
    echo [ERROR] Failed to activate virtual environment!
    pause
    exit /b 1
)

echo [OK] Virtual environment activated
echo.

REM ============================================================================
REM Step 2: Verify Required Files
REM ============================================================================
echo [2/6] Verifying required files...
echo.

set MISSING_FILES=0

if not exist "soilwise.spec" (
    echo [MISSING] soilwise.spec
    set MISSING_FILES=1
)

if not exist "LICENSE.txt" (
    echo [MISSING] LICENSE.txt
    set MISSING_FILES=1
)

if not exist "soilwise-installer.iss" (
    echo [MISSING] soilwise-installer.iss
    set MISSING_FILES=1
)

if not exist "SoilWise\assets\images\SOILWISE.ico" (
    echo [WARNING] SOILWISE.ico not found - installer will use default icon
)

if !MISSING_FILES! equ 1 (
    color 0C
    echo.
    echo [ERROR] Required files are missing!
    pause
    exit /b 1
)

echo [OK] All required files present
echo.

REM ============================================================================
REM Step 3: Clean Old Builds
REM ============================================================================
echo [3/6] Cleaning old builds...
echo.

if exist "build" (
    echo   - Removing build\ directory...
    rmdir /s /q build 2>nul
)

if exist "dist" (
    echo   - Removing dist\ directory...
    rmdir /s /q dist 2>nul
)

if exist "installer_output" (
    echo   - Cleaning installer_output\ directory...
    del /q installer_output\*.exe 2>nul
)

REM Wait a moment for file system
timeout /t 1 /nobreak >nul

echo [OK] Cleanup complete
echo.

REM ============================================================================
REM Step 4: Build Application with PyInstaller
REM ============================================================================
echo [4/6] Building application with PyInstaller...
echo.
echo   This may take several minutes...
echo.

python -m PyInstaller --clean soilwise.spec

if errorlevel 1 (
    color 0C
    echo.
    echo [ERROR] PyInstaller build failed!
    echo Check the error messages above for details.
    echo.
    pause
    exit /b 1
)

REM Verify PyInstaller output
if not exist "dist\SoilWise\SoilWise.exe" (
    color 0C
    echo.
    echo [ERROR] SoilWise.exe not found in dist\SoilWise\
    echo PyInstaller may have failed silently.
    echo.
    pause
    exit /b 1
)

echo.
echo [OK] PyInstaller build successful!
echo   Location: dist\SoilWise\SoilWise.exe

REM Get file size
for %%A in ("dist\SoilWise\SoilWise.exe") do (
    set SIZE=%%~zA
    set /a SIZE_MB=!SIZE! / 1048576
    echo   Size: !SIZE_MB! MB
)
echo.

REM ============================================================================
REM Step 5: Build Installer with Inno Setup
REM ============================================================================
echo [5/6] Creating installer with Inno Setup...
echo.

if not exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
    color 0E
    echo [WARNING] Inno Setup not found at default location!
    echo Expected: C:\Program Files (x86)\Inno Setup 6\ISCC.exe
    echo.
    echo Skipping installer creation...
    echo You can manually compile soilwise-installer.iss
    echo.
    goto :SKIP_INSTALLER
)

"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" "soilwise-installer.iss"

if errorlevel 1 (
    color 0E
    echo.
    echo [WARNING] Inno Setup compilation had issues
    echo Check the output above for details.
    echo.
    goto :SKIP_INSTALLER
)

echo [OK] Installer created successfully!
echo.

:SKIP_INSTALLER

REM ============================================================================
REM Step 6: Verify Final Output
REM ============================================================================
echo [6/6] Verifying build output...
echo.

set BUILD_SUCCESS=1

REM Check application
if exist "dist\SoilWise\SoilWise.exe" (
    echo [OK] Application: dist\SoilWise\SoilWise.exe
) else (
    echo [FAIL] Application not found!
    set BUILD_SUCCESS=0
)

REM Check installer
if exist "installer_output\SoilWise_Setup_v1.0.exe" (
    echo [OK] Installer: installer_output\SoilWise_Setup_v1.0.exe
    
    REM Get installer size
    for %%A in ("installer_output\SoilWise_Setup_v1.0.exe") do (
        set SIZE=%%~zA
        set /a SIZE_MB=!SIZE! / 1048576
        echo     Size: !SIZE_MB! MB
    )
) else (
    echo [SKIP] Installer not created
)

echo.

REM ============================================================================
REM Final Summary
REM ============================================================================
echo ================================================================================
if !BUILD_SUCCESS! equ 1 (
    color 0A
    echo                         BUILD SUCCESSFUL!
    echo ================================================================================
    echo.
    echo  Output Files:
    echo   - Application:  dist\SoilWise\SoilWise.exe
    if exist "installer_output\SoilWise_Setup_v1.0.exe" (
        echo   - Installer:    installer_output\SoilWise_Setup_v1.0.exe
    )
    echo.
    echo  Next Steps:
    echo   1. Test the application: dist\SoilWise\SoilWise.exe
    if exist "installer_output\SoilWise_Setup_v1.0.exe" (
        echo   2. Test the installer: installer_output\SoilWise_Setup_v1.0.exe
        echo   3. Distribute: installer_output\SoilWise_Setup_v1.0.exe
    )
    echo.
) else (
    color 0C
    echo                         BUILD FAILED!
    echo ================================================================================
    echo.
    echo  Please check the error messages above.
    echo.
)
echo ================================================================================
echo.

REM Log build info
echo Build completed at %date% %time% > build.log
echo Application: dist\SoilWise\SoilWise.exe >> build.log
if exist "installer_output\SoilWise_Setup_v1.0.exe" (
    echo Installer: installer_output\SoilWise_Setup_v1.0.exe >> build.log
)

echo [INFO] Build log saved to: build.log
echo.

REM Deactivate virtual environment
call deactivate 2>nul

pause