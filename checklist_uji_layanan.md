# Checklist Uji Layanan OGC City15

Layanan: GeoServer lokal, workspace `city15`, endpoint `http://127.0.0.1:8080/geoserver/city15/ows` (WMS 1.1.1 dan WFS 2.0.0).
Klien 1: QGIS 3.40.6 (WMS/WFS). Klien 2: Python (requests + OWSLib) lewat `geoserver/test_ogc.py` dan `geoserver/uji_kinerja.py`.

Legenda status: **✓** terbukti oleh bukti yang disebut · **◐** tersirat dari operasi lain, belum dicatat sendiri · **☐** belum ada bukti di arsip; jalankan `python geoserver\test_ogc.py` (hasil: `local_data\hasil_uji_ogc.csv`) lalu perbarui baris ini. Jangan mengisi ✓ tanpa hasil nyata.

| Operasi | QGIS (klien 1) | Python/OWSLib (klien 2) | Bukti | Catatan |
|---|---|---|---|---|
| WMS GetCapabilities | ✓ | ◐ | Laporan Gambar 8 dan 9; Lembar Evaluasi indikator 5 | Halaman GeoServer menampilkan WMS 1.3.0 dan 1.1.1. `uji_kinerja.py` membaca bbox lapisan dari capabilities. |
| WMS GetMap | ✓ | ✓ | Gambar 9; `hasil_kinerja.csv` | Tujuh lapisan, PNG 800×600, masing-masing 20/20 berhasil. |
| WMS GetFeatureInfo | ☐ | ☐ | | Belum ada catatan hasil. |
| WFS GetCapabilities | ✓ | ◐ | Gambar 9 (koneksi WFS di QGIS) | Koneksi WFS di QGIS memerlukan capabilities. |
| WFS DescribeFeatureType | ◐ | ☐ | Gambar 9 | QGIS memuat skema atribut (osm_id, nama, jenis, sumber). |
| WFS GetFeature | ✓ | ✓ | Gambar 9; `hasil_kinerja.csv`; Lembar Evaluasi indikator 7 | QGIS menampilkan fitur kuliner dan tabel atributnya (850 fitur). Python: tujuh lapisan JSON, 20/20. |
| WFS filter (CQL) | ☐ | ☐ | | Belum ada catatan hasil. |
| 7 layer terbit | ✓ | ✓ | `hasil_qa_akhir.csv` baris 10; `hasil_kinerja.csv` | `layanan_wms` dan `layanan_wfs` terisi untuk 7 dataset; semua lapisan menjawab GetMap/GetFeature. |

## Ringkasan hasil terukur
- 14 kombinasi operasi × lapisan, masing-masing 20 permintaan = **280 permintaan, 280 berhasil**.
- Respons awal tertinggi (maks.) 0,161 detik (WMS batas_kecamatan); acuan 5 detik terpenuhi. Detail: `hasil_kinerja.csv`.
- Ukuran: lokal (loopback), header respons saja. Belum mewakili jaringan publik atau akses serentak.

## Keamanan
| Butir | Status | Catatan |
|---|---|---|
| WFS Transaction nonaktif untuk publik | ☐ | `geoserver/publish_layers.py` terbaru mengatur WFS ke level BASIC; verifikasi di GeoServer: Services → WFS → Service Level = Basic. |
| Role database read-only | ✓ | Role `city15_reader` hanya SELECT; `database/test_db.py` 18/18 lulus dengan role ini (laporan Anggota 2). |
| Admin GeoServer dan port 5432 tidak dibuka ke internet | ☐ | Rancangan: demo publik hanya menerowong Streamlit (`scripts/run_demo.bat`). Catat hasil pemeriksaan manual. |
| Password admin bawaan diganti | ☐ | Isi setelah dicek di Security → Users. |

## Untuk melengkapi sebelum dikumpulkan
1. Jalankan `python geoserver\test_ogc.py`, simpan `hasil_uji_ogc.csv` ke Drive `03_Bukti/A5_OGC`.
2. Ganti ◐ dan ☐ sesuai hasil; tambahkan screenshot `A5_02_qgis_wms.png`, `A5_03_qgis_wfs.png`, `A5_04_test_ogc.png`.
3. Uji GetFeatureInfo dan filter di QGIS (Identify) bila `test_ogc.py` tidak mencakupnya.
