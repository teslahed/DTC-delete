@echo off
rem Check Python + tkinter (stdlib-only GUI, no venv), then start the DTC GUI.
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if errorlevel 1 (
    set "PYCMD=python"
) else (
    set "PYCMD=py -3"
)
%PYCMD% -c "import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)" >nul 2>nul
if errorlevel 1 (
    echo Python 3.12 or newer is required. Install it from python.org.
    exit /b 1
)
%PYCMD% -c "import tkinter" 2>nul
if errorlevel 1 (
    echo Tkinter is missing. Reinstall Python from python.org with the tcl/tk option enabled.
    exit /b 1
)

%PYCMD% tools\make_icons.py
if errorlevel 1 echo Icon build failed - starting with the previous icon (or none).
%PYCMD% launcher.py

%PYCMD% dtc_gui.py %*