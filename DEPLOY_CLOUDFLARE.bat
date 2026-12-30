@echo off
title DHANZIQ - Deploy to Cloudflare (Permanent)
cd /d "%~dp0"

echo ========================================================
echo   DHANZIQ - Permanent Cloudflare Hosting Deployer
echo   Target Worker : dhanziq-college
echo   Database      : dhanziq-college-db (Cloudflare D1)
echo   Live URL      : https://dhanziq-college.dhanziq.workers.dev
echo ========================================================
echo.
echo Step 1 of 2: Sign in to Cloudflare (browser will open).
echo              Sign in as dhanushe411@gmail.com and click Allow.
echo.
call wrangler.cmd login
if errorlevel 1 (
    echo.
    echo [ERROR] Cloudflare login did not complete. Please run this file again.
    pause
    exit /b 1
)

echo.
echo Step 2 of 2: Uploading DHANZIQ website (71 files + PDFs + D1 API)...
echo.
call wrangler.cmd deploy
if errorlevel 1 (
    echo.
    echo [ERROR] Deployment failed. Copy the error above and share it.
    pause
    exit /b 1
)

echo.
echo ========================================================
echo   SUCCESS! Your DHANZIQ website is now LIVE 24/7 at:
echo   https://dhanziq-college.dhanziq.workers.dev
echo ========================================================
echo.
start "" "https://dhanziq-college.dhanziq.workers.dev"
pause
