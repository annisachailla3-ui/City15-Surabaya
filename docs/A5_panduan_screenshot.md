# Panduan screenshot bukti Anggota 5
Ambil sendiri dari hasil NYATA di laptopmu (Windows: **Win + Shift + S** → Paint → Ctrl+V → Simpan PNG). Unggah ke Drive **SCREENSHOOT** dan catat di Sheet Bukti (kolom: filename, PIC, tahap, deskripsi, hasil, tanggal, link_drive). Jangan memalsukan atau mengedit hasil.

| File | Ambil setelah | Yang harus terlihat | Jangan tampilkan |
|---|---|---|---|
| A5_01_geoserver.png | Panduan langkah 13–14 (`publish_layers.py`, `apply_styles.py`) | Halaman *Layers* berisi 7 layer `city15:*`, dan Layer Preview (OpenLayers) satu layer, mis. `kuliner`, dengan titik berwarna | Password, kolom user/passwd di Store |
| A5_02_qgis_wms.png | Langkah 16 (klien 1) | QGIS dengan WMS "City15 WMS": `batas_kecamatan` + `kuliner` tampil di Surabaya, panel Layers terbuka | — |
| A5_03_qgis_wfs.png | Langkah 16 | Attribute Table layer WFS `kuliner` (kolom `osm_id`, `nama`, `jenis`, `sumber`) dan jumlah fitur di judul tabel | — |
| A5_04_test_ogc.png | Langkah 17 (`python geoserver\test_ogc.py`) | Terminal dengan baris BERHASIL/GAGAL tiap operasi dan ringkasan `x/y berhasil` | Path pribadi bila sensitif |
| A5_05_public.png | Langkah 23 (`run_demo.bat`) | Website dibuka dari **perangkat/jaringan lain** (HP data seluler) dengan URL `trycloudflare.com` dan jam terlihat, tanpa login | — |
| A5_06_kinerja.png | Langkah 24 (`uji_kinerja.py` sebelum & sesudah) | `hasil_kinerja.csv` / terminal: median, P95, maks per layer, kolom `tahap` sebelum dan sesudah | — |

## Tambahan (disarankan untuk laporan)
| File | Ambil setelah | Yang harus terlihat |
|---|---|---|
| A5_07_repo_awal.png | Commit awal ke `main` | Halaman GitHub repo (Private) dengan file kerangka dan `PROJECT_SPEC.md`, tanpa `.env` |
| A5_08_pr_merge.png | Langkah 21 | Pull request yang sudah *Merged* (Files changed sesuai PIC) |
| A5_09_restore.png | Langkah 9 / `restore_dump.bat` | pgAdmin menampilkan 7 tabel + `v_fasilitas`, atau output jumlah fasilitas per kategori |
| A5_10_backup.png | Langkah 25 (`backup_all.bat`) | Folder berisi `city15_final.dump` dan `geoserver_data_backup` (cukup nama folder/ukuran, jangan buka isinya) |
| A5_11_reader.png | Langkah 10 | Website berjalan dengan role `city15_reader` (tampilkan hasil halaman, **bukan** isi `.env`) |
| A5_12_catalog.png | Langkah 18 | Halaman Data & Services dengan endpoint WMS/WFS dan statusnya |

## Aturan
Nama file berurutan seperti di tabel. Jangan unggah screenshot berisi password, token, atau identitas penguji. Setelah unggah, isi kolom `hasil`, `tanggal`, `link_drive` di Sheet Bukti dengan keterangan apa adanya (termasuk bila ada yang gagal).
