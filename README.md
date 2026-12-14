# City15 — Everything closer to you
Mini geoportal analisis aksesibilitas fasilitas sehari-hari di Kota Surabaya (Tugas Besar IIG, Teknik Geomatika ITS).
Stack: Python 3.12, Streamlit + Folium, PostgreSQL 16 + PostGIS, GeoServer (WMS/WFS). Kontrak teknis: `PROJECT_SPEC.md`.

## 1. Instalasi (Windows)
1. Python 3.12 (centang *Add python.exe to PATH*), VS Code, GitHub Desktop.
2. PostgreSQL 16 (Server, pgAdmin 4, Stack Builder, Command Line Tools; port 5432). Lewat Stack Builder pasang **PostGIS** untuk PG16.
3. pgAdmin → buat database `city15` → Query Tool: `CREATE EXTENSION IF NOT EXISTS postgis;`

## 2. Restore database
1. Unduh `city15_v1.dump` dari Drive (folder backup; lihat bagian Link Drive).
2. pgAdmin → klik kanan `city15` → Restore → Format *Custom* → pilih dump → aktifkan *No owner* dan *No privileges* → Restore. Gunakan database kosong agar tidak duplikat.
3. Buat role pembaca (password lokal, jangan masuk repo):
   ```sql
   CREATE ROLE city15_reader LOGIN PASSWORD 'GANTI_PASSWORD';
   GRANT CONNECT ON DATABASE city15 TO city15_reader;
   GRANT USAGE ON SCHEMA public TO city15_reader;
   GRANT SELECT ON ALL TABLES IN SCHEMA public TO city15_reader;
   ```

## 3. Konfigurasi dan menjalankan
```
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
copy .env.example .env      (isi DB_PASSWORD secara lokal; .env tidak di-commit)
python -m streamlit run app.py
```
Buka http://localhost:8501.

## 4. Sumber data
OpenStreetMap (Overpass API), © OpenStreetMap contributors, lisensi ODbL. Query dan snapshot tersimpan di Drive; data diolah A1 menjadi `city15.gpkg`. OSM bisa tidak lengkap.

## 5. Cara uji
- Tiga query spasial: `database/queries.sql`; QA: `database/qa.sql` (OK/PERIKSA).
- WMS/WFS: `http://localhost:8080/geoserver/city15/ows?service=WMS&request=GetCapabilities` (dan `WFS`); klien 1 QGIS, klien 2 `geoserver/test_ogc.py`.

## 6. Link Drive internal (khusus kelompok, repo private)
TUBES_GEOPORTAL_KEL1: https://drive.google.com/drive/folders/1GSoVaGIEWgJL1o3qANqezeGCqrObjkLy

Tidak ada kredensial di repo ini. Atribusi: © OpenStreetMap contributors (ODbL).
