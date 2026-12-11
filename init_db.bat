@echo off
setlocal
cd /d "%~dp0"

if not defined PG_BIN set "PG_BIN=C:\Program Files\PostgreSQL\17\bin"
set "PATH=%PG_BIN%;%PATH%"

psql -h localhost -p 5432 -U postgres -d postgres -v ON_ERROR_STOP=1 -f database\bootstrap.sql

if errorlevel 1 (
    echo Database initialization failed.
    exit /b 1
)

echo Database initialization completed.