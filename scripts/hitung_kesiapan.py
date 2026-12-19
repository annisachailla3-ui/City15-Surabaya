"""CITY15 | Hitung indeks kesiapan IIG dari evaluasi_kesiapan_iig.csv (PIC: Anggota 5).

    python scripts/hitung_kesiapan.py local_data/evaluasi_kesiapan_iig.csv
Rumus: untuk tiap komponen, (skor_perolehan / skor_maksimum) x bobot_persen; indeks = jumlahnya (skala 0-100).
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "evaluasi_kesiapan_iig.csv"
tot = 0.0
print(f"{'komponen':<22}{'skor':>8}{'bobot':>8}{'kontribusi':>13}")
for r in csv.DictReader(open(path, encoding="utf-8")):
    if r["komponen"].upper() == "JUMLAH":
        continue
    s, m, b = float(r["skor_perolehan"]), float(r["skor_maksimum"]), float(r["bobot_persen"])
    k = s / m * b
    tot += k
    print(f"{r['komponen']:<22}{int(s):>3}/{int(m):<4}{b:>7.0f}%{k:>13.3f}")
print(f"{'Indeks kesiapan IIG':<38}{tot:>13.3f} / 100")
