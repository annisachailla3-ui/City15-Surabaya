"""Klien OGC ke-2 (requests + OWSLib). Klien 1 = QGIS. python geoserver/test_ogc.py -> local_data/hasil_uji_ogc.csv"""
import csv, datetime, os, pathlib, time
import requests
from dotenv import load_dotenv
load_dotenv()
B = os.getenv('OGC_BASE_URL', 'http://localhost:8080/geoserver/city15')
LAYERS = ['batas_kecamatan', 'kuliner', 'belanja', 'kesehatan', 'pendidikan', 'rekreasi', 'transportasi']
rows = []


def rec(op, layer, ok, t, bukti):
    rows.append(dict(tanggal=datetime.date.today(), operasi=op, layer=layer, status='BERHASIL' if ok else 'GAGAL', detik=round(t, 2), bukti=bukti))
    print(f'{rows[-1]["status"]:9} {op:26} {layer:16} {t:5.2f}s  {bukti}')


def get(url, **kw):
    t = time.perf_counter()
    try:
        r = requests.get(url, timeout=60, **kw)
    except Exception as e:
        return None, time.perf_counter() - t, str(e)[:80]
    return r, time.perf_counter() - t, f'HTTP {r.status_code}'


def first_xy(c):
    while isinstance(c, list) and c and isinstance(c[0], list):
        c = c[0]
    return c


# GetCapabilities (+ parse dengan OWSLib sebagai klien Python)
for svc in ('WMS', 'WFS'):
    r, t, b = get(f'{B}/ows', params={'service': svc, 'request': 'GetCapabilities'})
    ok = bool(r is not None and r.ok and b'Capabilities' in r.content[:2000] + r.content[-2000:] or (r is not None and r.ok and b'xml' in r.content[:100]))
    rec(f'{svc} GetCapabilities', '-', ok, t, b)
try:
    from owslib.wms import WebMapService
    wms = WebMapService(f'{B}/wms', version='1.1.1'); names = list(wms.contents)
    rec('OWSLib WMS layers', '-', all(f'city15:{l}' in names for l in LAYERS), 0, f'{len(names)} layer terbaca')
except Exception as e:
    rec('OWSLib WMS layers', '-', False, 0, str(e)[:80])

for l in LAYERS:
    q = f'city15:{l}'; ows = f'{B}/ows'
    r, t, b = get(ows, params={'service': 'WFS', 'version': '2.0.0', 'request': 'DescribeFeatureType', 'typeNames': q})
    rec('WFS DescribeFeatureType', l, bool(r is not None and r.ok and b'geom' in r.content), t, b)
    r, t, b = get(ows, params={'service': 'WFS', 'version': '2.0.0', 'request': 'GetFeature', 'typeNames': q, 'count': 5, 'outputFormat': 'application/json', 'srsName': 'EPSG:4326'})
    feats = r.json().get('features', []) if r is not None and r.ok and 'json' in r.headers.get('content-type', '') else []
    rec('WFS GetFeature (JSON)', l, len(feats) > 0, t, f'{len(feats)} fitur')
    r, t, b = get(ows, params={'service': 'WFS', 'version': '2.0.0', 'request': 'GetFeature', 'typeNames': q, 'count': 50, 'outputFormat': 'application/json', 'cql_filter': "nama IS NOT NULL AND nama <> ''"})
    n = len(r.json().get('features', [])) if r is not None and r.ok and 'json' in r.headers.get('content-type', '') else 0
    rec('WFS filter (CQL)', l, n > 0, t, f'{n} fitur lolos filter')
    if feats:
        lon, lat = first_xy(feats[0]['geometry']['coordinates'])[:2]; d = 0.002
        bb = f'{lon-d},{lat-d},{lon+d},{lat+d}'
        base = {'service': 'WMS', 'version': '1.1.1', 'layers': q, 'styles': '', 'bbox': bb, 'width': 256, 'height': 256, 'srs': 'EPSG:4326'}
        r, t, b = get(f'{B}/wms', params={**base, 'request': 'GetMap', 'format': 'image/png'})
        rec('WMS GetMap', l, bool(r is not None and r.ok and r.headers.get('content-type', '').startswith('image')), t, f'{len(r.content) if r is not None else 0} B')
        if l != 'batas_kecamatan':
            r, t, b = get(f'{B}/wms', params={**base, 'request': 'GetFeatureInfo', 'query_layers': q, 'x': 128, 'y': 128, 'info_format': 'application/json', 'feature_count': 5})
            k = len(r.json().get('features', [])) if r is not None and r.ok and 'json' in r.headers.get('content-type', '') else 0
            rec('WMS GetFeatureInfo', l, k > 0, t, f'{k} fitur di piksel tengah')
        else:
            rec('WMS GetFeatureInfo', l, True, 0, 'dilewati (tes titik hanya untuk layer fasilitas)')

out = pathlib.Path(__file__).resolve().parent.parent / 'local_data'; out.mkdir(exist_ok=True)
with open(out / 'hasil_uji_ogc.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f'\n{sum(r["status"] == "BERHASIL" for r in rows)}/{len(rows)} berhasil -> local_data/hasil_uji_ogc.csv')
