# ASSET_CREDITS.md — RempahLens Heritage Asset Register
> Semua aset dari Wikimedia Commons. Lisensi CC BY-SA mengharuskan atribusi di UI.  
> Status: **Siap unduh** — jalankan `python tools/fetch_heritage_assets.py` dari root proyek.

---

## Aset Terverifikasi (7 aset dikurasi manual)

| ID | File Lokal | Judul Asli Wikimedia | Fotografer / Pembuat | Lisensi | URL Commons | Halaman Digunakan |
|---|---|---|---|---|---|---|
| 1 | `spices/bumbu_rempah_indonesia.jpg` | Bumbu dan Rempah-rempah Indonesia | Khlshnuramalina | CC BY-SA 4.0 | [commons](https://commons.wikimedia.org/wiki/File:Bumbu_dan_Rempah-rempah_Indonesia.jpg) | Home hero, Klasifikasi header |
| 2 | `spices/rempah_bali.jpg` | Common Spices in Bali, Indonesia | Christine Anggeline | CC BY-SA 4.0 | [commons](https://commons.wikimedia.org/wiki/File:Common_Spices_in_Bali,_Indonesia.jpg) | Home section, Ensiklopedia |
| 3 | `spices/cengkeh_closeup.jpg` | Clove close up | Sanjay Acharya | CC BY-SA 4.0 | [commons](https://commons.wikimedia.org/wiki/File:Clove_close_up.jpg) | Ensiklopedia cengkeh, Sejarah |
| 4 | `photography/pengeringan_pala.jpg` | Drying nutmeg | Arie Basuki | CC BY-SA 4.0 | [commons](https://commons.wikimedia.org/wiki/File:Drying_nutmeg.jpg) | Home section foto petani, Sejarah |
| 5 | `textiles/tenun_sasak.jpg` | Traditional sasak weaving | Rollan Budi (CC BY-SA 2.0) | CC BY-SA 2.0 | [commons](https://commons.wikimedia.org/wiki/File:Traditional_sasak_weaving.jpg) | Ensiklopedia sidebar, Sejarah |
| 6 | `patterns/batik_cap_blok.jpg` | Selection of Tjap printing blocks with traditional Batik patterns | Ian Alexander | CC BY-SA 3.0 | [commons](https://commons.wikimedia.org/wiki/File:Selection_of_Tjap_printing_blocks_with_traditional_Batik_patterns.jpg) | Kuliner section, background dekoratif |
| 7 | `photography/pengrajin_batik.jpg` | Pengrajin batik Trusmi 01 | Ahaetulla | CC BY-SA 4.0 | [commons](https://commons.wikimedia.org/wiki/File:Pengrajin_batik_Trusmi_01.jpg) | Sejarah, Ensiklopedia intro |

> **Catatan ID 5 & 7:** Foto menampilkan individu — tampilkan dengan konteks apresiasi budaya; jangan edit/crop wajah.

---

## Aset Dicari Otomatis Saat Unduh (via tools/fetch_heritage_assets.py)

Skrip akan mencari & mengunduh tambahan dengan lisensi CC-SA terverifikasi:

| Kategori | Kata Kunci Pencarian | Folder Target |
|---|---|---|
| Kayu manis | `cinnamon sticks cassia` | `spices/` |
| Ukiran kayu | `Jepara wood carving Indonesia` | `wood_carving/` |
| Sejarah Banda | `Banda Neira Maluku fort` | `photography/` |
| Lada | `black pepper piper nigrum` | `spices/` |
| Tekstur kertas tua | `old paper texture archive` | `backgrounds/` |

---

## Template Atribusi (untuk footer UI halaman)

```
Foto: [Nama Fotografer] / Wikimedia Commons / [Lisensi CC BY-SA X.0]
```

Contoh implementasi di `home.py`:
```python
st.caption("📸 Foto rempah: Khlshnuramalina / Wikimedia Commons / CC BY-SA 4.0")
```

---

## Lisensi CC BY-SA — Ringkasan Kewajiban

- **Atribusi:** Cantumkan nama pembuat dan sumber (Wikimedia Commons).
- **Share-Alike:** Jika karya ini dimodifikasi/diedarkan, lisensi yang sama berlaku.
- **Komersial:** Diizinkan untuk tujuan pendidikan/non-komersial seperti proyek UAP.

Lisensi lengkap: https://creativecommons.org/licenses/by-sa/4.0/
