@echo off
rem GateLock software-only Windows environment initialization
rem Initializes Python 3.12.10 venv and OSS CAD Suite, keeping venv first on PATH.

set "GATELOCK_ROOT=%~dp0"
if "%GATELOCK_ROOT:~-1%"=="\" set "GATELOCK_ROOT=%GATELOCK_ROOT:~0,-1%"
cd /d "%GATELOCK_ROOT%"

if not defined GATELOCK_VENV set "GATELOCK_VENV=S:\HST\gatelock_env312"
if not defined GATELOCK_OSS_ROOT set "GATELOCK_OSS_ROOT=S:\VLSI_Tools\oss-cad-suite"

if not exist "%GATELOCK_VENV%\Scripts\activate.bat" (
    echo [ERROR] Python venv activation script not found: "%GATELOCK_VENV%\Scripts\activate.bat" 1>&2
    exit /b 1
)
if not exist "%GATELOCK_OSS_ROOT%\environment.bat" (
    echo [ERROR] OSS CAD Suite environment script not found: "%GATELOCK_OSS_ROOT%\environment.bat" 1>&2
    exit /b 1
)

call "%GATELOCK_VENV%\Scripts\activate.bat"
if errorlevel 1 exit /b 1

call "%GATELOCK_OSS_ROOT%\environment.bat"
if errorlevel 1 exit /b 1

rem Re-prepend venv Scripts so Python 3.12.10 remains first on PATH ahead of OSS CAD Suite Python
set "PATH=%GATELOCK_VENV%\Scripts;%PATH%"
set "PYTHON_EXECUTABLE=%GATELOCK_VENV%\Scripts\python.exe"

exit /b 0
