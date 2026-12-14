@echo off
REM Restore dump ke database BARU "city15". Pakai: scripts\restore_dump.bat C:\city15-work\city15_v1.dump
set PGBIN=C:\Program Files\PostgreSQL\16\bin
set DUMP=%~1
if "%DUMP%"=="" goto usage
if not exist "%DUMP%" goto nofile
set /p PGPASSWORD=Password user postgres: 
"%PGBIN%\psql.exe" -U postgres -h 127.0.0.1 -tc "SELECT 1 FROM pg_database WHERE datname='city15'" | findstr 1 >nul
if %errorlevel%==0 goto exists
"%PGBIN%\createdb.exe" -U postgres -h 127.0.0.1 city15
"%PGBIN%\psql.exe" -U postgres -h 127.0.0.1 -d city15 -c "CREATE EXTENSION IF NOT EXISTS postgis;"
"%PGBIN%\pg_restore.exe" -U postgres -h 127.0.0.1 -d city15 --no-owner --no-privileges "%DUMP%"
echo.
echo Pesan "already exists" untuk extension postgis boleh diabaikan. Cek jumlah data:
"%PGBIN%\psql.exe" -U postgres -h 127.0.0.1 -d city15 -c "SELECT kategori, count(*) FROM v_fasilitas GROUP BY kategori ORDER BY 1;"
goto end
:usage
echo Pakai: scripts\restore_dump.bat C:\city15-work\city15_v1.dump
goto end
:nofile
echo File dump tidak ditemukan: %DUMP%
goto end
:exists
echo Database city15 sudah ada. Jangan restore ke database berisi data; hapus lewat pgAdmin atau pakai nama lain.
:end
