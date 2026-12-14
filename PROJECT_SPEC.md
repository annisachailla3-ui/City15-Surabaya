# CITY15 - Everything closer to you
Wilayah: Kota Surabaya. Data riil OSM; cek kelengkapan.
Stack: Python 3.12, Streamlit, Folium, PostGIS, GeoServer.
Menu: Home, Explore, City15 Analysis, Area Profile, Data & Services.
Add Business opsional. Radius 500/1000/1500/2000 m, default 1000.
Skor = 100 * kategori unik tersedia / 6. Jarak lurus, bukan waktu.
Kategori: kuliner, belanja, kesehatan, pendidikan, rekreasi, transportasi.
DB city15; public; CRS 32749; GDF keluaran EPSG:4326.
6 tabel Point: id PK, osm_id unique, nama, jenis, sumber, geom.
batas_kecamatan MultiPolygon: id PK, osm_id unique, nama, sumber, geom.
v_fasilitas: uid=kategori:id,nama,jenis,kategori,sumber,geom.
dataset_metadata: dataset,judul,abstrak,kata_kunci,produsen,kontak,
tahun_data,tanggal_rilis,crs_epsg,skala_resolusi,kualitas_catatan,
lisensi,atribusi,batasan,layanan_wms,layanan_wfs.
Kontrak utils/db.py (A2), query parameterized:
get_boundaries() -> GDF [id,nama,geometry]
list_facilities(categories,kecamatan=None,search='') -> GDF
radius(lon,lat,r_m,categories) -> GDF + jarak_m
nearest(lon,lat,categories,limit=5) -> GDF + jarak_m
area_profile() -> DF [kecamatan,kategori,jumlah] termasuk nol
metadata() -> DF; is_in_study_area(lon,lat) -> bool
GDF fasilitas: uid,nama,jenis,kategori,sumber,geometry.
A1 data/; A2 database/ + utils/db.py; A3 app.py + assets/ +
pages/01_Explore.py,03_Area_Profile.py,05_Data_Services.py;
A4 pages/02_City15_Analysis.py,04_Add_Business.py (opsional);
A5 geoserver/, README.md, config, integrasi.
Git: main stabil, feature branch per PIC, PR, merge oleh A5.
Jangan commit password, token, dump, data besar. Role reader.
Atribusi OSM + ODbL untuk data turunan, data dummy hanya pengembangan.
Hasil akhir: 7 tabel target, 3 query, katalog, unduh, WMS/WFS,
2 klien, evaluasi & backup. Desain hijau modern, ilustrasi 2D.
