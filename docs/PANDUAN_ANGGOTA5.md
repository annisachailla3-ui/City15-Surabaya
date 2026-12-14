# Panduan Anggota 5 (Integrasi, GeoServer, Hosting)
Branch: `feature/server`. Milikmu: PROJECT_SPEC.md, requirements.txt, .gitignore, .env.example, README.md, geoserver/, scripts/, docs/A5_*.

## HARI 1 — Setup (mulai paling awal)
1. **Repo:** github.com/new → nama `city15` → *Private* → Add README → Create. Settings → Collaborators → Add people (4 anggota) → minta Accept. Kirim URL ke grup.
2. **Drive:** pakai folder yang sudah ada, `TUBES_GEOPORTAL_KEL1` (lihat `docs/STRUKTUR_DRIVE.md`). Tambahkan yang belum ada: `Anggota 04_...`, `Anggota 05_...`, `DATA_BERSAMA` (Raw, Clean, Backup), `LAPORAN_DEMO` (Evaluasi, Laporan, Demo). Pastikan 4 anggota lain berstatus Editor. Buat Google Sheet **Bukti** (kolom: filename, PIC, tahap, deskripsi, hasil, tanggal, link_drive) di `SCREENSHOOT`, dan Google Docs laporan di `LAPORAN_DEMO/Laporan`. Isi `Buat di GITHUB` hanya dengan file yang akan di-commit.
3. **Clone:** GitHub Desktop → Clone `city15` ke `C:\city15-work\city15`. Salin isi folder **`city15_repo_awal`** (kerangka sesuai PDF) ke folder itu. Jangan salin zip lengkap `city15` ke `main`; itu hanya referensi kode.
4. **Cek `.gitignore`:** pastikan ada `.env`, `local_data/`, `*.dump`, `*.gpkg`. Di GitHub Desktop → Changes, **.env tidak boleh tercentang/terlihat**.
5. **Commit awal ke main:** Summary `Initial project skeleton` → Commit to main → Push. Beri kabar grup: *repo siap, clone sekarang*. PROJECT_SPEC.md harus sudah ada sebelum yang lain mulai coding.
6. **Branch:** Current Branch → New Branch `feature/server` → Publish branch.
7. **Venv:** `py -3.12 -m venv .venv` → `.venv\Scripts\activate.bat` → `python -m pip install -r requirements.txt` → `copy .env.example .env`.

## HARI 1 — Server (setelah A2 kirim `city15_v1.dump`)
8. **PostgreSQL 16 + PostGIS** (Stack Builder). pgAdmin: buat DB `city15` → Query Tool: `CREATE EXTENSION IF NOT EXISTS postgis;`
9. **Restore dump:** klik kanan `city15` → Restore → Format Custom → pilih `city15_v1.dump` → centang *No owner*, *No privileges* → Restore. Cek tabel (7 + view).
10. **Role reader:** Query Tool (password lokal, jangan masuk repo):
    ```sql
    CREATE ROLE city15_reader LOGIN PASSWORD 'GANTI';
    GRANT CONNECT ON DATABASE city15 TO city15_reader;
    GRANT USAGE ON SCHEMA public TO city15_reader;
    GRANT SELECT ON ALL TABLES IN SCHEMA public TO city15_reader;
    ```
    Isi `.env`: `DB_USER=city15_reader`, `DB_PASSWORD=...`, `DB_ADMIN_PASSWORD=...` → `python -m streamlit run app.py` → pastikan terhubung.
11. **JDK 21** (adoptium.net, centang Set JAVA_HOME) → `java -version` di CMD baru.
12. **GeoServer:** geoserver.org/download → Platform Independent Binary → extract ke `C:\geoserver` → `cd /d C:\geoserver\bin` → `startup.bat` → buka `localhost:8080/geoserver/web` → login admin/geoserver → **ganti password** (Security → Users) → isi `GEOSERVER_PASSWORD` di `.env`.

## HARI 1–2 — Publikasi & uji
13. `python geoserver\publish_layers.py` → 7 layer terbit. (Manual: Workspaces → `city15`; Stores → PostGIS → user `city15_reader`; Publish tiap tabel, SRS EPSG:32749, Compute from native bounds.)
14. `python geoserver\apply_styles.py` → warna titik per kategori + poligon kecamatan. Cek Layer Preview → OpenLayers. Hasil SLD tersimpan di `geoserver\styles` (commit).
15. Browser: `.../city15/ows?service=WMS&request=GetCapabilities` dan `...service=WFS...` harus berupa XML.
16. **Klien 1 (QGIS):** Data Source Manager → WMS/WMTS → New → `http://localhost:8080/geoserver/city15/ows` → Connect → tambah `batas_kecamatan`, `kuliner`. Lalu WFS → New (URL sama) → tambah `kuliner` → Open Attribute Table → Identify. Screenshot `A5_02_qgis_wms.png`, `A5_03_qgis_wfs.png`.
17. **Klien 2:** `python geoserver\test_ogc.py` → hasil `local_data\hasil_uji_ogc.csv`. Semua GAGAL diperbaiki dulu. Isi `docs\A5_checklist_uji_layanan.md` dari hasil nyata. Screenshot `A5_04_test_ogc.png`.
18. **Metadata endpoint:** sudah terisi otomatis oleh `publish_layers.py` (atau `geoserver\update_metadata.sql`). Minta A3 refresh halaman Data & Services.
19. **Keamanan:** WFS Transaction jangan aktif; role reader read-only; jangan buka 5432 / admin GeoServer ke internet.
20. Commit `feature/server` (file milikmu saja) → Push → Create Pull Request → minta 1 anggota review → Merge.

## HARI 2 — Merge, demo, kinerja
21. **Merge PR anggota:** github.com → Pull requests → buka PR → Files changed (cek hanya file milik PIC) → Merge. Lalu GitHub Desktop: main → Fetch/Pull. Konflik: koordinasi PIC, jangan hapus kode.
22. **Uji main terbaru:** `pip install -r requirements.txt` → `python -m streamlit run app.py --server.address 127.0.0.1` → coba semua menu dengan data riil.
23. **Demo publik:** `winget install --id Cloudflare.cloudflared --exact` → `scripts\run_demo.bat` → salin URL `trycloudflare.com` → buka dari HP (data seluler/jaringan lain). Jangan klaim publik sebelum teruji. Tunnel hanya ke Streamlit.
24. **Kinerja:** `python geoserver\uji_kinerja.py --tahap sebelum` (20 request/layer; median, P95, maks; acuan WMS ≤ 5 detik). Lakukan **satu perbaikan nyata**, misalnya `VACUUM ANALYZE;` di pgAdmin, cek GiST ada, atau aktifkan tile caching GeoWebCache untuk layer. Lalu `python geoserver\uji_kinerja.py --tahap sesudah`. Simpan `local_data\hasil_kinerja.csv` ke Drive. Jangan isi angka palsu.
25. **QA & backup bersama A2:** jalankan `database\qa.sql`; hentikan GeoServer; `scripts\backup_all.bat` → upload dump ke DATA_BERSAMA/Backup. Konfigurasi GeoServer berisi password: simpan terbatas. A2 uji restore ke `city15_restore_test`.
26. **Dokumen:** `docs\A5_proses_bisnis.md`; ambil template dosen (myITS IIG M14–15): evaluasi_kesiapan_iig.csv, checklist_penyerahan.md, README_template.md, laporan_akhir_kerangka.md. Isi sesuai hasil aktual.
27. **README final:** versi Python/PostgreSQL/GeoServer, URL nyata, langkah run, backup, troubleshooting, atribusi OSM (ODbL). `pip freeze > requirements.lock.txt` setelah semua jalan.
28. **Rekaman demo** 1–2 menit + URL ke Drive `LAPORAN_DEMO/Demo`. Semua PR ter-merge, `main` bisa dijalankan.

## Bukti yang diunggah (Drive `SCREENSHOOT`)
A5_01_geoserver.png (layer terbit + preview) · A5_02_qgis_wms.png · A5_03_qgis_wfs.png (tabel atribut) · A5_04_test_ogc.png · A5_05_public.png (URL publik di perangkat lain) · A5_06_kinerja.png. Catat tiap file di Sheet Bukti.
