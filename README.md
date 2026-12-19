# City15 — Everything closer to you
Mini geoportal analisis aksesibilitas fasilitas sehari-hari di **Kota Surabaya** (Tugas Besar Analisis Informasi Geospasial CM234632, Teknik Geomatika ITS, 2026).
Kelompok 1: Renata Patricia (data), Aisyah Dwi Ramandhani (basis data), Josephine Novellia Andita (antarmuka), Annisa Dwi Nor Chailla (analisis dan uji kegunaan), Jasmine Triyadi (integrasi dan layanan).

**Isi data:** 5.754 titik fasilitas OpenStreetMap dalam 6 kategori (kuliner, belanja, kesehatan, pendidikan, rekreasi, transportasi) dan 31 batas kecamatan; snapshot OSM 9 Desember 2026.
**Skor City15** = 100 × (kategori yang ada dalam radius ÷ 6). Jarak lurus, bukan waktu tempuh; skor tidak mengukur kualitas, harga, atau keamanan.
Stack: Python 3.12 · Streamlit + Folium · PostgreSQL 16 + PostGIS · GeoServer (WMS/WFS). Kontrak teknis: [`PROJECT_SPEC.md`](PROJECT_SPEC.md).

> **Penting:** repo ini sengaja **tidak** menyimpan data (`*.gpkg`, `*.dump`, `local_data/`) maupun `.env`. Data dan dump diambil dari Drive; kode ada di sini.

## Struktur repo
```
city15/
├─ app.py                     # Beranda (A3)
├─ pages/                     # 01_Explore, 02_City15_Analysis, 03_Area_Profile, 04_Add_Business (bonus), 05_Data_Services
├─ utils/                     # db.py (kontrak PostGIS, A2) · ui.py (tema, A3) · business.py (bonus usaha, A4)
├─ assets/                    # logo, ilustrasi SVG (A3)
├─ database/                  # schema.sql · import_data.py · queries.sql · qa.sql · test_db.py (A2)
├─ data/                      # acquire_city15.py · prepare_data.py · queries/ (A1)
├─ geoserver/                 # publish_layers · apply_styles · test_ogc · uji_kinerja · styles/*.sld (A5)
├─ scripts/                   # setup_all.py · check_deploy.py · check_repo.py · run_all.bat · setup_dev.bat · restore_dump.bat · backup_all.bat · run_demo.bat (A5)
├─ deploy/geoserver-space/    # Dockerfile GeoServer publik di Hugging Face Space (opsional, A5)
├─ .github/workflows/ci.yml   # CI: file wajib, rahasia, sintaks (A5)
├─ docs/                      # dokumentasi per PIC: A1_… A2_… A4_… A5_…
├─ .streamlit/                # config.toml (tema) · secrets.toml.example (templat Secrets Streamlit Cloud)
├─ .env.example               # templat konfigurasi (salin ke .env)
└─ requirements.txt (versi dipin, juga dipakai Streamlit Cloud) · requirements-data.txt (khusus A1)
```
Di luar repo (lokal): `.venv/`, `.env`, `local_data/`, `logs/`.

## 1. Prasyarat (Windows 10/11)
Python 3.12 (centang *Add python.exe to PATH*) · VS Code · GitHub Desktop · PostgreSQL 16 + PostGIS (Stack Builder → Spatial Extensions) · opsional GeoServer 3.0.x + JDK 21 dan QGIS LTR.

## 2. Pasang dependensi
```
scripts\setup_dev.bat
```
(membuat `.venv`, memasang `requirements.txt`, menyalin `.env.example` → `.env`). Versi di `requirements.txt` sudah dipin sesuai yang lolos uji.

## 3. Siapkan database — pilih satu jalur
Isi dulu `.env`: `DB_USER=city15_reader`, `DB_PASSWORD=…`, `DB_ADMIN_USER=postgres`, `DB_ADMIN_PASSWORD=…` (password lokal, tidak di-commit).

**Jalur A — impor dari GeoPackage (disarankan).**
1. pgAdmin → klik kanan *Databases* → Create → Database → nama `city15` → Save.
2. Klik `city15` → Tools → Query Tool, jalankan lalu F5:
```sql
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE ROLE city15_reader LOGIN PASSWORD 'GANTI_PASSWORD';
```
3. Unduh `city15.gpkg` dan `metadata.csv` dari Drive `01_Data/Clean` ke `local_data\clean\`.
4. Jalankan `python scripts\setup_all.py --no-run`. Skrip menerapkan `database/schema.sql`, mengimpor 7 layer + metadata, memberi hak SELECT ke `city15_reader`, lalu menjalankan `database/test_db.py` (harus **18/18 lulus**).

**Jalur B — restore dump.** (Jangan buat database `city15` dulu; skrip membuatnya.)
1. pgAdmin → Query Tool pada database `postgres`: `CREATE ROLE city15_reader LOGIN PASSWORD 'GANTI_PASSWORD';`
2. Unduh `city15_v1.dump` (Drive `02_Backup`), lalu `scripts\restore_dump.bat C:\city15-work\city15_v1.dump` (isi password postgres saat diminta).
3. Query Tool pada database `city15`:
```sql
GRANT CONNECT ON DATABASE city15 TO city15_reader;
GRANT USAGE ON SCHEMA public TO city15_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO city15_reader;
```
4. `python scripts\setup_all.py --skip-import --no-run` (hanya menjalankan uji).

**Jalur C — database hosting (untuk deploy publik).** Ikuti [`docs/PANDUAN_DEPLOY_PUBLIK.md`](docs/PANDUAN_DEPLOY_PUBLIK.md) bagian 2: isi `.env` dengan host Neon + `PGSSLMODE=require`, lalu `python scripts\setup_all.py --create-reader --no-run` dan `python scripts\check_deploy.py`.

## 4. Jalankan website
```
.venv\Scripts\activate.bat
python -m streamlit run app.py
```
Buka http://localhost:8501. Menu: Beranda · Explore Map · City15 Analysis · Area Profile · Data & Services.

## 4b. Fitur bonus Add Your Business (opsional)
Nonaktif secara bawaan. Cara mengaktifkan, desain keamanan, dan verifikasi admin ada di [`docs/A4_bonus_usaha.md`](docs/A4_bonus_usaha.md). Ringkas: `python scripts\enable_business.py`, isi `DB_SUBMIT_USER` di `.env`, lalu `python database\test_business.py`.

## 4c. Demo publik
Deploy: GitHub → Streamlit Community Cloud (aplikasi) + Neon (PostGIS) + opsional Hugging Face Space (GeoServer). Langkah lengkap: [`docs/PANDUAN_DEPLOY_PUBLIK.md`](docs/PANDUAN_DEPLOY_PUBLIK.md).
**Tautan demo sementara** (Cloudflare Quick Tunnel ke Streamlit saja; hidup selama laptop integrator menyala dan dapat berubah): https://passengers-proceed-using-mill.trycloudflare.com/
Status uji dari perangkat lain: _isi tanggal dan hasil setelah diuji dari HP dengan jaringan berbeda_. WMS/WFS bersifat lokal (`http://localhost:8080/geoserver/city15`), diuji lewat QGIS pada demo.

## 5. Pipeline data (khusus A1)
`acquire_city15.py <east_java.osm.pbf> --source <url>` → `local_data/raw/*.geojson` + `logs/akuisisi_osm.json` → `prepare_data.py --tanggal YYYY-MM-DD` → `local_data/clean/{city15.gpkg,metadata.csv,audit.csv}`. Butuh `pip install -r requirements-data.txt` dan `logs/batas_kota_referensi.geojson`. Hasil snapshot 2026-12-09: **5.785 fitur** (31 kecamatan + 5.754 fasilitas) — rincian di [`docs/A1_data_serah_terima.md`](docs/A1_data_serah_terima.md).

## 6. GeoServer (WMS/WFS) — A5
```
python geoserver\publish_layers.py     # 7 layer + metadata endpoint
python geoserver\apply_styles.py       # SLD per kategori
python geoserver\test_ogc.py           # klien 2 (OWSLib/requests)
python geoserver\uji_kinerja.py --tahap sebelum   # lalu --tahap sesudah
```
Cek: `http://localhost:8080/geoserver/city15/ows?service=WMS&request=GetCapabilities` (dan `WFS`). Klien 1: QGIS. WFS dibiarkan read-only; jangan buka port 5432 atau admin GeoServer ke internet.

## 7. Alur kerja Git
`main` stabil; satu branch per PIC (`feature/data`, `feature/database`, `feature/ui`, `feature/analysis`, `feature/server`); perubahan lewat Pull Request (templat di `.github/`), merge oleh A5. Jangan edit file milik PIC lain tanpa izin. Jangan commit `.env`, password, dump, data besar.

## 8. Troubleshooting
| Gejala | Penyebab / solusi |
|---|---|
| `ImportError: cannot import name 'db' from 'utils'` | `utils/db.py` tidak ada (belum merge branch `feature/database`). |
| `UndefinedTable` / peta kosong | Database belum diisi → jalankan Jalur A atau B. |
| `password authentication failed` | `DB_USER`/`DB_PASSWORD` di `.env` salah, atau role `city15_reader` belum dibuat. |
| `permission denied for table` | Ulangi `GRANT SELECT ON ALL TABLES …` setelah tabel/view baru dibuat. |
| `.bat` error aneh | Pastikan CRLF (`.gitattributes` sudah mengaturnya); jangan simpan ulang dengan editor LF. |
| Port 8501 terpakai | Hentikan Streamlit lama (Ctrl+C) atau `--server.port 8502`. |

## 9. Sumber data & lisensi
OpenStreetMap, © OpenStreetMap contributors, lisensi ODbL 1.0 (https://www.openstreetmap.org/copyright). OSM bisa tidak lengkap; radius memakai jarak lurus, bukan waktu tempuh. Tidak ada kredensial di repo ini.
Drive internal kelompok: tautan dibagikan lewat grup (sengaja tidak ditulis di repo agar aman bila repo dipublikasikan).

## 10. Hasil pengujian
| Pengujian | Hasil | Lingkungan / tanggal |
|---|---|---|
| Fungsional: aplikasi vs kueri langsung `v_fasilitas` | 184 fasilitas pada titik uji radius 1 km, sama dengan SQL; CSV 5.754 baris, GeoJSON 5.754 fitur | Chromium, Streamlit, PostgreSQL 17.12, PostGIS 3.5.2, 17 Des 2026 |
| Modul akses data `database/test_db.py` | 18/18 lulus (role `city15_reader`) | PostgreSQL 16 |
| QA basis data `database/qa.sql` | Dump v1 hasil restore: 53/55 OK (dua baris endpoint WMS/WFS belum terisi); setelah publikasi: 55/55 OK | Lampiran `qa_restore.csv`, `hasil_qa_akhir.csv` |
| Restore `city15_v1.dump` ke database kosong | 31 batas + 5.754 fasilitas + 7 metadata sesuai sumber | PostgreSQL 16.16 |
| Kinerja WMS GetMap dan WFS GetFeature | 280 permintaan, 280 berhasil; maks. 0,161 detik (acuan 5 detik) | Lokal (loopback), 20 permintaan per lapisan; lampiran `hasil_kinerja.csv` |
| Uji pengguna dan SUS | 3 penguji, 15/15 tugas berhasil, SUS rata-rata 70,83 | localhost, 14 Des 2026 |
| Perbandingan 15 indikator | City15 22/30; Ina-Geoportal 26/30 | 15–16 Des 2026 |
| Kesiapan IIG | Indeks 73,125 / 100 | Lampiran `evaluasi_kesiapan_iig.csv` |

**Belum teruji:** kinerja melalui jaringan publik dan akses serentak; ukur ulang kinerja setelah perbaikan; pemulihan terpadu (GeoServer terhubung ke database hasil restore); WMS/WFS publik; instalasi pada mesin baru.

## 11. Lampiran bukti
| Berkas | Isi |
|---|---|
| `checklist_uji_layanan.md` | Operasi OGC per klien dan bukti |
| `hasil_kinerja.csv` | Median, P95, maks. WMS/WFS per lapisan |
| `hasil_qa_akhir.csv`, `qa_restore.csv` | Hasil `database/qa.sql` pada database final dan hasil restore |
| `evaluasi_kesiapan_iig.csv` | Skor lima komponen dan indeks kesiapan |
| `checklist_penyerahan.md` | Daftar pemeriksaan kelengkapan tugas besar |
