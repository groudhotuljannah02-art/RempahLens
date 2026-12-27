"""
provinces.py — Data provinsi Indonesia.
Koordinat: titik represektatif provinsi (perkiraan pusat wilayah, basis data
geografis publik). Dipakai sebagai fallback marker peta saat GeoJSON provinsi
belum diunduh.
Nama provinsi mengikuti penamaan resmi; cocokkan dengan properti 'state'
pada GeoJSON indonesia.geojson (kode "Propinsi").
"""

PROVINCES = {
    # Sumatera
    "Aceh":                {"lat":  4.70, "lon": 96.55},
    "Sumatera Utara":      {"lat":  2.12, "lon": 99.54},
    "Sumatera Barat":      {"lat": -0.74, "lon": 100.80},
    "Riau":                {"lat":  0.29, "lon": 101.71},
    "Kepulauan Riau":      {"lat":  0.55, "lon": 104.45},
    "Jambi":               {"lat": -1.61, "lon": 103.61},
    "Bengkulu":            {"lat": -3.80, "lon": 102.27},
    "Sumatera Selatan":    {"lat": -3.32, "lon": 103.91},
    "Kepulauan Bangka Belitung": {"lat": -2.35, "lon": 106.44},
    "Lampung":             {"lat": -4.56, "lon": 105.40},
    # Jawa
    "Banten":              {"lat": -6.10, "lon": 106.15},
    "DKI Jakarta":         {"lat": -6.21, "lon": 106.85},
    "Jawa Barat":          {"lat": -6.92, "lon": 107.61},
    "Jawa Tengah":         {"lat": -7.15, "lon": 110.14},
    "DI Yogyakarta":       {"lat": -7.80, "lon": 110.37},
    "Jawa Timur":          {"lat": -7.54, "lon": 112.24},
    # Kalimantan
    "Kalimantan Barat":    {"lat":  0.13, "lon": 109.34},
    "Kalimantan Tengah":   {"lat": -1.68, "lon": 113.38},
    "Kalimantan Selatan":  {"lat": -3.09, "lon": 115.28},
    "Kalimantan Timur":    {"lat":  1.68, "lon": 116.42},
    "Kalimantan Utara":    {"lat":  3.30, "lon": 117.30},
    # Sulawesi
    "Sulawesi Utara":      {"lat":  1.49, "lon": 124.84},
    "Gorontalo":           {"lat":  0.54, "lon": 123.06},
    "Sulawesi Tengah":     {"lat": -1.43, "lon": 121.44},
    "Sulawesi Barat":      {"lat": -3.30, "lon": 119.35},
    "Sulawesi Selatan":    {"lat": -5.14, "lon": 119.42},
    "Sulawesi Tenggara":   {"lat": -4.14, "lon": 122.17},
    # Bali & Nusa Tenggara
    "Bali":                {"lat": -8.34, "lon": 115.09},
    "Nusa Tenggara Barat": {"lat": -8.65, "lon": 117.36},
    "Nusa Tenggara Timur": {"lat": -8.66, "lon": 121.08},
    # Maluku & Papua
    "Maluku":              {"lat": -3.24, "lon": 130.14},
    "Maluku Utara":        {"lat":  1.57, "lon": 127.84},
    "Papua Barat":         {"lat": -1.33, "lon": 133.17},
    "Papua":               {"lat": -4.20, "lon": 138.10},
    "Papua Barat Daya":    {"lat": -0.90, "lon": 132.60},
    "Papua Tengah":        {"lat": -4.40, "lon": 136.80},
    "Papua Pegunungan":    {"lat": -4.80, "lon": 140.10},
    "Papua Selatan":       {"lat": -6.60, "lon": 140.70},
}
