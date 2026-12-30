@echo off
title DHANZIQ Local Server + SQLite Database
echo ============================================
echo   DHANZIQ College Portal - Local DB Server
echo   Database: data\dhanziq.db (SQLite)
echo   URL:      http://localhost:8000/login.html
echo ============================================
start "" "http://localhost:8000/login.html"
python "%~dp0server.py"
pause
