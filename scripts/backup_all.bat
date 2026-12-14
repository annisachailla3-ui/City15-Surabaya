@echo off
REM Backup database + konfigurasi GeoServer. Hentikan GeoServer dulu (Ctrl+C di jendela startup.bat).
set PG="C:\Program Files\PostgreSQL\16\bin"
set OUT=C:\city15-work
set /p PGPASSWORD=Password postgres: 
%PG%\pg_dump.exe -U postgres -h 127.0.0.1 -Fc -f %OUT%\city15_final.dump city15
robocopy C:\geoserver\data_dir %OUT%\geoserver_data_backup /E /XD logs
echo Selesai. Dump ke Drive DATA_BERSAMA\Backup. geoserver_data_backup berisi secret: simpan terbatas, JANGAN publish/commit.
