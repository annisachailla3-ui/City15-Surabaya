# Asal data tiap berkas lampiran (baca sebelum mengunggah)

| Berkas | Asal | Status |
|---|---|---|
| `qa_restore.csv` | `database/qa.sql` dijalankan pada `city15_v1.dump` milik Anggota 2 yang dipulihkan ke database kosong (PostgreSQL 16.16, PostGIS 3.4.2, Linux). Hasilnya identik baris demi baris dengan `qa_hasil_awal.csv` Anggota 2: 53 OK, 2 PERIKSA (endpoint WMS/WFS belum terisi). | Eksekusi nyata atas dump asli |
| `hasil_qa_akhir.csv` | Restore yang sama, lalu kolom `layanan_wms` dan `layanan_wfs` diisi dengan pola `publish_layers.py` (localhost:8080/geoserver/city15). `qa.sql` dijalankan ulang: 55/55 OK. | Rekonstruksi. **Ganti dengan berkas asli dari database finalmu** (lihat bawah) |
| `hasil_kinerja.csv` | Angka dari Tabel 5.2 dan Gambar 10 laporan (hasil `uji_kinerja.py`). Baris WFS dikoreksi dari label "WMS". Kolom `tanggal` dikosongkan karena tidak tercatat di laporan. | Disalin dari laporan; tahap `sebelum` saja |
| `evaluasi_kesiapan_iig.csv` | Skor per komponen dari Tabel 5.4 laporan; kontribusi dihitung ulang (73,125). | Tingkat komponen. Rincian 19 indikator butuh template dosen (myITS M14–15) |
| `checklist_uji_layanan.md` | Gambar 8–10 laporan, Lembar Evaluasi indikator 5 dan 7, `hasil_kinerja.csv`. Baris tanpa bukti ditandai ☐. | Isi ☐ dari `hasil_uji_ogc.csv` |
| `checklist_penyerahan.md` | Ketentuan dosen pada panduan kerja (hlm. 5, 29–30) dipetakan ke berkas yang ada di arsip Drive. | Periksa ulang status "Belum" dan "Sebagian" |
| `README.md` | README repo ditambah tim, hasil uji (angka dari laporan), tautan demo sementara, dan indeks lampiran. | Isi tanggal uji tautan publik |

## Membuat berkas ASLI dari database finalmu (1 menit)
Salin `scripts/export_qa.py` dan `scripts/hitung_kesiapan.py` ke folder `scripts/` repo. Lalu (venv aktif, `.env` menunjuk database final):
```
python scripts\export_qa.py --out local_data\hasil_qa_akhir.csv
set DB_NAME=city15_restore_test
python scripts\export_qa.py --out local_data\qa_restore.csv
python scripts\hitung_kesiapan.py local_data\evaluasi_kesiapan_iig.csv
python geoserver\test_ogc.py
```
Perintah terakhir menghasilkan `local_data\hasil_uji_ogc.csv`. Berkas asli menggantikan rekonstruksi di sini. Bila `export_qa.py` mencetak PERIKSA, perbaiki penyebabnya dulu, jangan mengubah isi CSV.
