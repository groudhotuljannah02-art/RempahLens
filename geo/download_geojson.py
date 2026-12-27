"""
download_geojson.py — Unduh GeoJSON provinsi Indonesia sekali pakai.
Simpan ke geo/indonesia_provinces.geojson untuk peta choropleth Plotly.

Jalankan SEBELUM mengaktifkan app jika ingin peta batas provinsi:
    python geo/download_geojson.py

Sumber: indonesia-prov.geojson dari repositori publik GIS Indonesia
(https://github.com/superpikar/indonesia-geojson)
yang bersumber dari Badan Informasi Geospasial (BIG).
"""

import json
import pathlib
import sys
import urllib.request
import urllib.error

GEO_DIR = pathlib.Path(__file__).parent
OUT_PATH = GEO_DIR / "indonesia_provinces.geojson"

# URL sumber GeoJSON provinsi Indonesia (38 provinsi, MIT + CC BY 4.0)
URLS = [
    "https://raw.githubusercontent.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces/main/GeoJSON/indonesia-38-provinces.geojson",
    # Fallback mirror
    "https://raw.githubusercontent.com/ans-4175/peta-indonesia-geojson/master/provinsi.geojson",
]

def download():
    if OUT_PATH.exists():
        print(f"✅ GeoJSON sudah ada: {OUT_PATH}")
        return True

    GEO_DIR.mkdir(parents=True, exist_ok=True)
    for url in URLS:
        print(f"⏳ Mengunduh dari {url} ...")
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = r.read()
            # Validasi JSON
            json.loads(data)
            OUT_PATH.write_bytes(data)
            print(f"✅ Tersimpan: {OUT_PATH} ({len(data)//1024} KB)")
            return True
        except (urllib.error.URLError, json.JSONDecodeError) as e:
            print(f"⚠️  Gagal dari {url}: {e}")
            continue

    print("❌ Semua sumber gagal. Cek koneksi internet dan coba lagi.")
    return False

if __name__ == "__main__":
    ok = download()
    sys.exit(0 if ok else 1)
