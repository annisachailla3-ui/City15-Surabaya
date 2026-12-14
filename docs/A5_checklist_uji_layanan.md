# Checklist uji layanan OGC (isi dari hasil NYATA)
Sumber: `local_data/hasil_uji_ogc.csv` (klien 2) dan QGIS (klien 1). Jangan mengisi hasil yang tidak diuji.

| Operasi | QGIS (klien 1) | Python/OWSLib (klien 2) | Bukti (file) | Catatan |
|---|---|---|---|---|
| WMS GetCapabilities | ☐ | ☐ | A5_02_qgis_wms.png | |
| WMS GetMap | ☐ | ☐ | | |
| WMS GetFeatureInfo | ☐ | ☐ | | |
| WFS GetCapabilities | ☐ | ☐ | | |
| WFS DescribeFeatureType | ☐ | ☐ | | |
| WFS GetFeature | ☐ | ☐ | A5_03_qgis_wfs.png | |
| WFS filter | ☐ | ☐ | | |
| 7 layer terbit | ☐ | ☐ | A5_01_geoserver.png | |
Keamanan: ☐ WFS Transaction nonaktif ☐ role reader read-only ☐ admin GeoServer & port 5432 tidak dibuka ke internet
