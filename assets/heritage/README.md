# assets/heritage — Folder Aset Budaya Indonesia

Folder ini menyimpan aset heritage yang digunakan untuk redesign visual RempahLens.  
Semua gambar bersumber dari Wikimedia Commons dengan lisensi Creative Commons.

## Struktur Subfolder

```
heritage/
  patterns/      Motif batik, blok cap, ragam hias Nusantara
  textiles/      Foto tenun, songket, kain tradisional Indonesia
  wood_carving/  Ukiran kayu Jepara, Toraja, Banjar
  botanical/     Ilustrasi / foto botani rempah (close-up ilmiah)
  spices/        Foto rempah makro — cengkeh, pala, kayu manis, lada, dll
  photography/   Dokumentasi petani, proses pengeringan, perkebunan, bangunan bersejarah
  backgrounds/   Tekstur kertas arsip, kayu teak, kanvas krem untuk latar halaman
```

## Cara Mengisi Folder

Jalankan dari **root proyek** (folder RempahLens/):

```bash
python tools/fetch_heritage_assets.py
```

Skrip akan:
1. Mengunduh 7 aset terverifikasi dari Wikimedia Commons
2. Mencari & mengunduh ~4 aset tambahan via Commons API (CC license only)
3. Resize otomatis ke maks 1600px lebar, JPEG quality 82
4. Melewati file yang sudah ada

## Referensi Lisensi

Lihat `ASSET_CREDITS.md` di root proyek untuk tabel lengkap atribusi.

Semua aset berlisensi **CC BY-SA** — wajib cantumkan nama fotografer dan sumber
di UI halaman yang menggunakan foto tersebut.

## Penggunaan dalam Kode

```python
import pathlib
ASSETS = pathlib.Path(__file__).parent.parent / "assets" / "heritage"

# Contoh muat gambar hero
hero_img = ASSETS / "spices" / "bumbu_rempah_indonesia.jpg"
if hero_img.exists():
    st.image(str(hero_img), use_container_width=True)
```

Untuk URL CDN langsung (tanpa download lokal), gunakan thumb.wikimedia.org:
```
https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cd/Bumbu_dan_Rempah-rempah_Indonesia.jpg/1920px-Bumbu_dan_Rempah-rempah_Indonesia.jpg
```
