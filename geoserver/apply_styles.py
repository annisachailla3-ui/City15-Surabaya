"""Buat SLD (titik per kategori + poligon kecamatan), unggah ke GeoServer, jadikan default style. python geoserver/apply_styles.py  (tambahkan --generate-only untuk hanya membuat file .sld)"""
import os, pathlib, sys, requests
from dotenv import load_dotenv
load_dotenv()
G = os.getenv('GEOSERVER_URL', 'http://localhost:8080/geoserver'); A = (os.getenv('GEOSERVER_USER', 'admin'), os.getenv('GEOSERVER_PASSWORD', '')); WS = 'city15'
OUT = pathlib.Path(__file__).parent / 'styles'; OUT.mkdir(exist_ok=True)
COL = {'kuliner': '#e67e22', 'belanja': '#d4a017', 'kesehatan': '#d9486a', 'pendidikan': '#3b6fb6', 'rekreasi': '#2e8b57', 'transportasi': '#8e5bb5'}
HEAD = '<?xml version="1.0" encoding="UTF-8"?><StyledLayerDescriptor version="1.0.0" xmlns="http://www.opengis.net/sld" xmlns:ogc="http://www.opengis.net/ogc"><NamedLayer><Name>{n}</Name><UserStyle><Title>{n}</Title><FeatureTypeStyle><Rule>'
TAIL = '</Rule></FeatureTypeStyle></UserStyle></NamedLayer></StyledLayerDescriptor>'
P = '<PointSymbolizer><Graphic><Mark><WellKnownName>circle</WellKnownName><Fill><CssParameter name="fill">{c}</CssParameter></Fill><Stroke><CssParameter name="stroke">#ffffff</CssParameter><CssParameter name="stroke-width">1</CssParameter></Stroke></Mark><Size>7</Size></Graphic></PointSymbolizer>'
POLY = '<PolygonSymbolizer><Fill><CssParameter name="fill">#A3BC91</CssParameter><CssParameter name="fill-opacity">0.25</CssParameter></Fill><Stroke><CssParameter name="stroke">#205B47</CssParameter><CssParameter name="stroke-width">1.2</CssParameter></Stroke></PolygonSymbolizer>'
styles = {f'{k}_point': HEAD.format(n=f'{k}_point') + P.format(c=v) + TAIL for k, v in COL.items()}
styles['batas_polygon'] = HEAD.format(n='batas_polygon') + POLY + TAIL
assign = {**{k: f'{k}_point' for k in COL}, 'batas_kecamatan': 'batas_polygon'}
H = {'Content-Type': 'application/vnd.ogc.sld+xml'}
for name, sld in styles.items():
    (OUT / f'{name}.sld').write_text(sld, encoding='utf-8')
    if '--generate-only' in sys.argv:
        print('ditulis', name + '.sld'); continue
    r = requests.post(f'{G}/rest/workspaces/{WS}/styles', params={'name': name}, data=sld.encode(), headers=H, auth=A)
    if r.status_code >= 400:
        r = requests.put(f'{G}/rest/workspaces/{WS}/styles/{name}', data=sld.encode(), headers=H, auth=A)
    print('style', name, r.status_code)
if '--generate-only' in sys.argv:
    sys.exit('Hanya membuat file .sld (tanpa unggah ke GeoServer).')
for layer, st in assign.items():
    r = requests.put(f'{G}/rest/layers/{WS}:{layer}', json={'layer': {'defaultStyle': {'name': st, 'workspace': WS}}}, auth=A)
    print('layer', layer, '->', st, r.status_code)
