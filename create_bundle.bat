@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo.
echo IITC Plugin Bundle Creator
echo ============================
echo.
echo Please select creation method:
echo   1. Interactive mode (Recommended)
echo   2. Quick create predefined bundle
echo   3. View all available plugins
echo   4. Search plugins
echo   5. Exit
echo.
set /p choice="Please select (1-5): "

if "%choice%"=="1" (
    echo.
    echo Starting interactive mode...
    python interactive_bundle_creator.py
    goto end
)

if "%choice%"=="2" (
    echo.
    echo Available predefined bundles:
    python quick_bundle.py --list-bundles
    echo.
    set /p bundle="Enter bundle name (essential/full/mapping/analysis/highlighter/machina): "
    echo.
    echo Creating bundle: !bundle!
    python quick_bundle.py --bundle !bundle!
    goto end
)

if "%choice%"=="3" (
    echo.
    echo Showing all available plugins...
    python quick_bundle.py --list-plugins
    goto end
)

if "%choice%"=="4" (
    echo.
    set /p query="Enter search keyword: "
    echo.
    echo Search results:
    python quick_bundle.py --search "!query!"
    goto end
)

if "%choice%"=="5" (
    echo Goodbye!
    goto end
)

echo Invalid selection

:end
echo.
pause