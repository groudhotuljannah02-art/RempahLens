# 🌶️ RempahLens — Klasifikasi Citra Rempah-Rempah Indonesia dengan CNN dan MobileNetV2

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/TensorFlow-2.13%2B-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.31%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/TFLite-Inferensi%20%3C1s-00C853?style=for-the-badge&logo=tensorflow&logoColor=white"/>
  <img src="https://img.shields.io/badge/Dataset-Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white"/>
  <img src="https://img.shields.io/badge/Kelas-31%20Rempah-8B4513?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
</p>

<p align="center">
  <b>Identifikasi rempah-rempah Indonesia secara instan dari foto menggunakan kecerdasan buatan.</b><br/>
  Transfer Learning MobileNetV2 · CNN From Scratch · Ensiklopedia 31 Rempah · Peta Choropleth Interaktif
</p>

---

## 📌 Deskripsi Proyek

**RempahLens** adalah aplikasi berbasis web yang memanfaatkan _deep learning_ untuk mengidentifikasi jenis rempah-rempah Indonesia dari gambar foto. Proyek ini dibangun sebagai Ujian Akhir Praktikum (UAP) Machine Learning di **Universitas Muhammadiyah Malang**, dengan tujuan menggabungkan pelestarian warisan kuliner Nusantara dan teknologi klasifikasi citra modern.

Aplikasi ini membandingkan dua pendekatan model:
- **CNN Custom** — dilatih penuh dari nol (_from scratch_) sebagai baseline
- **MobileNetV2** — _transfer learning_ dari bobot ImageNet untuk performa optimal

Selain fungsi klasifikasi, RempahLens juga menyediakan ensiklopedia digital 31 rempah, peta sebaran rempah per provinsi, 54 resep masakan Nusantara, dan garis waktu sejarah perdagangan rempah dunia — semuanya dalam satu antarmuka terintegrasi bertema _digital museum heritage_.

---

## ✨ Fitur Utama

| # | Fitur | Deskripsi |
|---|---|---|
| 1 | 📸 **Klasifikasi AI** | Upload foto → prediksi Top-5 nama rempah + confidence bar + detail botani + masakan terkait |
| 2 | 🗺️ **Peta Rempah Nusantara** | Choropleth interaktif (Plotly + GeoJSON 38 provinsi) + marker koordinat asal rempah |
| 3 | 📖 **Ensiklopedia** | 31 kelas dengan nama latin, deskripsi, khasiat, asal daerah, foto dari dataset asli |
| 4 | 🍜 **Kuliner Nusantara** | 54 masakan Indonesia — rempah utama, deskripsi, foto asli, asal provinsi |
| 5 | 📜 **Sejarah Rempah** | Timeline interaktif 2500 SM – 2009 M: jalur perdagangan, pengaruh kolonial, era modern |
| 6 | 🎨 **Heritage Design** | Antarmuka digital museum — Playfair Display + motif batik Kawung/Parang via SVG inline |

---

## 🏗️ Arsitektur Model

### MobileNetV2 (Transfer Learning)

```
Input (224×224×3)
        │
  MobileNetV2 Backbone
  (bobot ImageNet, include_top=False)
        │
  GlobalAveragePooling2D
        │
  BatchNormalization
        │
  Dropout(0.4)
        │
  Dense(256, activation='relu')
        │
  BatchNormalization
        │
  Dropout(0.3)
        │
  Dense(31, activation='softmax')
```

**Strategi Training — 2 Fase:**

| Fase | Layer Dilatih | Learning Rate | Epoch Maks | Tujuan |
|---|---|---|---|---|
| Phase 1 — Head | Hanya Dense head (base frozen) | 1e-3 | 25 | Adaptasi classifier ke dataset baru |
| Phase 2 — Fine-tune | Top-30 layer MobileNetV2 + head | 1e-5 | 10 | Penyesuaian fitur halus pada domain rempah |

---

### CNN Custom (From Scratch)

```
Input (224×224×3)
        │
  Conv2D(32) + BN + ReLU + MaxPool(2×2)
        │
  Conv2D(64) + BN + ReLU + MaxPool(2×2)
        │
  Conv2D(128) + BN + ReLU + MaxPool(2×2)
        │
  Conv2D(256) + BN + ReLU + MaxPool(2×2)
        │
  Conv2D(512) + BN + ReLU + MaxPool(2×2)
        │
  GlobalAveragePooling2D
        │
  Dense(512, activation='relu') + Dropout(0.5)
        │
  Dense(256, activation='relu') + Dropout(0.3)
        │
  Dense(31, activation='softmax')
```

**Training:** Adam lr=1e-3 · Epoch maks 40 · Dilatih penuh dari nol tanpa bobot pretrained

---

### Augmentasi Data (Kedua Model)

| Teknik Augmentasi | Parameter |
|---|---|
| RandomFlip | horizontal |
| RandomRotation | ±20% |
| RandomZoom | ±15% |
| RandomContrast | ±20% |
| RandomTranslation | ±10% (height & width) |

**Callback yang Digunakan:**
- `EarlyStopping(patience=8, restore_best_weights=True)`
- `ReduceLROnPlateau(factor=0.3, patience=4, min_lr=1e-7)`
- `ModelCheckpoint(save_best_only=True)`

---

## 📊 Hasil Evaluasi

### Perbandingan Model

| Model | Val Accuracy | Test Accuracy | Inference Time | Ukuran TFLite |
|---|---|---|---|---|
| **MobileNetV2** (Transfer Learning) | ~86% | **84%** | < 1 detik | ~9 MB |
| **CNN Custom** (From Scratch) | ~63% | **60%** | < 1 detik | ~18 MB |

> **MobileNetV2 dipilih sebagai model utama inferensi** karena test accuracy 24 poin lebih tinggi dari CNN Custom. CNN Custom digunakan sebagai model pembanding untuk memperlihatkan keunggulan transfer learning.

> _Catatan: inference time adalah rata-rata waktu pemrosesan per gambar saat prediksi single-image, diukur pada CPU (tanpa GPU). Ukuran model mengacu pada file `.tflite` setelah konversi, bukan konsumsi RAM runtime._

---

### 📉 Accuracy & Loss Visualization

Kurva training lengkap tersedia di `notebooks/training.ipynb`.

**MobileNetV2:**
- Phase 1 (head training): validation accuracy naik cepat dari ~40% ke ~82% dalam 10 epoch pertama
- Phase 2 (fine-tuning): konvergensi stabil, validation loss terus turun, early stopping aktif di epoch ke ~8

**CNN Custom:**
- Epoch awal (1–10): training accuracy naik cepat, validation accuracy tertinggal (overfitting ringan)
- Epoch 15–25: gap training–validation mulai stabil, plateau sekitar 60% validation accuracy
- ReduceLROnPlateau aktif 2× untuk melewati lokal minima

---

### 🧩 Distribusi Kelas Dataset

| Properti | Detail |
|---|---|
| Total kelas | 31 (30 rempah + 1 kelas negatif `bukan_rempah`) |
| Total gambar | ~6.510 gambar (setelah augmentasi otomatis jika kelas < 200 gambar) |
| Split data | Train 70% · Validation 15% · Test 15% |
| Resolusi input | 224 × 224 piksel (resize otomatis) |

**31 Kelas Rempah:**

```
adas          andaliman      asam jawa      bawang bombai   bawang merah
bawang putih  biji ketumbar  bukan rempah   bunga lawang    cengkeh
daun jeruk    daun kemangi   daun ketumbar  daun salam      jahe
jinten        kapulaga       kayu manis     kayu secang     kemiri
kemukus       kencur         kluwek         kunyit          lada
lengkuas      pala           saffron        serai           vanili
wijen
```

---

## 🗂️ Struktur Proyek

```
RempahLens/
├── app/
│   ├── app.py
│   ├── pages/
│   │   ├── home.py
│   │   ├── classify.py
│   │   ├── encyclopedia.py
│   │   ├── culinary.py
│   │   ├── history.py
│   │   └── map_page.py
│   ├── components/
│   │   ├── layout.py
│   │   ├── spice_card.py
│   │   └── map_svg.py
│   ├── data/
│   │   ├── spices.py
│   │   ├── dishes.py
│   │   ├── timeline.py
│   │   └── provinces.py
│   ├── ml/
│   │   └── infer.py
│   └── styles/
│       └── theme.py
├── geo/
│   ├── download_geojson.py
│   └── indonesia_provinces.geojson
├── models/
│   ├── mobilenet.tflite
│   ├── cnn_custom.tflite
│   └── class_names.txt
├── notebooks/
│   └── training.ipynb
├── assets/
│   └── heritage/
├── data/
│   └── raw/
├── docs/
│   └── UI_AUDIT.md
├── tools/
│   └── fetch_heritage_assets.py
├── ASSET_CREDITS.md
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Panduan Instalasi

### Prasyarat

- Python 3.10 atau lebih baru
- Git
- Akun Google (untuk Google Colab)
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

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Dataset (Kaggle)

Dataset: [Indonesian Spices Dataset — Kaggle](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset)

```bash
# Pastikan ~/.kaggle/kaggle.json sudah dikonfigurasi
kaggle datasets download -d albertnathaniel12/indonesian-spices-dataset
unzip indonesian-spices-dataset.zip -d data/raw/
```

### 5. Training Model di Google Colab

1. Upload folder `data/raw/` ke Google Drive → `MyDrive/RempahLens/dataset/`
2. Buka `notebooks/training.ipynb` di [Google Colab](https://colab.research.google.com)
3. Pilih runtime: **Runtime → Change runtime type → T4 GPU**
4. Jalankan semua sel (Ctrl+F9)
5. Model tersimpan otomatis ke `MyDrive/RempahLens/models/`
6. Download tiga file: `mobilenet.tflite`, `cnn_custom.tflite`, `class_names.txt`
7. Taruh ketiga file di folder `models/` di repo lokal

### 6. Jalankan Aplikasi

```bash
streamlit run app/app.py
```

Buka browser di `http://localhost:8501`

---

## ☁️ Deployment (Streamlit Community Cloud)

1. Pastikan `models/*.tflite` dan `models/class_names.txt` sudah di-push ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io) → login dengan akun GitHub
3. Klik **New app** → pilih repo `groudhotuljannah02-art/RempahLens`
4. Main file path: `app/app.py` → Branch: `main`
5. Klik **Deploy**

> **Peta Interaktif:** GeoJSON provinsi diunduh otomatis saat runtime dari GitHub CDN. Jika gagal, aplikasi otomatis fallback ke scatter marker koordinat.

---

## 🌶️ Detail Dataset

| Properti | Detail |
|---|---|
| Sumber | [Kaggle — Indonesian Spices Dataset](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset) |
| Total kelas | 31 (termasuk kelas negatif `bukan_rempah`) |
| Total gambar | ~6.510 gambar |
| Format | JPEG / PNG |
| Resolusi training | 224 × 224 piksel |
| Split | Train 70% · Validation 15% · Test 15% |
| Augmentasi | Flip, Rotation, Zoom, Contrast, Translation |

---

## 🛠️ Tech Stack

| Kategori | Library / Tool | Versi |
|---|---|---|
| Deep Learning | TensorFlow + Keras | 2.13+ |
| Inferensi | TensorFlow Lite | 2.13+ |
| Web Framework | Streamlit | 1.31+ |
| Visualisasi Data | Plotly, Matplotlib | — |
| Peta Interaktif | Plotly Choropleth + GeoJSON | — |
| Data Processing | NumPy, Pandas, Pillow | — |
| Training Environment | Google Colab (T4 GPU) | — |
| Deployment | Streamlit Community Cloud | — |
| Design | CSS3, SVG Inline Patterns | — |

---

## 📝 Catatan Teknis

**Mengapa menggunakan TFLite untuk inferensi?**
Model dikonversi ke format TFLite untuk mempercepat inferensi dan mengurangi konsumsi memori, sehingga cocok di-deploy di lingkungan cloud dengan resource terbatas (Streamlit Community Cloud).

**Mengapa MobileNetV2 lebih baik dari CNN Custom?**
MobileNetV2 yang sudah dilatih pada ImageNet (1,2 juta gambar, 1.000 kelas) sudah memiliki representasi fitur visual yang sangat kaya — edge, tekstur, bentuk. Fine-tuning hanya perlu menyesuaikan fitur halus untuk domain rempah. CNN Custom dilatih dari nol dengan data ~6.500 gambar saja, sehingga kapasitas representasinya terbatas dan rentan overfitting.

**Peta choropleth tidak muncul?**
Jalankan `python geo/download_geojson.py` untuk mengunduh GeoJSON secara manual, atau biarkan aplikasi mengunduhnya otomatis saat startup.

**Klasifikasi selalu menampilkan `bukan rempah`?**
Pastikan foto yang diupload: (1) fokus pada objek rempah, (2) background tidak terlalu ramai, (3) pencahayaan cukup. Model dilatih pada gambar close-up rempah isolasi — gambar masakan atau latar belakang kompleks akan diklasifikasi sebagai kelas negatif.

---

## 👩‍💻 Author

| | |
|---|---|
| **Nama** | Groudhotul Jannah |
| **NIM** | (isi sesuai data) |
| **Program Studi** | Informatika |
| **Universitas** | Universitas Muhammadiyah Malang |
| **Mata Kuliah** | Praktikum Machine Learning — UAP 2024/2025 |

---

## 📄 Lisensi

Proyek ini menggunakan **MIT License** — bebas digunakan untuk keperluan akademik dan non-komersial dengan menyertakan atribusi.

Aset gambar heritage dari Wikimedia Commons menggunakan lisensi **CC BY-SA 4.0** — lihat [ASSET_CREDITS.md](ASSET_CREDITS.md) untuk atribusi lengkap.

---

<p align="center">
  <i>"Rempah adalah identitas bangsa — teknologi adalah jembatannya."</i><br/>
  <b>RempahLens © 2025 — Universitas Muhammadiyah Malang</b>
</p>
