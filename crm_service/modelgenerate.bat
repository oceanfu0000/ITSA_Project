@echo off
setlocal enabledelayedexpansion

REM Set working directory to the script's location (optional but safer)
cd /d "%~dp0"

REM Read .env file line by line
for /f "usebackq tokens=1,* delims==" %%A in (".env") do (
    if "%%A"=="DATABASE_URL" (
        set "DATABASE_URL=%%B"
    )
)

REM Show the URL to verify it's loaded
echo Using database URL: %DATABASE_URL%

REM Check if DATABASE_URL is still empty
if "%DATABASE_URL%"=="" (
    echo Error: DATABASE_URL not loaded from .env
    pause
    exit /b 1
)

REM Run sqlacodegen
sqlacodegen "%DATABASE_URL%" --outfile models.py

echo Done
pause
