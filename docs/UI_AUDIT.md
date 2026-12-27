# RempahLens — UI Audit (Fase 1)
> Generated: 2026-12-27  
> Tujuan: Pisahkan file UI dari file logika sebelum redesign visual dimulai.

---

## 1. Peta File — UI vs Logika

### A. FILE LOGIKA — DILARANG DIUBAH SAAT REDESIGN VISUAL

| File | Fungsi | Alasan Proteksi |
|---|---|---|
| `app/ml/infer.py` | TFLite inference engine (`predict`, `available_models`, `_preprocess`) | Preprocessing fix double-normalization; seluruh pipeline model |
| `app/pages/classify.py` | Halaman klasifikasi AI — routing hasil + binding semua state | Semua `st.` widget, `_pick_result`, `SPICE_RESCUE`, query model |
| `app/data/spices.py` | Dataset 31 kelas, `get_sample_image`, `CLASS_ORDER` | Dipakai oleh classify + encyclopedia + home |
| `app/data/dishes.py` | Dataset masakan, `DISHES` dict | Dipakai oleh classify (kuliner terkait) + culinary |
| `app/data/provinces.py` | Koordinat provinsi untuk peta Plotly | Dipakai oleh map_page |
| `app/data/timeline.py` | Data TIMELINE untuk halaman sejarah | Konten data |
| `app/spice_data.py` | Legacy data (REGION_COORDS, SPICE_DATA, INDONESIAN_DISHES) | Mungkin masih direferensi; periksa dulu |

### B. FILE UI — BOLEH DIUBAH (HANYA BAGIAN VISUAL)

| File | Tanggung Jawab | Perhatian |
|---|---|---|
| `app/styles/theme.py` | Seluruh CSS design system (inject via `st.markdown`) | Hati-hati selector prediksi bar `.rl-pred-*` — jangan hapus |
| `app/pages/home.py` | Halaman beranda: hero, stats, peta preview, spice grid, dish strip | Fungsi routing via `st.session_state["page"]` tetap ada |
| `app/pages/encyclopedia.py` | Filter + grid kartu rempah | Filter state: `st_filter_cat`, `st_search_q` |
| `app/pages/culinary.py` | Grid masakan + filter region | Filter state: `cul_region`, `cul_diff`, `cul_search` |
| `app/pages/history.py` | Timeline sejarah | Data dari `data/timeline.py` |
| `app/pages/map_page.py` | Peta Plotly Scattergeo | State: `map_sel`; Plotly figure logic **jangan diubah** |
| `app/app.py` | Entry point, router, topbar nav | Kolom nav + `st.query_params["page"]` jangan diubah |
| `app/components/layout.py` | Helper `section_header`, `page_header`, `navbar` | Navbar lama (unused setelah topbar fix) |
| `app/components/spice_card.py` | Helper `mini_card` | Bisa diperbarui tampilannya |
| `app/components/map.py` | SVG fallback + `render_map` | Logika render Plotly jangan diubah |

---

## 2. Inventaris Binding Halaman Klasifikasi AI

### State Keys (session_state / widget keys)
| Key | Tipe | Fungsi |
|---|---|---|
| `clf_upload` | `st.file_uploader` | Input gambar utama |
| `clf_model` | `st.radio` | Pilihan model: `"mobilenet"` / `"cnn_custom"` |
| `clf_run` | `st.button` | Trigger inferensi (disabled jika tidak ada upload) |

### Import Fungsi Logika
```python
from ml.infer import available_models   # cek model tersedia
from ml.infer import predict            # jalankan TFLite
from data.spices import SPICES, get_sample_image
from data.dishes import DISHES          # kuliner terkait
```

### Alur Inferensi (JANGAN DIUBAH)
1. `available_models()` → list model tersedia di `models/`
2. Upload via `st.file_uploader(key="clf_upload")`
3. Radio pilih model `key="clf_model"`, default index `mobilenet`
4. Button `key="clf_run"` → `predict(img, model_key, top_k=5)` → results
5. `_pick_result(results)` → `(best_key, best_conf, rescued)` via `SPICE_RESCUE=0.05`
6. Tampilkan hasil: 1 nama rempah besar + bar Top-5 + detail kartu + kuliner terkait

### Variabel Kritis
| Variabel | Nilai | Jangan diubah |
|---|---|---|
| `SPICE_RESCUE` | `0.05` | Threshold rescue "bukan rempah" |
| `MODEL_LABELS` | dict label display | Hanya tampilan, aman diubah teks |
| `MODEL_DESC` | dict deskripsi model | Hanya tampilan |

---

## 3. Struktur Folder Setelah Fase 1

```
RempahLens/
  app/            — kode aplikasi
  assets/
    heritage/     — aset budaya (dibuat Fase 1)
      patterns/   — motif batik, ragam hias SVG
      textiles/   — foto tenun/songket
      wood_carving/ — ukiran kayu
      botanical/  — ilustrasi/foto botani rempah
      spices/     — foto rempah makro
      photography/ — dokumentasi petani, proses, perkebunan
      backgrounds/ — tekstur kertas, teak, arsip
  docs/
    UI_AUDIT.md   — file ini
  tools/
    fetch_heritage_assets.py  — skrip pengunduh aset
  ASSET_CREDITS.md — tabel lisensi
  data/raw/       — dataset training (jangan diubah)
  models/         — model TFLite
```

---

## 4. Ringkasan Proteksi Fase 2–4

- **Jangan sentuh** `classify.py`, `infer.py`, `spices.py`, `dishes.py`, `provinces.py`
- `map_page.py`: hanya ubah header HTML dan wrapper visual; Plotly figure logic utuh
- `app.py`: hanya ubah CSS topbar; routing + query_params utuh
- Semua `st.button` navigasi pakai `key=f"topnav_{key}"` → jangan duplikat key
