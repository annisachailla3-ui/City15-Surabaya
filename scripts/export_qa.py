"""CITY15 | Ekspor hasil QA basis data ke CSV (PIC: Anggota 5, bersama Anggota 2).

Menjalankan database/qa.sql (hanya SELECT) pada database yang ditunjuk .env, lalu menulis CSV
dengan kolom pemeriksaan, nilai, status. Pakai untuk menghasilkan berkas ASLI dari database final
dan database hasil restore:

    python scripts/export_qa.py --out local_data/hasil_qa_akhir.csv
    DB_NAME=city15_restore_test python scripts/export_qa.py --out local_data/qa_restore.csv

(Di Command Prompt Windows: set DB_NAME=city15_restore_test lalu jalankan perintah tanpa awalan.)
Keluar dengan kode 1 bila ada pemeriksaan berstatus PERIKSA.
"""
import argparse
import csv
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True, help="berkas CSV keluaran")
ap.add_argument("--sql", default=str(ROOT / "database" / "qa.sql"))
a = ap.parse_args()

url = URL.create("postgresql+psycopg", username=os.getenv("DB_USER", "postgres"), password=os.getenv("DB_PASSWORD") or None,
                 host=os.getenv("DB_HOST", "127.0.0.1"), port=int(os.getenv("DB_PORT", "5432")), database=os.getenv("DB_NAME", "city15"))
sql = Path(a.sql).read_text(encoding="utf-8")
with create_engine(url).connect() as c:
    rows = c.execute(text(sql.replace(":", "\\:"))).fetchall()  # ":" di dalam SQL bukan parameter

out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(["pemeriksaan", "nilai", "status"])
    w.writerows(rows)
n_ok = sum(r[2] == "OK" for r in rows)
print(f"{n_ok}/{len(rows)} pemeriksaan OK -> {out}  (database: {os.getenv('DB_NAME', 'city15')})")
for r in rows:
    if r[2] != "OK":
        print("  PERIKSA:", r[0], "|", r[1])
sys.exit(0 if n_ok == len(rows) else 1)
