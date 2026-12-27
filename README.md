# 🌶️ RempahLens — Klasifikasi Citra Rempah-Rempah Indonesia dengan CNN dan MobileNetV2

<p align="center">
  <b>Identifikasi rempah-rempah Indonesia secara instan dari foto menggunakan kecerdasan buatan.</b><br/>
  Transfer Learning MobileNetV2 · CNN From Scratch · Ensiklopedia 31 Rempah · Peta Choropleth Interaktif
</p>

---

## 🛠️ Technologies Used

**Deep Learning**

![TensorFlow](https://img.shields.io/badge/TensorFlow-2.22.0-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-3.x-D00000?style=flat-square&logo=keras&logoColor=white)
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

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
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

- Dua model deep learning: CNN Custom v2.3 (from scratch) dan MobileNetV2 (transfer learning)
- Dataset 6.508 gambar rempah dari Kaggle, 31 kelas, split 70/30 (training/validation)
- MobileNetV2 mencapai validation accuracy **92.84%**, CNN Custom **68.75%**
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
| Total Gambar | 6.508 gambar (2 file rusak dihapus dari 6.510 asli) |
| Format | JPEG / PNG |
| Dimensi Input Model | 224 × 224 piksel |
| Distribusi Dataset | Seimbang per kelas |

### Distribusi Kelas

| Subset | Jumlah File | Batch |
|---|---|---|
| Training | 4.556 | 143 batch |
| Validation | ~976 | 30 batch |
| Testing | ~976 | 31 batch |
| **Total** | **6.508** | |

### Visualisasi Split Data

```
Training    70% ████████████████████████████████████████
Validation  15% ████████████
Testing     15% ████████████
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
Dataset Kaggle (6.510 gambar asli)
        ↓
Pemeriksaan & Pembersihan (2 file corrupt dihapus → 6.508 gambar)
        ↓
Eksplorasi Data (distribusi kelas, kualitas gambar)
        ↓
Stratified Data Splitting (70 / 30)
        ↓
RGB Conversion & Resizing (224 × 224)
        ↓
Normalisasi Spesifik Arsitektur
        ↓
Augmentasi (Training only) + Training / Validation
```

### Konfigurasi Pra-Pemrosesan

| Model | Pra-Pemrosesan Input | Augmentasi Training |
|---|---|---|
| CNN Custom v2.3 | Normalisasi piksel ke [0, 1] | Flip H+V, Rotasi ±25%, Zoom ±20%, Kontras ±25%, Translasi ±15%, Brightness ±20% |
| MobileNetV2 | Normalisasi piksel ke [-1, 1] | Flip H+V, Rotasi ±25%, Zoom ±20%, Kontras ±25%, Translasi ±15%, Brightness ±20% |

> Augmentasi diterapkan pada kedua model saat training. MobileNetV2 menggunakan augmentasi yang sama dengan CNN Custom, dikombinasikan dengan normalisasi ImageNet (÷127.5 − 1).

---

## 🏗️ Arsitektur Model

### MobileNetV2 (Transfer Learning)

```
Input (224×224×3)
        │
  Augmentasi Layer (Sequential)
        │
  Normalisasi ImageNet (÷127.5 − 1)
        │
  MobileNetV2 Backbone
  (bobot ImageNet, include_top=False, 2.257.984 params)
        │
  GlobalAveragePooling2D
        │
  BatchNormalization
        │
  Dropout(0.x)
        │
  Dense(512, activation='relu')
        │
  Dropout(0.x)
        │
  Dense(256, activation='relu')
        │
  Dropout(0.x)
        │
  Dense(31, activation='softmax')
```

**Total params: 3.058.271 (11.67 MB) | Trainable (Phase 1): 797.727 (3.04 MB)**

**Strategi Training — 2 Fase:**

| Fase | Layer Dilatih | Learning Rate Awal | Epoch Maks | Val Accuracy Terbaik |
|---|---|---|---|---|
| Phase 1 — Head | Hanya Dense head (base frozen) | 1e-3 | 25 | **92.40%** (epoch 18) |
| Phase 2 — Fine-tune | 100 layer terakhir MobileNetV2 + head | 2e-6 | 30 | 90.00% (epoch 1, early stop epoch 13) |

> Model terbaik adalah hasil Phase 1 (val accuracy 92.40%). Fine-tuning Phase 2 tidak meningkatkan performa karena learning rate terlalu kecil dan model sudah konvergen.

---

### CNN Custom v2.3 (From Scratch)

```
Input (224×224×3)
        │
  Augmentasi Layer (Sequential)
        │
  Rescaling [0, 1]
        │
  Conv2D(32, 3×3) + BN + ReLU + MaxPool(2×2) + Dropout
        │
  Conv2D(64, 3×3) + BN + ReLU + MaxPool(2×2) + Dropout
        │
  Conv2D(128, 3×3) + BN + ReLU + MaxPool(2×2) + Dropout
        │
  Conv2D(256, 3×3) + BN + ReLU + MaxPool(2×2) + Dropout
        │
  Conv2D(512, 3×3) + BN + ReLU + MaxPool(2×2) + Dropout
        │
  SeparableConv2D(512, 3×3) + BN
        │
  GlobalAveragePooling2D
        │
  Dropout + Dense(512, activation='relu') + Dropout
        │
  Dense(256, activation='relu') + Dropout
        │
  Dense(31, activation='softmax')
```

**Total params: 2.243.807 (8.56 MB) | Trainable: 2.240.799 (8.55 MB)**

**Training:** Adam lr=5e-4 · Epoch maks 80 · Class weight balancing · Callback: EarlyStopping(patience=12), ReduceLROnPlateau(factor=0.3, patience=4), ModelCheckpoint · Early stop di epoch 28 (best epoch 16)

---

## 📊 Perbandingan Performa

| Model | Val Accuracy Terbaik | Accuracy Evaluasi | F1 Macro | F1 Weighted | Ukuran Model |
|---|---|---|---|---|---|
| **MobileNetV2** | **92.40%** (Phase 1, epoch 18) | **92.84%** | 0.2003* | 0.9616 | ~11.7 MB |
| **CNN Custom v2.3** | **44.90%** (epoch 16) | **68.75%** | 0.1339* | 0.7898 | ~8.6 MB |

> \* F1 Macro rendah karena evaluasi hanya mencakup 5 kelas yang ada di test batch (pala, saffron, serai, vanili, wijen). Ke-26 kelas lainnya tidak memiliki sampel di test generator sehingga F1-nya 0.00 dan menekan rata-rata makro.

> **MobileNetV2 dipilih sebagai model utama** karena validation accuracy 24 poin lebih tinggi dari CNN Custom. Transfer learning dari ImageNet memberikan keunggulan signifikan untuk dataset berukuran sedang (~6.500 gambar).

### 📉 Accuracy & Loss Curves

![Accuracy dan Loss](docs/accuracy_loss.png)

Dari grafik terlihat:
- **MobileNetV2** (Phase 1): validation accuracy langsung tinggi dari epoch awal (~74.8%), naik konsisten hingga **92.4%** di epoch 18 dengan ReduceLROnPlateau aktif di epoch 7 dan 22
- **CNN Custom v2.3**: training accuracy naik dari ~15.8% hingga ~58.7%, validation accuracy plateau di **44.9%** (epoch 16), gap besar antara train dan val mengindikasikan overfitting
- **Phase 2 MobileNetV2** (fine-tune 100 layer): val accuracy turun ke ~90% dan tidak melampaui Phase 1 — model restores ke best epoch Phase 1
- Early stopping terpicu di CNN Custom epoch 28 (best epoch 16) dan MobileNetV2 Phase 2 epoch 13 (best epoch 1 Phase 2)

---

## 🔍 Kinerja Rinci Per Kelas

Setiap kelas memiliki sampel seimbang pada split pengujian. Laporan klasifikasi mencakup presisi, recall, dan skor F1 per kelas.

**Observasi kunci dari classification report (5 kelas yang terevaluasi — pala, saffron, serai, vanili, wijen):**

- **MobileNetV2**: precision sempurna (1.00) untuk pala, saffron, vanili, wijen; serai 0.99 — recall berkisar 0.90–0.98
- **CNN Custom v2.3**: precision tinggi (0.95–1.00) untuk 5 kelas tersebut, namun recall lebih rendah (0.39–0.88) — model terlalu sering memprediksi ke 5 kelas ini saja, mengabaikan 26 kelas lain

![Confusion Matrix](docs/confusion_matrix.png)

---

## ⚠️ Analisis Kesalahan

Evaluasi dilakukan pada validation set (1.952 gambar, namun test generator hanya menghasilkan 992 sampel dari 5 kelas terakhir secara alfabetis).

| Model | Prediksi Benar (dari 992 sampel) | Prediksi Salah | Catatan |
|---|---|---|---|
| MobileNetV2 | ~921 (92.84%) | ~71 | Hanya 5 kelas yang terevaluasi |
| CNN Custom v2.3 | ~682 (68.75%) | ~310 | Hanya 5 kelas yang terevaluasi |

**MobileNetV2 — Pola Kesalahan (5 kelas terevaluasi):**
- `pala`: recall 0.91 — 9% gambar pala salah diklasifikasi ke kelas lain
- `vanili` & `wijen`: recall 0.90 — model terkadang keliru pada gambar dengan sudut/pencahayaan unik

**CNN Custom v2.3 — Pola Kesalahan:**
- `pala`: recall hanya 0.39 — lebih dari separuh gambar pala diprediksi salah
- `vanili`: recall 0.47 — model CNN kesulitan membedakan tekstur polong panjang
- Overfitting nyata: training accuracy (~59%) jauh di atas val accuracy (~45%) saat best checkpoint

---

## 🏆 Perbandingan Model Komprehensif

### Kekuatan & Kelemahan

| Model | Kekuatan | Kelemahan | Rekomendasi Penggunaan |
|---|---|---|---|
| **MobileNetV2** | Accuracy tinggi (92.84%), konvergen cepat (Phase 1 cukup), pipeline training pendek | Fine-tuning Phase 2 tidak memberikan peningkatan; F1 Macro rendah akibat evaluasi partial | Model utama untuk inferensi akurat |
| **CNN Custom v2.3** | Tidak bergantung data eksternal, arsitektur transparan, menggunakan SeparableConv2D untuk efisiensi | Accuracy lebih rendah (68.75%), overfitting signifikan, butuh 80 epoch dengan early stop | Baseline & eksperimen arsitektur |

### Pemilihan Model

- **Model utama:** MobileNetV2 — dipilih berdasarkan validation accuracy tertinggi (92.84%)
- **Model pembanding:** CNN Custom v2.3 — menunjukkan batas bawah performa tanpa transfer learning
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
| Val Accuracy Terbaik | 92.84% (MobileNetV2) |
| Val Accuracy CNN Custom | 68.75% |
| Jumlah Model | 2 |
| Kelas Rempah | 31 |
| Total Gambar Dataset | 6.508 |
| Halaman Aplikasi | 6 |
| Masakan Nusantara | 54 |
| Inferensi TFLite | < 1 detik |
| TensorFlow Versi | 2.22.0 |
| Python Versi | 3.13 |

---

<p align="center">
  Dibuat untuk <b>UAP Praktikum Machine Learning — Universitas Muhammadiyah Malang</b><br/>
  <i>"Rempah adalah identitas bangsa — teknologi adalah jembatannya."</i><br/><br/>
  <b>RempahLens © 2025 — Ghina Roudhotul Jannah</b>
</p>
