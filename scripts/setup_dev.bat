@echo off
REM Siapkan lingkungan kerja (jalankan dari folder repo city15): scripts\setup_dev.bat
cd /d %~dp0..
if not exist .venv py -3.12 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt
if not exist .env copy .env.example .env
echo.
echo Selesai. Buka file .env lalu isi DB_USER dan DB_PASSWORD (lihat LANGKAH_A4.md bagian 3).
