"""Uji kinerja WMS GetMap & WFS GetFeature: N request/layer. python geoserver/uji_kinerja.py --tahap sebelum  (ulang --tahap sesudah setelah perbaikan)"""
import argparse, csv, datetime, math, os, pathlib, statistics, time
import requests
from dotenv import load_dotenv
load_dotenv()
ap = argparse.ArgumentParser(); ap.add_argument('--tahap', choices=['sebelum', 'sesudah'], required=True); ap.add_argument('--n', type=int, default=20); a = ap.parse_args()
B = os.getenv('OGC_BASE_URL', 'http://localhost:8080/geoserver/city15')
LAYERS = ['batas_kecamatan', 'kuliner', 'belanja', 'kesehatan', 'pendidikan', 'rekreasi', 'transportasi']
from owslib.wms import WebMapService
wms = WebMapService(f'{B}/wms', version='1.1.1')
s = requests.Session(); rows = []
for l in LAYERS:
    q = f'city15:{l}'; bb = ','.join(map(str, wms[q].boundingBoxWGS84))  # bbox data nyata dari capabilities
    reqs = {'WMS GetMap': (f'{B}/wms', {'service': 'WMS', 'version': '1.1.1', 'request': 'GetMap', 'layers': q, 'styles': '', 'bbox': bb, 'width': 800, 'height': 600, 'srs': 'EPSG:4326', 'format': 'image/png'}),
            'WFS GetFeature': (f'{B}/ows', {'service': 'WFS', 'version': '2.0.0', 'request': 'GetFeature', 'typeNames': q, 'count': 500, 'outputFormat': 'application/json'})}
    for name, (url, prm) in reqs.items():
        ts, fail = [], 0
        for _ in range(a.n):
            t = time.perf_counter()
            try:
                ok = s.get(url, params=prm, timeout=60).ok
            except Exception:
                ok = False
            ts.append(time.perf_counter() - t); fail += (not ok)
        ts.sort()
        rows.append(dict(tanggal=datetime.date.today(), tahap=a.tahap, layanan=name, layer=l, n=a.n, median_s=round(statistics.median(ts), 3),
                         p95_s=round(ts[math.ceil(.95 * len(ts)) - 1], 3), maks_s=round(ts[-1], 3), gagal=fail, acuan_wms_5s='OK' if (name != 'WMS GetMap' or ts[-1] <= 5) else 'LEWAT'))
        print(rows[-1])
f = pathlib.Path(__file__).resolve().parent.parent / 'local_data' / 'hasil_kinerja.csv'; f.parent.mkdir(exist_ok=True)
new = not f.exists()
with open(f, 'a', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    if new: w.writeheader()
    w.writerows(rows)
print('Ditambahkan ke', f)
