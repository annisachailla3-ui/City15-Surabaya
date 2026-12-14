# Uji fitur City15 Analysis (Anggota 4)

Tanggal uji: 14 Desember 2026
Penguji: Annisa (A4)
Database: city15, hasil restore city15_v1.dump (Anggota 2)
Aplikasi: Streamlit lokal (localhost:8501), halaman City15 Analysis

## 1. Radius bertambah, jumlah tidak boleh turun

Titik uji (lat, lon): -7.27959, 112.79457 (kawasan kampus ITS, Kecamatan Sukolilo)

| Radius | Total fasilitas | Kategori tersedia | Skor  |
|--------|-----------------|-------------------|-------|
| 500 m  | 29              | 4 dari 6          | 66,7  |
| 1000 m | 70              | 5 dari 6          | 83,3  |
| 1500 m | 165             | 6 dari 6          | 100,0 |
| 2000 m | 273             | 6 dari 6          | 100,0 |

Rincian jumlah per kategori:

| Radius | Kuliner | Belanja | Kesehatan | Pendidikan | Rekreasi | Transportasi |
|--------|---------|---------|-----------|------------|----------|--------------|
| 500 m  | 3       | 0       | 0         | 4          | 20       | 2            |
| 1000 m | 7       | 1       | 0         | 13         | 41       | 8            |
| 1500 m | 29      | 12      | 7         | 32         | 59       | 26           |
| 2000 m | 36      | 16      | 13        | 58         | 98       | 52           |

Hasil: OK. Total fasilitas naik terus (29, 70, 165, 273) dan tidak pernah turun.
Jumlah tiap kategori juga tidak pernah turun ketika radius diperbesar.

Catatan: pada radius 500 m dan 1000 m kategori kesehatan bernilai 0, sehingga skor
belum 100. Kesehatan baru masuk pada radius 1500 m. Ini menunjukkan pilihan radius
berpengaruh langsung pada City15 Score.

## 2. Fasilitas terdekat urut naik

Titik yang sama, semua kategori, 5 teratas:

| No | Nama                         | Kategori | Jenis    | Jarak (m) |
|----|------------------------------|----------|----------|-----------|
| 1  | lapangan pwk                 | Rekreasi | Lapangan | 56        |
| 2  | Tanpa nama, pitch            | Rekreasi | Lapangan | 78        |
| 3  | Lapangan Futsal Teknik Sipil | Rekreasi | Lapangan | 110       |
| 4  | Tanpa nama, pitch            | Rekreasi | Lapangan | 154       |
| 5  | Tanpa nama, pitch            | Rekreasi | Lapangan | 211       |

Hasil: OK. Jarak urut dari kecil ke besar dan tidak ada jarak negatif.
Daftar terdekat tidak berubah ketika radius diganti, karena pencarian terdekat
tidak dibatasi radius.

## 3. Compare A/B

### 3a. Dua lokasi berbeda

Radius sama untuk kedua titik: 1000 m, enam kategori.

| Titik | Koordinat (lat, lon)   | Kecamatan     | Total fasilitas | Kategori tersedia | Skor  |
|-------|------------------------|---------------|-----------------|-------------------|-------|
| A     | -7.27959, 112.79457    | Sukolilo      | 70              | 5 dari 6          | 83,3  |
| B     | -7.26542, 112.69707    | Sukomanunggal | 34              | 6 dari 6          | 100,0 |

| Kategori     | A  | B  | Selisih (A - B) |
|--------------|----|----|-----------------|
| Kuliner      | 7  | 3  | +4              |
| Belanja      | 1  | 2  | -1              |
| Kesehatan    | 0  | 3  | -3              |
| Pendidikan   | 13 | 10 | +3              |
| Rekreasi     | 41 | 4  | +37             |
| Transportasi | 8  | 12 | -4              |
| City15 Score | 83,3 | 100,0 | -16,7     |

Hasil: OK. Kedua titik memakai radius dan kategori yang sama, skor dan jumlah per
kategori tampil berdampingan, dan selisih dihitung benar.

Catatan: titik B punya fasilitas lebih sedikit (34 lawan 70), tetapi skornya lebih
tinggi karena keenam kategori tersedia. Titik A unggul jumlah (terutama rekreasi di
kampus ITS) tetapi tidak punya fasilitas kesehatan dalam 1000 m. City15 Score
mengukur kelengkapan jenis fasilitas, bukan banyaknya fasilitas.

### 3b. Dua titik identik

Titik B diletakkan sekitar 25 m dari titik A (Rungkut, Jalan Rungkut Industri Raya).
Koordinatnya tidak dibuat persis sama karena klik di koordinat yang sama diabaikan oleh
aplikasi, dan klik di atas penanda A tidak terbaca sebagai klik peta.

| Titik | Koordinat (lat, lon) | Total fasilitas | Kategori tersedia | Skor |
|-------|----------------------|-----------------|-------------------|------|
| A     | -7.33046, 112.75990  | 22              | 5 dari 6          | 83,3 |
| B     | -7.33025, 112.75997  | 22              | 5 dari 6          | 83,3 |

Rincian per kategori A dan B sama: kuliner 1, belanja 0, kesehatan 2, pendidikan 12,
rekreasi 1, transportasi 6. Semua selisih +0 dan selisih skor +0,0.

Dua titik (hampir) identik skornya sama? Ya. Hasil: OK.

Catatan: jarak ke fasilitas terdekat sedikit berbeda (misalnya halte Sinar Mas 146 m
dari A dan 140 m dari B) karena posisi kedua titik bergeser sekitar 25 m. Hal ini wajar
dan tidak memengaruhi jumlah maupun skor.

## 4. Titik di luar wilayah dan hasil kosong

Klik di luar batas Kota Surabaya, yaitu di laut (Selat Madura, sebelah timur kota),
dengan radius 1000 m dan mode satu titik.

Aplikasi menampilkan peringatan kuning: "Titik berada di luar wilayah studi (Kota
Surabaya). Pilih titik di dalam batas kecamatan." Tidak ada titik yang dipasang, tidak
ada analisis yang dijalankan, dan halaman tidak error. Pesan petunjuk "Klik satu titik
di dalam batas Kota Surabaya untuk memulai analisis" tetap tampil di atas peta.

Pesan peringatan muncul tanpa crash? Ya. Hasil: OK.

## 5. Unduhan

Titik unduhan: -7.28049, 112.79543, radius 1000 m, mode satu titik.
Aplikasi: "Berisi 71 baris fasilitas".
GeoJSON dibuka di QGIS: Features Total 71, EPSG:4326, kolom lokasi, kategori, jarak_m, radius_m lengkap.
Jumlah baris unduhan sama dengan hasil query? Ya.
Bukti: A4_04_download.png

## 6. Cek silang dengan SQL (Anggota 2)

Query ST_DWithin dijalankan Anggota 2 (Aisyah) di pgAdmin pada database city15, titik
-7.27959, 112.79457, radius 1000 m, semua kategori. Titik diubah ke EPSG:32749 dengan
ST_Transform sebelum ST_DWithin.

| Kategori     | SQL (pgAdmin) | Aplikasi |
|--------------|---------------|----------|
| Kuliner      | 7             | 7        |
| Belanja      | 1             | 1        |
| Kesehatan    | 0             | 0        |
| Pendidikan   | 13            | 13       |
| Rekreasi     | 41            | 41       |
| Transportasi | 8             | 8        |
| Total        | 70            | 70       |

Hasil SQL sama dengan aplikasi, baik total maupun rincian per kategori. Kesehatan tidak
muncul sebagai baris di hasil SQL karena jumlahnya 0. Hasil: OK.
