@echo off
echo ================================================================================
echo                   File Verification Script
echo ================================================================================
echo.

echo Checking required files...
echo.

echo [1] Checking piagapo-map.png in project root:
if exist "piagapo-map.png" (
    echo    ✓ FOUND: piagapo-map.png
    for %%A in ("piagapo-map.png") do echo       Size: %%~zA bytes
) else (
    echo    ✗ NOT FOUND: piagapo-map.png
)
echo.

echo [2] Checking piagapo-zones.geojson in data folder:
if exist "data\piagapo-zones.geojson" (
    echo    ✓ FOUND: data\piagapo-zones.geojson
    for %%A in ("data\piagapo-zones.geojson") do echo       Size: %%~zA bytes
) else (
    echo    ✗ NOT FOUND: data\piagapo-zones.geojson
)
echo.

echo [3] Checking soilwise.spec:
if exist "soilwise.spec" (
    echo    ✓ FOUND: soilwise.spec
) else (
    echo    ✗ NOT FOUND: soilwise.spec
)
echo.

echo [4] Checking SoilWise directory structure:
if exist "SoilWise\main.py" (
    echo    ✓ FOUND: SoilWise\main.py
) else (
    echo    ✗ NOT FOUND: SoilWise\main.py
)
echo.

echo ================================================================================
echo.
pause