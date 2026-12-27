#!/usr/bin/env python3
"""
tools/fetch_heritage_assets.py — RempahLens Fase 1
Unduh & optimasi aset budaya dari Wikimedia Commons ke assets/heritage/.

Jalankan dari root proyek:
    python tools/fetch_heritage_assets.py

Requires: Pillow (pip install Pillow)
"""

import json
import os
import pathlib
import sys
import urllib.request
import urllib.parse

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow belum terinstall. Jalankan: pip install Pillow")
    sys.exit(1)

ROOT = pathlib.Path(__file__).parent.parent
ASSETS_DIR = ROOT / "assets" / "heritage"
CREDITS_OUT = ROOT / "ASSET_CREDITS.md"

TARGET_WIDTH = 1600   # px lebar maksimum gambar tersimpan
JPEG_QUALITY = 82

# ---------------------------------------------------------------------------
# MANIFEST ASET TERVERIFIKASI (dikurasi manual — lisensi sudah diverifikasi)
# ---------------------------------------------------------------------------
CURATED_ASSETS = [
    {
        "id": 1,
        "commons_title": "Bumbu_dan_Rempah-rempah_Indonesia.jpg",
        "local_name": "bumbu_rempah_indonesia.jpg",
        "folder": "spices",
        "credit": "Khlshnuramalina",
        "license": "CC BY-SA 4.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Bumbu_dan_Rempah-rempah_Indonesia.jpg",
        "used_in": ["Home hero", "Klasifikasi header"],
    },
    {
        "id": 2,
        "commons_title": "Common_Spices_in_Bali%2C_Indonesia.jpg",
        "local_name": "rempah_bali.jpg",
        "folder": "spices",
        "credit": "Christine Anggeline",
        "license": "CC BY-SA 4.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Common_Spices_in_Bali,_Indonesia.jpg",
        "used_in": ["Home section", "Ensiklopedia"],
    },
    {
        "id": 3,
        "commons_title": "Clove_close_up.jpg",
        "local_name": "cengkeh_closeup.jpg",
        "folder": "spices",
        "credit": "Sanjay Acharya",
        "license": "CC BY-SA 4.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Clove_close_up.jpg",
        "used_in": ["Ensiklopedia cengkeh", "Sejarah"],
    },
    {
        "id": 4,
        "commons_title": "Drying_nutmeg.jpg",
        "local_name": "pengeringan_pala.jpg",
        "folder": "photography",
        "credit": "Arie Basuki",
        "license": "CC BY-SA 4.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Drying_nutmeg.jpg",
        "used_in": ["Home section petani", "Sejarah"],
    },
    {
        "id": 5,
        "commons_title": "Traditional_sasak_weaving.jpg",
        "local_name": "tenun_sasak.jpg",
        "folder": "textiles",
        "credit": "Rollan Budi",
        "license": "CC BY-SA 2.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Traditional_sasak_weaving.jpg",
        "used_in": ["Ensiklopedia sidebar", "Sejarah"],
    },
    {
        "id": 6,
        "commons_title": "Selection_of_Tjap_printing_blocks_with_traditional_Batik_patterns.jpg",
        "local_name": "batik_cap_blok.jpg",
        "folder": "patterns",
        "credit": "Ian Alexander",
        "license": "CC BY-SA 3.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Selection_of_Tjap_printing_blocks_with_traditional_Batik_patterns.jpg",
        "used_in": ["Kuliner section", "Sejarah"],
    },
    {
        "id": 7,
        "commons_title": "Pengrajin_batik_Trusmi_01.jpg",
        "local_name": "pengrajin_batik.jpg",
        "folder": "photography",
        "credit": "Ahaetulla",
        "license": "CC BY-SA 4.0",
        "commons_url": "https://commons.wikimedia.org/wiki/File:Pengrajin_batik_Trusmi_01.jpg",
        "used_in": ["Sejarah", "Ensiklopedia intro"],
    },
]

# ---------------------------------------------------------------------------
# KATA KUNCI PENCARIAN OTOMATIS (tambahan via Commons API)
# ---------------------------------------------------------------------------
AUTO_SEARCH = [
    {"keyword": "cinnamon sticks cassia filetype:bitmap", "local_name": "kayu_manis.jpg",
     "folder": "spices", "used_in": ["Ensiklopedia kayu manis"]},
    {"keyword": "Jepara wood carving Indonesia filetype:bitmap", "local_name": "ukiran_jepara.jpg",
     "folder": "wood_carving", "used_in": ["Sejarah", "Home ornamen"]},
    {"keyword": "Banda Neira fort Maluku filetype:bitmap", "local_name": "banda_neira.jpg",
     "folder": "photography", "used_in": ["Sejarah jalur rempah"]},
    {"keyword": "black pepper piper nigrum filetype:bitmap", "local_name": "lada_hitam.jpg",
     "folder": "spices", "used_in": ["Ensiklopedia lada"]},
]

ALLOWED_LICENSES = {"cc-by-4.0", "cc-by-sa-4.0", "cc-by-sa-3.0", "cc-by-sa-2.0",
                    "cc-by-3.0", "cc-by-2.0", "public-domain", "cc0"}


def _ensure_dirs():
    for sub in ("patterns", "textiles", "wood_carving", "botanical",
                "spices", "photography", "backgrounds"):
        (ASSETS_DIR / sub).mkdir(parents=True, exist_ok=True)


def _special_filepath_url(title: str, width: int) -> str:
    """Commons Special:FilePath redirect — urllib follows the redirect to thumb."""
    decoded = urllib.parse.unquote(title)
    encoded = urllib.parse.quote(decoded, safe="")
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{encoded}?width={width}"


def _download_and_resize(url: str, dest: pathlib.Path, label: str) -> bool:
    if dest.exists():
        print(f"  ✓ skip (já existe): {dest.name}")
        return True
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "RempahLens/1.0 (UAP ML)"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        import io
        img = Image.open(io.BytesIO(data)).convert("RGB")
        if img.width > TARGET_WIDTH:
            ratio = TARGET_WIDTH / img.width
            new_h = int(img.height * ratio)
            img = img.resize((TARGET_WIDTH, new_h), Image.LANCZOS)
        img.save(str(dest), "JPEG", quality=JPEG_QUALITY, optimize=True)
        print(f"  ✓ {label} → {dest.name} ({img.width}×{img.height})")
        return True
    except Exception as exc:
        print(f"  ✗ {label}: {exc}")
        return False


def _search_commons(keyword: str) -> dict | None:
    """Cari file di Commons, return dict {title, url, credit, license} jika lisensi OK."""
    api = (
        "https://commons.wikimedia.org/w/api.php?action=query"
        f"&generator=search&gsrsearch={urllib.parse.quote(keyword)}"
        "&gsrnamespace=6&gsrlimit=10"
        "&prop=imageinfo&iiprop=url%7Cextmetadata"
        "&iiextmetadatalanguage=en&format=json"
    )
    try:
        req = urllib.request.Request(api, headers={"User-Agent": "RempahLens/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        pages = data.get("query", {}).get("pages", {})
        for page in pages.values():
            ii = page.get("imageinfo", [{}])[0]
            meta = ii.get("extmetadata", {})
            lic = meta.get("License", {}).get("value", "").lower()
            if lic in ALLOWED_LICENSES:
                artist = meta.get("Artist", {}).get("value", "Unknown")
                import re
                artist = re.sub(r"<[^>]+>", "", artist).strip()
                return {
                    "title": page["title"].replace("File:", ""),
                    "url": ii.get("url", ""),
                    "credit": artist,
                    "license": meta.get("LicenseShortName", {}).get("value", lic),
                    "commons_url": page.get("imageinfo", [{}])[0].get("descriptionurl", ""),
                }
    except Exception as exc:
        print(f"  ✗ search '{keyword}': {exc}")
    return None


def main():
    _ensure_dirs()
    results = []

    print("\n=== CURATED ASSETS ===")
    for asset in CURATED_ASSETS:
        url = _special_filepath_url(asset["commons_title"], TARGET_WIDTH)
        dest = ASSETS_DIR / asset["folder"] / asset["local_name"]
        ok = _download_and_resize(url, dest, asset["commons_title"])
        results.append({**asset, "downloaded": ok, "local_path": str(dest.relative_to(ROOT))})

    print("\n=== AUTO SEARCH ASSETS ===")
    for item in AUTO_SEARCH:
        found = _search_commons(item["keyword"])
        if not found:
            print(f"  ✗ tidak ada hasil CC untuk: {item['keyword']}")
            continue
        dest = ASSETS_DIR / item["folder"] / item["local_name"]
        ok = _download_and_resize(found["url"], dest, found["title"])
        if ok:
            results.append({
                "id": f"auto-{item['local_name']}",
                "commons_title": found["title"],
                "local_name": item["local_name"],
                "folder": item["folder"],
                "credit": found["credit"],
                "license": found["license"],
                "commons_url": found.get("commons_url", ""),
                "used_in": item["used_in"],
                "downloaded": ok,
                "local_path": str(dest.relative_to(ROOT)),
            })

    # Hitung ringkasan
    done = [r for r in results if r.get("downloaded")]
    print(f"\n=== SELESAI: {len(done)}/{len(results)} aset berhasil ===")
    for r in done:
        print(f"  assets/heritage/{r['folder']}/{r['local_name']}")

    print(f"\nLihat ASSET_CREDITS.md untuk daftar lengkap.")
    print("Jalankan Fase 2 setelah konfirmasi aset terkumpul.")


if __name__ == "__main__":
    main()
