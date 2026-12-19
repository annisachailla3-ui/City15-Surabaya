# Catatan revisi laporan (ditemukan saat mencocokkan dengan arsip Drive)

1. **Tabel 5.3 salah isi.** Kolom U1, U2, U3 berisi angka yang sama (64, 24, 36, 27, 32), yaitu angka U1. Rata-rata di teks (64,3 dan 24,7) benar. Data asli:

| Tugas | U1 | U2 | U3 | Rerata |
|---|---|---|---|---|
| Menemukan minimarket | 64 | 47 | 82 | 64,3 |
| Memeriksa skor 1 km | 24 | 19 | 31 | 24,7 |
| Mencari apotek | 36 | 43 | 57 | 45,3 |
| Membandingkan A dan B | 27 | 22 | 39 | 29,3 |
| Mengunduh dan memeriksa lisensi | 32 | 18 | 32 | 27,3 |

2. **Tabel 5.2.** Tujuh baris kedua berlabel "WMS" tetapi datanya WFS GetFeature (sesuai Gambar 10). Ganti label menjadi WFS. Perbaiki juga "pendisikan" menjadi "pendidikan".
3. **Tabel 4.3.** Kolom terakhir berjudul "Radius (m)" dan mengulang radius. Hapus kolom itu atau ganti menjadi kolom yang dimaksud.
4. **Gambar 4.4 dan Lampiran Gambar 5 tidak cocok dengan teks.** Gambar menunjukkan titik A = 71 fasilitas dan titik B = 77 fasilitas (koordinat B -7,26620; 112,78792), sedangkan teks 4.3.3 dan data A4 menyebut A = 70 dan B (Sukomanunggal, -7,26542; 112,69707) = 34. Ganti tangkapan layar dengan titik yang sama seperti teks, atau tulis koordinat titik pada gambar.
5. **Bab 6.2.1: jumlah pemeriksaan QA.** Laporan menulis 51 pemeriksaan (50/51 lalu 51/51). `database/qa.sql` yang ada di arsip menghasilkan **55** pemeriksaan: 53 OK dan 2 PERIKSA (endpoint WMS dan WFS) pada dump v1, lalu 55/55 setelah endpoint terisi. Samakan angka dengan berkas `hasil_qa_akhir.csv` asli. Kalimat tentang "perbedaan cakupan pengujian WFS" tidak punya padanan di berkas dan sebaiknya diganti dengan uraian dua pemeriksaan endpoint tadi.
6. **Bab 7.1.** Judul tertulis "-y;7.1 Kesimpulan" dan butir 1 diawali ".City15". Perbaiki. Bab 1.1 berakhir dengan ".." (dua titik).
7. **Bab 5.3 dan 5.2.** Kinerja baru satu tahap ("respons awal"). Panduan kerja meminta satu perbaikan nyata (misalnya `VACUUM ANALYZE`, cek GiST, atau GeoWebCache) lalu ukur ulang (`uji_kinerja.py --tahap sesudah`). Bila tidak sempat, tulis sebagai keterbatasan.
8. **Bab 4.3.4.** Paragraf Profil Wilayah memuat kalimat tentang formulir pengajuan usaha. Fitur itu bonus dan nonaktif pada versi publik; pindahkan ke subbab terpisah dan beri keterangan statusnya.
9. **Lampiran A.** Baris "Hasil Pengujian Pemulihan Basis Data" belum punya tautan: gunakan `qa_restore.csv`. Baris interoperabilitas: `hasil_uji_ogc.csv` (hasil `test_ogc.py`) dan `checklist_uji_layanan.md`.
