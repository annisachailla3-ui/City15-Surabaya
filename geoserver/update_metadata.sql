-- Alternatif manual dari publish_layers.py. Jalankan di pgAdmin sebagai pemilik DB, SETELAH layer teruji.
-- Ganti BASE bila bukan lokal. Beri label "khusus demo lokal" selama masih localhost.
UPDATE dataset_metadata SET
  layanan_wms = 'http://localhost:8080/geoserver/city15/wms (layer city15:' || dataset || ') [khusus demo lokal]',
  layanan_wfs = 'http://localhost:8080/geoserver/city15/wfs (layer city15:' || dataset || ') [khusus demo lokal]'
WHERE dataset IN ('batas_kecamatan','kuliner','belanja','kesehatan','pendidikan','rekreasi','transportasi');
SELECT dataset, layanan_wms, layanan_wfs FROM dataset_metadata ORDER BY dataset;
