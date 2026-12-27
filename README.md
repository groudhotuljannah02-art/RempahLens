# 🌶️ RempahLens — Klasifikasi Citra Rempah-Rempah Indonesia dengan CNN dan MobileNetV2

<p align="center">
  <b>Identifikasi rempah-rempah Indonesia secara instan dari foto menggunakan kecerdasan buatan.</b><br/>
  Transfer Learning MobileNetV2 · CNN From Scratch · Ensiklopedia 31 Rempah · Peta Choropleth Interaktif
</p>

---

## 🛠️ Technologies Used

**Deep Learning**

![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13%2B-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-2.13%2B-D00000?style=flat-square&logo=keras&logoColor=white)
![TFLite](https://img.shields.io/badge/TFLite-Inferensi%20%3C1s-00C853?style=flat-square&logo=tensorflow&logoColor=white)

**Web Development**

![Streamlit](https://img.shields.io/badge/Streamlit-1.31%2B-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![CSS3](https://img.shields.io/badge/Custom_CSS-SVG_Patterns-1572B6?style=flat-square&logo=css3&logoColor=white)

**Data Processing & Evaluation**

![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-green?style=flat-square)
![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?style=flat-square&logo=kaggle&logoColor=white)

**Visualization**

![Plotly](https://img.shields.io/badge/Plotly-Interactive_Maps-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Training_Curves-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-Confusion_Matrix-4C72B0?style=flat-square)

**Development Environment**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google_Colab-T4_GPU-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Version_Control-181717?style=flat-square&logo=github&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📋 Daftar Isi

- [Ikhtisar](#-ikhtisar)
- [Dataset](#-dataset)
- [Pra-Pengolahan Data](#-pra-pengolahan-data)
- [Arsitektur Model](#️-arsitektur-model)
- [Perbandingan Performa](#-perbandingan-performa)
- [Kinerja Rinci Per Kelas](#-kinerja-rinci-per-kelas)
- [Analisis Kesalahan](#-analisis-kesalahan)
- [Perbandingan Model Komprehensif](#-perbandingan-model-komprehensif)
- [Fitur Utama](#-fitur-utama)
- [Panduan Instalasi](#-panduan-instalasi)
- [Penggunaan](#-penggunaan)
- [Demo Langsung](#-demo-langsung)
- [Struktur Proyek](#️-struktur-proyek)
- [Referensi](#-referensi)
- [Kontributor](#-kontributor)
- [Lisensi](#-lisensi)
- [Ucapan Terima Kasih](#-ucapan-terima-kasih)
- [Statistik Cepat](#-statistik-cepat)

---

## 🎯 Ikhtisar

**RempahLens** adalah aplikasi web yang dirancang untuk mengenali jenis rempah-rempah Indonesia dari gambar foto menggunakan pendekatan _deep learning_. Proyek ini membandingkan dua arsitektur jaringan saraf — CNN Custom yang dilatih dari nol dan MobileNetV2 dengan _transfer learning_ dari ImageNet — untuk mengklasifikasikan 31 kelas rempah secara akurat.

Rempah-rempah merupakan warisan budaya dan ekonomi bangsa Indonesia yang kaya. Dengan teknologi klasifikasi citra modern, pengguna dapat mengidentifikasi rempah secara instan hanya dari foto, sekaligus mengeksplorasi ensiklopedia digital, peta sebaran, resep masakan Nusantara, dan sejarah perdagangan rempah dunia.

### 🏛️ Konteks Akademik

- **Pengembang:** Ghina Roudhotul Jannah
- **NIM:** 202510370110029
- **Program Studi:** Teknik Informatika
- **Institusi:** Universitas Muhammadiyah Malang
- **Mata Kuliah:** Praktikum Machine Learning (UAP)
- **Jenis Proyek:** Ujian Akhir Praktikum (UAP)
- **Jenis Data:** Gambar (Image Classification)

### ✨ Sorotan Proyek

- Dua model deep learning: CNN Custom (from scratch) dan MobileNetV2 (transfer learning)
- Dataset 6.510 gambar rempah dari Kaggle, 31 kelas, split 70/15/15
- MobileNetV2 mencapai test accuracy **84%**, CNN Custom **60%**
- Inferensi menggunakan TFLite — ringan dan cepat (< 1 detik)
- Antarmuka Streamlit 6 halaman: klasifikasi, ensiklopedia, peta choropleth, kuliner, sejarah, beranda
- Design system bertema _digital museum heritage_ Nusantara dengan motif batik Kawung/Parang

---

## 📦 Dataset

### Informasi Dataset

| Atribut | Deskripsi |
|---|---|
| Dataset | Indonesian Spices Dataset |
| Sumber | [Kaggle — Indonesian Spices Dataset](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset) |
| Total Kelas | 31 (30 rempah + 1 kelas negatif `bukan_rempah`) |
| Total Gambar | ~6.510 gambar |
| Format | JPEG / PNG |
| Dimensi Input Model | 224 × 224 piksel |
| Distribusi Dataset | Seimbang per kelas |

### Distribusi Kelas

| Subset | Proporsi | Jumlah Gambar (est.) |
|---|---|---|
| Training | 70% | ~4.557 |
| Validation | 15% | ~977 |
| Testing | 15% | ~977 |
| **Total** | **100%** | **~6.510** |

### Visualisasi Split Data

```
Training    70% ████████████████████████████
Validation  15% ██████
Testing     15% ██████
```

### 31 Kelas Rempah

```
adas        andaliman     asam jawa     bawang bombai   bawang merah
bawang putih  biji ketumbar  bukan rempah  bunga lawang  cengkeh
daun jeruk  daun kemangi  daun ketumbar  daun salam    jahe
jinten      kapulaga      kayu manis    kayu secang   kemiri
kemukus     kencur        kluwek        kunyit        lada
lengkuas    pala          saffron       serai         vanili
wijen
```

---

## ⚙️ Pra-Pengolahan Data

Kedua model menggunakan manifest split dan urutan kelas yang sama untuk mendukung perbandingan yang dapat direproduksi.

```
Dataset Kaggle (~6.510 gambar)
        ↓
Eksplorasi Data (distribusi kelas, kualitas gambar)
        ↓
Stratified Data Splitting (70 / 15 / 15)
        ↓
RGB Conversion & Resizing (224 × 224)
        ↓
Normalisasi Spesifik Arsitektur
        ↓
Augmentasi (Training only) + Training / Validation / Testing
```

### Konfigurasi Pra-Pemrosesan

| Model | Pra-Pemrosesan Input | Augmentasi Training |
|---|---|---|
| CNN Custom | Normalisasi piksel ke [0, 1] | Flip, Rotasi, Zoom, Translasi, Kontras |
| MobileNetV2 | Normalisasi piksel ke [-1, 1] | Tidak diterapkan (frozen backbone) |

> Augmentasi hanya diterapkan pada CNN Custom saat training dari nol. MobileNetV2 menggunakan ekstraksi fitur beku tanpa augmentasi untuk efisiensi komputasi.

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

| Fase | Layer Dilatih | Learning Rate | Epoch Maks |
|---|---|---|---|
| Phase 1 — Head | Hanya Dense head (base frozen) | 1e-3 | 25 |
| Phase 2 — Fine-tune | Top-30 layer MobileNetV2 + head | 1e-5 | 10 |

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

**Training:** Adam lr=1e-3 · Epoch maks 40 · Callback: EarlyStopping(patience=8), ReduceLROnPlateau, ModelCheckpoint

---

## 📊 Perbandingan Performa

| Model | Val Accuracy | Test Accuracy | Inference Time | Ukuran TFLite |
|---|---|---|---|---|
| **MobileNetV2** | ~86% | **84%** | < 1 detik | ~9 MB |
| **CNN Custom** | ~43% | **60%** | < 1 detik | ~18 MB |

> **MobileNetV2 dipilih sebagai model utama** karena test accuracy 24 poin lebih tinggi. CNN Custom digunakan sebagai baseline perbandingan untuk memperlihatkan keunggulan transfer learning.

### 📉 Accuracy & Loss Curves

![Accuracy dan Loss](docs/accuracy_loss.png)

Dari grafik terlihat:
- **MobileNetV2** (merah/hijau): validation accuracy langsung tinggi dari epoch awal (~76%), konvergen stabil di sekitar 84–86%, validation loss turun konsisten mendekati 0
- **CNN Custom** (biru/oranye): training accuracy naik perlahan hingga ~58%, validation accuracy plateau di ~41%, gap antara training dan validation mengindikasikan overfitting ringan
- Drop tajam pada epoch ke-25 di MobileNetV2 adalah transisi dari Phase 1 (head training) ke Phase 2 (fine-tuning) dengan learning rate yang lebih kecil

---

## 🔍 Kinerja Rinci Per Kelas

Setiap kelas memiliki sampel seimbang pada split pengujian. Laporan klasifikasi mencakup presisi, recall, dan skor F1 per kelas.

**Observasi kunci dari confusion matrix:**

![Confusion Matrix](docs/confusion_matrix.png)

- **MobileNetV2** (kanan): diagonal dominan gelap, hanya beberapa sel off-diagonal yang terlihat — terutama pada `kemiri`, `kemukus`, `kencur`, dan `kunyit` yang memiliki kemiripan visual
- **CNN Custom** (kiri): diagonal lebih pudar, banyak sel off-diagonal terang — menunjukkan banyak prediksi yang meleset ke kelas lain
- Kelas yang paling sering tertukar pada CNN Custom: `lada` ↔ `biji ketumbar`, `saffron` ↔ kelas lain, `serai` ↔ `daun salam`
- MobileNetV2 jauh lebih sedikit membuat kesalahan antar kelas yang mirip secara visual

---

## ⚠️ Analisis Kesalahan

Jumlah gambar yang diklasifikasikan dengan benar maupun salah dihitung dari akurasi pengujian dan total gambar test set (~977 gambar).

| Model | Prediksi Benar (est.) | Prediksi Salah (est.) |
|---|---|---|
| MobileNetV2 | ~821 | ~156 |
| CNN Custom | ~586 | ~391 |

**MobileNetV2 — Pola Kesalahan Utama:**
- Rempah dengan bentuk bulat kecil sering tertukar: `kemiri` ↔ `kemukus`
- Rempah dengan warna kuning serupa: `kunyit` ↔ `kencur`
- Gambar dengan pencahayaan rendah atau latar belakang ramai lebih rentan salah klasifikasi

**CNN Custom — Pola Kesalahan Utama:**
- Kesalahan lebih menyebar ke banyak kelas, bukan terpusat pada kelas mirip
- Kelas negatif `bukan_rempah` kadang diprediksi sebagai rempah tertentu
- Performa turun signifikan pada kelas dengan fitur visual halus (`saffron`, `kayu secang`)

---

## 🏆 Perbandingan Model Komprehensif

### Kekuatan & Kelemahan

| Model | Kekuatan | Kelemahan | Rekomendasi Penggunaan |
|---|---|---|---|
| **MobileNetV2** | Accuracy tinggi (84%), konvergen cepat, pipeline training pendek | Bergantung pada bobot pretrained ImageNet | Model utama untuk inferensi akurat |
| **CNN Custom** | Tidak bergantung data eksternal, arsitektur transparan dan dapat dimodifikasi | Accuracy lebih rendah (60%), rentan overfitting dengan data terbatas | Baseline & eksperimen arsitektur |

### Pemilihan Model

- **Model utama:** MobileNetV2 — dipilih berdasarkan test accuracy tertinggi (84%)
- **Model pembanding:** CNN Custom — menunjukkan batas bawah performa tanpa transfer learning
- **Kesimpulan:** Transfer learning dari ImageNet memberikan peningkatan signifikan (+24 poin accuracy) untuk dataset rempah berukuran sedang (~6.500 gambar)

---

## ✨ Fitur Utama

Aplikasi Streamlit diorganisasikan dalam 6 halaman terintegrasi.

### 🏠 Beranda
- Ikhtisar tentang RempahLens dan tujuan proyeknya
- Statistik dataset, jumlah kelas, dan akurasi model
- Navigasi ke semua fitur utama

### 📸 Klasifikasi AI
- Upload foto JPEG/PNG rempah
- Pilih model: MobileNetV2 atau CNN Custom
- Tampilkan Top-5 prediksi dengan confidence bar
- Detail botani rempah dan masakan terkait

### 📖 Ensiklopedia Rempah
- Galeri 31 kelas rempah dengan foto asli dataset
- Nama ilmiah (Latin), deskripsi, khasiat, asal daerah
- Filter dan pencarian berdasarkan nama

### 🗺️ Peta Rempah Nusantara
- Choropleth interaktif (Plotly + GeoJSON 38 provinsi)
- Sebaran rempah per provinsi dengan marker koordinat
- Fallback ke scatter marker jika GeoJSON tidak tersedia

### 🍜 Kuliner Nusantara
- 54 masakan Indonesia dengan rempah utama
- Foto masakan, deskripsi, asal provinsi
- Dihubungkan ke kelas rempah di ensiklopedia

### 📜 Sejarah Rempah
- Timeline interaktif 2500 SM – 2009 M
- Jalur perdagangan rempah dunia
- Pengaruh kolonial dan era modern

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

### 4. Download Dataset

```bash
kaggle datasets download -d albertnathaniel12/indonesian-spices-dataset
unzip indonesian-spices-dataset.zip -d data/raw/
```

### 5. Training Model (Google Colab)

1. Upload `data/raw/` ke Google Drive → `MyDrive/RempahLens/dataset/`
2. Buka `notebooks/training.ipynb` di Google Colab
3. Runtime → Change runtime type → **T4 GPU**
4. Jalankan semua sel (Ctrl+F9)
5. Download `mobilenet.tflite`, `cnn_custom.tflite`, `class_names.txt`
6. Taruh di folder `models/`

### 6. Jalankan Aplikasi

```bash
streamlit run app/app.py
```

Buka browser di `http://localhost:8501`

---

## 💻 Penggunaan

### Menggunakan Aplikasi Web

1. Buka aplikasi dan klik **Klasifikasi** di navigasi atas
2. Pilih model yang diinginkan (MobileNetV2 adalah default — akurasi lebih tinggi)
3. Upload foto rempah dalam format JPG, JPEG, atau PNG
4. Klik **Klasifikasi** untuk menampilkan prediksi Top-5 beserta confidence
5. Jelajahi **Ensiklopedia** untuk detail botani, atau **Peta** untuk sebaran geografis

### Contoh Prediksi Python

```python
import numpy as np
import tensorflow as tf
from PIL import Image

# Load model TFLite
interpreter = tf.lite.Interpreter(model_path='models/mobilenet.tflite')
interpreter.allocate_tensors()

# Load nama kelas
with open('models/class_names.txt') as f:
    classes = [line.strip() for line in f.readlines()]

# Preprocessing gambar
image = Image.open('path/to/rempah.jpg').convert('RGB')
image = image.resize((224, 224))
image = np.array(image, dtype=np.float32) / 255.0
image = np.expand_dims(image, axis=0)

# Inferensi
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()
interpreter.set_tensor(input_details[0]['index'], image)
interpreter.invoke()
probabilities = interpreter.get_tensor(output_details[0]['index'])[0]

index = int(np.argmax(probabilities))
print(f'Prediksi: {classes[index]}')
print(f'Confidence: {probabilities[index]:.2%}')
```

---

## 🌐 Demo Langsung

### 🚀 Coba RempahLens Online

> **Demo publik akan tersedia setelah deployment ke Streamlit Community Cloud.**
>
> Langkah deploy:
> 1. Buka [share.streamlit.io](https://share.streamlit.io)
> 2. Login dengan akun GitHub
> 3. New app → repo `groudhotuljannah02-art/RempahLens` → `app/app.py`
> 4. Deploy

**Demo lokal:** setelah menjalankan Streamlit secara lokal → `http://localhost:8501`

Fitur yang dapat diuji:
- Upload foto rempah dan lihat prediksi AI real-time
- Eksplorasi ensiklopedia 31 rempah dengan foto asli dataset
- Peta choropleth sebaran rempah per provinsi Indonesia
- Timeline sejarah perdagangan rempah Nusantara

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
├── docs/
│   ├── confusion_matrix.png
│   ├── accuracy_loss.png
│   └── UI_AUDIT.md
├── tools/
│   └── fetch_heritage_assets.py
├── ASSET_CREDITS.md
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📚 Referensi

### Dataset
- Nathaniel, A. (2023). *Indonesian Spices Dataset*. Kaggle. [Halaman Dataset](https://www.kaggle.com/datasets/albertnathaniel12/indonesian-spices-dataset)

### Arsitektur Model
- Sandler, M., Howard, A., Zhu, M., Zhmoginov, A., & Chen, L.-C. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks*. CVPR. [Paper](https://arxiv.org/abs/1801.04381)
- LeCun, Y., Bengio, Y., & Hinton, G. (2015). *Deep learning*. Nature, 521(7553), 436–444.

### Alat dan Framework
- [Dokumentasi TensorFlow](https://www.tensorflow.org/api_docs)
- [Dokumentasi Streamlit](https://docs.streamlit.io)
- [Plotly Python Graphing Library](https://plotly.com/python/)

---

## 👩‍💻 Kontributor

### Pengembang Proyek

**Ghina Roudhotul Jannah** — Mahasiswa Teknik Informatika & Pengembang Aplikasi

- **NIM:** 202510370110029
- **Program Studi:** Teknik Informatika
- **Institusi:** Universitas Muhammadiyah Malang
- **Mata Kuliah:** Praktikum Machine Learning (UAP)
- **GitHub:** [@groudhotuljannah02-art](https://github.com/groudhotuljannah02-art)

Tanggung jawab proyek meliputi pengumpulan dan pra-pemrosesan dataset, training dan evaluasi dua model deep learning, pengembangan aplikasi Streamlit 6 halaman, serta dokumentasi proyek.

---

## 📄 Lisensi

Kode sumber RempahLens dilisensikan di bawah **MIT License**. Lihat file [LICENSE](LICENSE) untuk detailnya.

Dataset dari Kaggle tunduk pada lisensi yang ditetapkan oleh pemilik dataset di halaman Kaggle masing-masing.

Aset gambar heritage dari Wikimedia Commons menggunakan lisensi **CC BY-SA 4.0** — lihat [ASSET_CREDITS.md](ASSET_CREDITS.md) untuk atribusi lengkap.

---

## 🙏 Ucapan Terima Kasih

- Penerbit dataset di Kaggle atas dataset rempah yang digunakan
- Google atas infrastruktur Google Colab (T4 GPU) untuk training model
- TensorFlow dan Keras atas framework deep learning dan arsitektur pretrained
- Streamlit atas framework aplikasi web yang mudah digunakan
- Wikimedia Commons atas aset gambar heritage Nusantara berlisensi terbuka
- Mata Kuliah Praktikum Machine Learning — Universitas Muhammadiyah Malang

---

## 📈 Statistik Cepat

| Metrik | Nilai |
|---|---|
| Test Accuracy Terbaik | 84% (MobileNetV2) |
| Test Accuracy CNN Custom | 60% |
| Jumlah Model | 2 |
| Kelas Rempah | 31 |
| Total Gambar Dataset | ~6.510 |
| Halaman Aplikasi | 6 |
| Masakan Nusantara | 54 |
| Inferensi TFLite | < 1 detik |

---

<p align="center">
  Dibuat untuk <b>UAP Praktikum Machine Learning — Universitas Muhammadiyah Malang</b><br/>
  <i>"Rempah adalah identitas bangsa — teknologi adalah jembatannya."</i><br/><br/>
  <b>RempahLens © 2025 — Ghina Roudhotul Jannah</b>
</p>
