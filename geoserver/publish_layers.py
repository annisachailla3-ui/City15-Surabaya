"""Publikasi 7 layer PostGIS ke GeoServer + isi layanan_wms/wfs di dataset_metadata. python geoserver/publish_layers.py"""
import os, requests
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
load_dotenv()
CATS = ['kuliner', 'belanja', 'kesehatan', 'pendidikan', 'rekreasi', 'transportasi']


def admin_engine():  # mandiri: tidak memakai utils/db.py (milik A2)
    return create_engine(URL.create('postgresql+psycopg', username=os.getenv('DB_ADMIN_USER', 'postgres'), password=os.getenv('DB_ADMIN_PASSWORD'),
                                    host=os.getenv('DB_HOST', '127.0.0.1'), port=int(os.getenv('DB_PORT', 5432)), database=os.getenv('DB_NAME', 'city15')))


G = os.getenv('GEOSERVER_URL', 'http://localhost:8080/geoserver'); A = (os.getenv('GEOSERVER_USER', 'admin'), os.getenv('GEOSERVER_PASSWORD', ''))
OGC = os.getenv('OGC_BASE_URL', f'{G}/city15'); WS = 'city15'
def call(m, p, body=None, **kw):
    r = requests.request(m, f'{G}/rest{p}', json=body, auth=A, timeout=60, **kw); print(m, p, r.status_code); return r
call('POST', '/workspaces', {'workspace': {'name': WS}})
call('PUT', f'/namespaces/{WS}', {'namespace': {'prefix': WS, 'uri': 'https://city15.example.org/iig'}})  # URI sesuai panduan
e = lambda k, v: {'@key': k, '$': str(v)}
call('POST', f'/workspaces/{WS}/datastores', {'dataStore': {'name': 'city15_postgis', 'connectionParameters': {'entry': [
    e('host', os.getenv('DB_HOST', 'localhost')), e('port', os.getenv('DB_PORT', 5432)), e('database', os.getenv('DB_NAME', 'city15')),
    e('user', os.getenv('DB_USER')), e('passwd', os.getenv('DB_PASSWORD')), e('dbtype', 'postgis'), e('schema', 'public')]}}})
for n in ['batas_kecamatan'] + CATS:
    ft = {'featureType': {'name': n, 'nativeName': n, 'title': n, 'srs': 'EPSG:32749', 'projectionPolicy': 'FORCE_DECLARED'}}
    call('POST', f'/workspaces/{WS}/datastores/city15_postgis/featuretypes', ft)
    call('PUT', f'/workspaces/{WS}/datastores/city15_postgis/featuretypes/{n}', ft, params={'recalculate': 'nativebbox,latlonbbox'})
with admin_engine().begin() as c:
    for n in ['batas_kecamatan'] + CATS:
        c.execute(text("UPDATE dataset_metadata SET layanan_wms=:w, layanan_wfs=:f WHERE dataset=:d"),
                  {'d': n, 'w': f'{OGC}/wms (layer {WS}:{n})', 'f': f'{OGC}/wfs (layer {WS}:{n})'})
print('Selesai. Uji dulu di Layer Preview dan QGIS sebelum menyatakan endpoint aktif.')
