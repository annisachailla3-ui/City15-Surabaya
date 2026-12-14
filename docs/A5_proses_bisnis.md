# Proses bisnis pembaruan data City15
1. **Snapshot OSM (A1):** `python data/prepare_data.py` pada tanggal tertentu; query & JSON mentah di Drive DATA_BERSAMA/Raw.
2. **Audit (A1):** periksa `audit.csv`, jumlah kecamatan, peta di QGIS. Hasil ke Drive DATA_BERSAMA/Clean.
3. **Persetujuan tim:** data baru dipakai setelah disetujui kelompok; catat tanggal & versi di grup.
4. **Impor (A2):** `python database/import_data.py` (upsert), jalankan `qa.sql`, buat dump baru.
5. **Publikasi (A5):** `geoserver/publish_layers.py` bila layer baru, uji `test_ogc.py`, perbarui metadata endpoint.
6. **Pengguna:** mengakses website/WMS/WFS. Frekuensi pembaruan usulan: per semester atau saat ada masukan besar.
Pengajuan usaha (bonus) harus lewat verifikasi admin sebelum masuk data publik.
