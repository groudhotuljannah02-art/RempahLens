# 🌶️ RempahLens — Mengenal Warisan Rempah Nusantara melalui Klasifikasi Citra Menggunakan CNN dan MobileNetV2

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/TensorFlow-2.13%2B-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.31%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Model-CNN%20Custom%20%7C%20MobileNetV2-00C853?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Dataset-Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
</p>

<p align="center">
  <b>Identifikasi rempah-rempah Indonesia secara instan dengan kecerdasan buatan.</b><br/>
  Didukung Transfer Learning · Peta Interaktif · Ensiklopedia 31 Rempah · Inferensi TFLite < 1 detik
</p>

---

## ✨ Fitur Utama

| Fitur | Keterangan |
|---|---|
| 📸 **Klasifikasi AI** | Upload foto → Top-5 prediksi + detail rempah + masakan terkait |
| 🗺️ **Peta Rempah** | Choropleth GeoJSON provinsi (Plotly) + marker koordinat asli |
| 📖 **Ensiklopedia** | 31 kelas (30 rempah + 1 kelas negatif) lengkap foto asli dataset |
| 🍜 **Kuliner Nusantara** | 16 masakan asli Indonesia beserta rempah utamanya |
| 📜 **Sejarah Rempah** | Timeline 2500 SM–2009 jalur perdagangan rempah dunia |
| 🎨 **Design System** | Digital museum theme — Playfair Display + Plus Jakarta Sans |

---

## 🏗️ Arsitektur Model

```
Input (224×224×3)
     │
     ├─── MobileNetV2 (transfer learning, imagenet) ──┐
     │    └─ GlobalAvgPool → BN → Dropout(0.4)        │
     │       → Dense(256) → BN → Dropout(0.3)          ├─→ Softmax(N kelas)
     │                                                │
     └─── CNN Custom (from scratch, 5 blok conv) ─────┘
          └─ Conv(32→64→128→256→512) + MaxPool + BN
             → GlobalAvgPool → Dense(512) → Dense(256)
```

**Strategi Training:**
- MobileNetV2 — Transfer Learning dari ImageNet:
  - Phase 1 — Head Training: base frozen, Adam lr=1e-3, epoch≤25
  - Phase 2 — Fine-tuning: unfreeze top-30 layers, Adam lr=1e-5, epoch≤10
- CNN Custom — dibangun & dilatih penuh dari nol: Adam lr=1e-3, epoch≤40
- Augmentasi (kedua model): RandomFlip, RandomRotation, RandomZoom, RandomContrast, RandomTranslation
- Callback: EarlyStopping(patience=8), ReduceLROnPlateau, ModelCheckpoint

---

## 📊 Hasil Evaluasi

| Model | Test Accuracy | Keterangan |
|---|---|---|
| MobileNetV2 (Transfer Learning) | **84%** | Fine-tuning top-30 layers dari ImageNet |
| CNN Custom (From Scratch) | **60%** | 5 blok Conv dilatih penuh dari nol |

> Training dilakukan di Google Colab dengan GPU T4, dataset 6.510 gambar, 31 kelas rempah, split 70/15/15.
> MobileNetV2 dipilih sebagai model utama inferensi karena akurasi lebih tinggi.

---

## 🗂️ Struktur Proyek

```
RempahLens/
├── app/
│   ├── app.py                  # Entry point — router + sidebar navigasi
│   ├── pages/                  # 6 halaman (home, classify, encyclopedia,
│   │                           #   map_page, culinary, history)
│   ├── components/             # layout, map SVG, spice_card
│   ├── data/                   # spices.py (31 kelas), dishes.py,
│   │                           #   timeline.py, provinces.py (37 provinsi)
│   ├── ml/                     # infer.py — inferensi TFLite
│   ├── styles/                 # theme.py — design system CSS
│   ├── spice_data.py           # (legacy v1 — tidak dipakai)
│   └── ui_components.py        # (legacy v1 — tidak dipakai)
├── geo/
│   ├── download_geojson.py     # Unduh GeoJSON provinsi dari BIG mirror
│   └── indonesia_provinces.geojson  # (opsional — hasil unduhan)
├── notebooks/
│   └── training.ipynb          # Notebook training Google Colab
├── models/
│   ├── mobilenet.tflite        # ← taruh di sini setelah training
│   ├── cnn_custom.tflite       # ← taruh di sini setelah training
│   └── class_names.txt         # ← dihasilkan otomatis saat training
├── data/
│   └── raw/                    # ← dataset Kaggle diekstrak di sini
│       ├── adas/ … wijen/      # 31 folder kelas (foto asli dipakai UI)
├── requirements.txt
├── .gitignore
└── README.md
```

> **Peta choropleth:** untuk mengaktifkan batas provinsi interaktif, jalankan
> `python geo/download_geojson.py` sekali. Tanpa file GeoJSON, aplikasi otomatis
> fallback ke scatter marker koordinat provinsi (tetap proporsional dan informatif).
>
> **File legacy:** `app/spice_data.py` dan `app/ui_components.py` berasal dari v1
> dan tidak diimpor oleh router v2 — aman diabaikan atau dihapus manual.

---

## 🚀 Panduan Instalasi & Menjalankan

### Prasyarat
- Python 3.10+
- Git
- Akun Google (untuk Colab training)
- Akun Kaggle (untuk download dataset)

### 1. Clone Repository

```bash
git clone https://github.com/groudhotuljannah02-art/RempahLens.git
cd RempahLens
```

### 2. Buat Virtual Environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Dataset

Dataset: [Indonesian Spices Dataset — Kaggle](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset)

```bash
# Pastikan kaggle.json sudah dikonfigurasi
kaggle datasets download -d albertnathaniel12/indonesian-spices-dataset
# Ekstrak ke data/raw/
```

### 5. Training Model (Google Colab)

1. Upload dataset ke Google Drive → folder `RempahLens/dataset/`
2. Buka `notebooks/training.ipynb` di Google Colab
3. Runtime → Change runtime type → **T4 GPU**
4. Jalankan semua sel (Ctrl+F9)
5. Model tersimpan otomatis ke `Drive/RempahLens/models/`
7. Download `mobilenet.tflite`, `cnn_custom.tflite`, `class_names.txt`
7. Taruh ketiga file di folder `models/`

### 6. Jalankan Aplikasi

```bash
streamlit run app/app.py
```

Buka browser → `http://localhost:8501`

---

## ☁️ Deployment (Streamlit Community Cloud)

1. Push ke GitHub (pastikan `models/` ada di `.gitignore` atau upload model ke repo)
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. New app → pilih repo → `app/app.py`
4. Deploy

> **Catatan:** Upload file `.tflite` dan `class_names.txt` ke repo sebelum deploy, karena Streamlit Cloud tidak bisa akses file lokal.

---

## 🌶️ Dataset

| Properti | Detail |
|---|---|
| Sumber | [Kaggle — Indonesian Spices Dataset](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset) |
| Tipe | Gambar klasifikasi |
| Jumlah Kelas | Lihat dataset (augmentasi otomatis jika < 5.000 gambar) |
| Format | JPEG/PNG |
| Lisensi | Lihat halaman Kaggle |

---

## 🛠️ Tech Stack

- **Backend ML:** TensorFlow 2.13+, Keras
- **Inferensi:** TFLite (< 1 detik)
- **Frontend:** Streamlit 1.31+, CSS3 Animations, SVG
- **Training:** Google Colab (T4 GPU)
- **Augmentasi:** Keras ImageDataGenerator / tf.keras.layers augmentation
- **Deployment:** Streamlit Community Cloud

---

## 📝 Lisensi

MIT License — bebas digunakan untuk keperluan akademik dan non-komersial.

---

## 👨‍💻 Author

Dibuat untuk **UAP Machine Learning — Universitas Muhammadiyah Malang**

> *"Rempah adalah identitas bangsa — teknologi adalah jembatannya."*
