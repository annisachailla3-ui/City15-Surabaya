@echo off
REM Demo publik sementara: Streamlit + Cloudflare Quick Tunnel (HANYA ke Streamlit, bukan GeoServer admin/DB)
cd /d %~dp0..
call .venv\Scripts\activate.bat
start "City15 Streamlit" cmd /k python -m streamlit run app.py --server.address 127.0.0.1
timeout /t 10 >nul
start "City15 Tunnel" cmd /k cloudflared tunnel --url http://127.0.0.1:8501
echo Salin URL https://...trycloudflare.com dari jendela Tunnel, uji dari HP (jaringan lain). Jangan tutup kedua jendela.
