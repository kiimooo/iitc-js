@echo off
setlocal enabledelayedexpansion

echo.
echo IITC Plugin Bundle Creator
echo ============================
echo.
echo 1. Interactive Mode
echo 2. Essential Bundle (6 plugins)
echo 3. Full Bundle (18 plugins)
echo 4. Mapping Bundle (13 plugins)
echo 5. Analysis Bundle (10 plugins)
echo 6. Highlighter Bundle (10 plugins)
echo 7. Custom Selection
echo 8. Visual Plugin Selector (Browser)
echo 9. Exit
echo.
set /p choice="Select (1-9): "

if "%choice%"=="1" (
    echo.
    echo Starting interactive mode...
    python interactive_bundle_creator.py
    goto end
)

if "%choice%"=="2" (
    echo.
    echo Creating Essential Bundle...
    python quick_bundle.py --bundle essential
    goto end
)

if "%choice%"=="3" (
    echo.
    echo Creating Full Bundle...
    python quick_bundle.py --bundle full
    goto end
)

if "%choice%"=="4" (
    echo.
    echo Creating Mapping Bundle...
    python quick_bundle.py --bundle mapping
    goto end
)

if "%choice%"=="5" (
    echo.
    echo Creating Analysis Bundle...
    python quick_bundle.py --bundle analysis
    goto end
)

if "%choice%"=="6" (
    echo.
    echo Creating Highlighter Bundle...
    python quick_bundle.py --bundle highlighter
    goto end
)

if "%choice%"=="7" (
    echo.
    echo Available plugins:
    python quick_bundle.py --list-plugins
    echo.
    set /p plugins="Enter plugin IDs (space separated): "
    set /p name="Enter bundle name (default: custom): "
    if "!name!"=="" set name=custom
    echo.
    echo Creating custom bundle: !name!
    python quick_bundle.py --plugins !plugins! --name !name!
    goto end
)

if "%choice%"=="8" (
    echo.
    echo Opening Visual Plugin Selector...
    python quick_bundle.py --selector
    goto end
)

if "%choice%"=="9" (
    echo Goodbye!
    goto end
)

echo Invalid selection

:end
echo.
echo Generated bundles are in: build\bundles\
echo Drag the .user.js file to your browser to install.
echo.
pause