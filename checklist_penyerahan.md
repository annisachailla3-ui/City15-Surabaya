# Daftar Pemeriksaan Kelengkapan Tugas Besar City15

Dasar: panduan kerja kelompok (hlm. 5 dan 29–30) dan ketentuan dosen. Status: **Terpenuhi** (ada bukti di arsip) · **Sebagian** (ada, tetapi ada yang kurang) · **Belum** (tidak ada bukti di arsip). Tanggal pemeriksaan: 19 Desember 2026.

## Data dan basis data
| No | Butir | Status | Bukti | Keterangan |
|---|---|---|---|---|
| 1 | Minimal 4 tabel spasial, target 7 | Terpenuhi | `hasil_qa_akhir.csv` baris 1 | 7 tabel spasial |
| 2 | Primary key, SRID 32749, indeks GiST | Terpenuhi | `hasil_qa_akhir.csv` baris 2–4 | 7 dari 7 tabel |
| 3 | Data riil OSM, jumlah dan kualitas diaudit | Terpenuhi | `audit.csv`, `README_DATA.md` | 5.754 fasilitas + 31 kecamatan; 0 geometri invalid |
| 4 | Metadata minimal 4 dataset | Terpenuhi | `metadata.csv`; `hasil_qa_akhir.csv` baris 8–9 | 7 dataset, 16 kolom baku |
| 5 | QA basis data (asli) | Terpenuhi | `hasil_qa_akhir.csv`, `qa_restore.csv` | 55 pemeriksaan |
| 6 | Backup dan uji restore | Sebagian | `city15_v1.dump`, `qa_restore.csv`, laporan Anggota 2 | `city15_final.dump` belum ada di arsip |

## Aplikasi
| No | Butir | Status | Bukti | Keterangan |
|---|---|---|---|---|
| 7 | 3 query spasial muncul di aplikasi (ST_DWithin, ST_Distance, ST_Intersects) | Terpenuhi | `queries.sql`, `A2_query_test.md`, laporan 4.2 | Radius, terdekat, profil wilayah |
| 8 | Filter nama, kecamatan, kategori | Terpenuhi | Laporan 4.3.2 | Explore Map |
| 9 | Unduh CSV dan GeoJSON | Terpenuhi | Laporan 4.3.3, 5.1 | CSV 5.754 baris; GeoJSON 5.754 fitur; QGIS membaca GeoJSON |
| 10 | Skor City15, bandingkan A/B | Terpenuhi | `A4_uji_analisis.docx` | Radius 500–2000 m |
| 11 | Katalog metadata dan lisensi (ODbL, atribusi OSM) | Terpenuhi | Laporan 4.3.5 | Halaman Data & Services |
| 12 | Tidak ada data simulasi pada versi akhir | Terpenuhi | `test_db.py` 18/18 | Seluruh halaman memakai PostGIS |

## Layanan geospasial
| No | Butir | Status | Bukti | Keterangan |
|---|---|---|---|---|
| 13 | WMS dan WFS tujuh lapisan | Terpenuhi | `hasil_kinerja.csv`, `checklist_uji_layanan.md` | Lokal |
| 14 | Uji dua klien (QGIS + Python) | Sebagian | Laporan Gambar 9; `checklist_uji_layanan.md` | Simpan `hasil_uji_ogc.csv`; GetFeatureInfo dan filter belum tercatat |
| 15 | Kinerja WMS/WFS, acuan 5 detik | Sebagian | `hasil_kinerja.csv` | Baru tahap "sebelum". Panduan meminta satu perbaikan nyata lalu ukur ulang (`--tahap sesudah`) |
| 16 | WFS read-only, tanpa Transaction | Belum | `checklist_uji_layanan.md` | Verifikasi level layanan WFS = Basic |
| 17 | Endpoint publik (bila diwajibkan dosen) | Sebagian | Quick Tunnel hanya ke Streamlit | WMS/WFS publik belum ada; ditulis sebagai keterbatasan |

## Evaluasi
| No | Butir | Status | Bukti | Keterangan |
|---|---|---|---|---|
| 18 | Review 15 indikator geoportal | Terpenuhi | `Lembar Evaluasi Geoportal.xlsx` | City15 22/30; Ina-Geoportal 26/30 |
| 19 | 2 persona dan 5 user story | Terpenuhi | `USER STORY City15.docx` | Dimas dan Sari |
| 20 | Uji pengguna dan SUS (≥ 3 penguji luar) | Terpenuhi | `uji_pengguna_sus.csv`, `Uji_Pengguna_SUS_City15.xlsx` | 3 penguji, 15/15 berhasil, SUS 70,83. Uji ulang setelah perbaikan belum |
| 21 | Evaluasi kesiapan IIG | Sebagian | `evaluasi_kesiapan_iig.csv` | Indeks 73,125. Rincian 19 indikator ikut template dosen (myITS M14–15) |
| 22 | Proses bisnis pemutakhiran | Terpenuhi | Laporan Tabel 6.2; `A5_proses_bisnis.md` | |

## Dokumen
| No | Butir | Status | Bukti | Keterangan |
|---|---|---|---|---|
| 23 | README dan panduan instalasi | Terpenuhi | `README.md` | |
| 24 | Laporan akhir | Sebagian | `LAPORAN_KEL1_CITY15_MINIGEOPORTAL` | Lihat catatan revisi (Tabel 5.2, 5.3, 4.3, Bab 7.1) |
| 25 | Demo 10 menit dan rekaman cadangan | Belum | | Tautan di Drive `06_Demo` belum ada di arsip |
| 26 | Repo `main` terbaru, tanpa kredensial | Sebagian | `scripts/check_repo.py` | Jalankan `check_repo.py` pada `main` sebelum dikumpulkan |
