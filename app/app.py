"""
app.py  –  RempahLens: Streamlit AI Web App
Klasifikasi rempah-rempah Indonesia dengan CNN Custom & MobileNetV2.
Jalankan: streamlit run app/app.py
"""
import os, sys
import numpy as np
import streamlit as st
from PIL import Image
import tensorflow as tf

sys.path.insert(0, os.path.dirname(__file__))
from ui_components import (
    inject_global_css, render_header, render_particles,
    render_indonesia_map, render_spice_flipcard, render_spice_detail_panel,
    render_dish_grid, render_history_timeline, render_stats_row,
)
from spice_data import SPICE_DATA, INDONESIAN_DISHES

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")
IMG_SIZE  = (224, 224)
CONF_MIN  = 0.55

def load_class_names():
    path = os.path.join(MODEL_DIR, "class_names.txt")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return [l.strip() for l in f if l.strip()]
    return list(SPICE_DATA.keys())

CLASS_NAMES = load_class_names()

@st.cache_resource(show_spinner=False)
def load_models():
    models = {}
    for name in ["mobilenet", "cnn_custom"]:
        p_tfl   = os.path.join(MODEL_DIR, f"{name}.tflite")
        p_keras = os.path.join(MODEL_DIR, f"{name}_best.keras")
        if os.path.exists(p_tfl):
            interp = tf.lite.Interpreter(model_path=p_tfl)
            interp.allocate_tensors()
            models[name] = ("tflite", interp)
        elif os.path.exists(p_keras):
            models[name] = ("keras", tf.keras.models.load_model(p_keras))
    return models

def preprocess(img, model_name):
    img = img.convert("RGB").resize(IMG_SIZE)
    arr = np.array(img, dtype=np.float32)
    if model_name == "mobilenet":
        arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    else:
        # CNN Custom: normalisasi sederhana /255
        arr = arr / 255.0
    return np.expand_dims(arr, 0)

def predict(img, model_tuple, model_name):
    kind, model = model_tuple
    arr = preprocess(img, model_name)
    if kind == "tflite":
        inp = model.get_input_details(); out = model.get_output_details()
        model.set_tensor(inp[0]["index"], arr); model.invoke()
        probs = model.get_tensor(out[0]["index"])[0]
    else:
        probs = model.predict(arr, verbose=0)[0]
    idx = int(np.argmax(probs))
    return CLASS_NAMES[idx], float(probs[idx]), probs

# ── Halaman Beranda ──────────────────────────────────────────
def page_home():
    render_stats_row()
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card" style="text-align:center;padding:2rem"><p style="font-size:1.1rem;color:#e0d3bc;line-height:1.8;max-width:680px;margin:0 auto">Indonesia adalah <b style="color:#ff8c42">surga rempah dunia</b> — ribuan tahun bangsa Eropa berlayar ribuan mil hanya untuk mendapatkannya. Hari ini, teknologi AI membantu kita mengenali dan memahami warisan rempah Nusantara yang tak ternilai.</p><p style="color:#9c8464;font-size:.85rem;margin-top:1rem">Upload foto rempah → AI mengenalinya dalam &lt; 1 detik</p></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🗺️ Peta Sebaran Rempah Nusantara")
    render_indonesia_map()
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🌶️ Rempah Unggulan")
    featured = ["Cengkeh","Pala","Kunyit","Jahe","Lada Hitam","Kapulaga"]
    cols = st.columns(3)
    for i, name in enumerate(featured):
        info = SPICE_DATA.get(name, {})
        with cols[i % 3]:
            st.markdown(f'<div class="glass-card" style="text-align:center;padding:1rem;margin-bottom:.8rem"><div style="font-size:2.5rem;margin-bottom:.3rem">{info.get("emoji","🌿")}</div><div style="font-weight:700;color:#ffd9a0">{name}</div><div style="font-size:.75rem;color:#c9a36a;font-style:italic">{info.get("nama_latin","")}</div><div style="font-size:.78rem;color:#9c8464;margin-top:.3rem">{info.get("aroma","")}</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    render_history_timeline()

# ── Halaman Scan ─────────────────────────────────────────────
def page_scan():
    st.markdown("## 🔍 Scan & Identifikasi Rempah")
    st.markdown('<p style="color:#c9a36a;">Upload foto rempah-rempah, AI akan mengenali jenis, asal daerah, manfaat, dan masakan terkaitnya.</p>', unsafe_allow_html=True)
    models = load_models()
    if not models:
        st.warning("⚠️ **Model belum tersedia.** Jalankan dahulu `notebooks/training.ipynb` untuk melatih dan mengonversi model ke TFLite.")
        return
    col_up, col_res = st.columns([1,1], gap="large")
    with col_up:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        uploaded = st.file_uploader("Pilih foto rempah (JPG/PNG/WEBP)", type=["jpg","jpeg","png","webp"])
        model_choice = st.radio("Pilih Model AI", list(models.keys()),
            format_func=lambda x: "🤖 MobileNetV2 (transfer learning)" if x=="mobilenet" else "🧠 CNN Custom (from scratch)",
            horizontal=True)
        st.markdown("</div>", unsafe_allow_html=True)
        if uploaded:
            img = Image.open(uploaded)
            st.image(img, caption="Gambar yang diupload", use_container_width=True)
    with col_res:
        if not uploaded:
            st.markdown('<div class="glass-card" style="text-align:center;padding:3rem"><p style="font-size:3.5rem">📸</p><p style="color:#9c8464">Upload foto rempah di sebelah kiri</p></div>', unsafe_allow_html=True)
            return
        with st.spinner("🔬 Menganalisis…"):
            label, conf, probs = predict(img, models[model_choice], model_choice)
        if conf < CONF_MIN:
            st.error(f"🤔 Kepercayaan rendah ({conf:.1%}). Coba foto yang lebih jelas."); return
        info = SPICE_DATA.get(label)
        if not info:
            st.info(f"Terdeteksi: **{label}** ({conf:.1%}) — data detail belum tersedia."); return
        st.markdown(f'<div class="glass-card" style="margin-bottom:1rem"><div style="display:flex;align-items:center;gap:1rem"><div style="font-size:3.5rem">{info["emoji"]}</div><div><h2 style="margin:0;font-family:\'Playfair Display\',serif">{label}</h2><p style="color:#c9a36a;margin:0;font-size:.85rem;font-style:italic">{info["nama_latin"]}</p></div></div><div style="margin-top:1rem;padding:.6rem 1rem;background:rgba(255,140,66,.18);border-radius:10px"><span style="color:#ff8c42;font-weight:700">Kepercayaan:</span><span style="color:#ffd9a0;font-size:1.1rem;margin-left:.5rem">{conf:.1%}</span></div><p style="color:#e0d3bc;line-height:1.65;margin-top:.8rem;font-size:.9rem">{info["deskripsi"]}</p></div>', unsafe_allow_html=True)
        st.markdown("#### 📊 Top-5 Probabilitas")
        top5 = np.argsort(probs)[-5:][::-1]
        for i in top5:
            nm = CLASS_NAMES[i]; p = float(probs[i])
            clr = "#ff8c42" if nm == label else "#6b4a28"
            st.markdown(f'<div style="margin:.18rem 0;display:flex;align-items:center;gap:.5rem"><span style="width:130px;font-size:.82rem;color:#e0d3bc;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{nm}</span><div style="flex:1;background:rgba(255,255,255,.07);border-radius:6px;height:10px"><div style="width:{p*100:.0f}%;background:{clr};height:10px;border-radius:6px"></div></div><span style="font-size:.8rem;color:#c9a36a;width:40px;text-align:right">{p:.1%}</span></div>', unsafe_allow_html=True)
    st.markdown("### 🗺️ Peta Daerah Penghasil")
    render_indonesia_map(highlight_spice=label)
    col_m, col_k = st.columns(2, gap="medium")
    with col_m:
        st.markdown("#### 💊 Manfaat Kesehatan")
        for m in info["manfaat"]:
            st.markdown(f'<div class="benefit-bar">✅ {m}</div>', unsafe_allow_html=True)
    with col_k:
        st.markdown("#### 🧪 Kandungan Utama")
        st.markdown(f'<div class="glass-card" style="padding:1rem"><p style="color:#80d8c8;font-size:.88rem;line-height:1.7">{info.get("kandungan_utama","—")}</p><p style="color:#c9a36a;font-size:.8rem;margin-top:.8rem">💡 {info.get("fun_fact","")}</p></div>', unsafe_allow_html=True)
    st.markdown("### 🍽️ Masakan yang Menggunakan Rempah Ini")
    render_dish_grid(filter_spice=label)

# ── Halaman Ensiklopedia ──────────────────────────────────────
def page_encyclopedia():
    st.markdown("## 📖 Ensiklopedia Rempah Nusantara")
    all_cats = sorted(set(v.get("kategori","") for v in SPICE_DATA.values()))
    sel_cat  = st.selectbox("Filter Kategori", ["Semua"] + all_cats)
    names    = [n for n,v in SPICE_DATA.items() if sel_cat=="Semua" or v.get("kategori")==sel_cat]
    selected = st.selectbox("Pilih Rempah", names)
    info     = SPICE_DATA[selected]
    st.markdown("<br>", unsafe_allow_html=True)
    col_card, col_detail = st.columns([1,1], gap="large")
    with col_card: render_spice_flipcard(selected, info)
    with col_detail: render_spice_detail_panel(selected, info)
    st.markdown("### 🗺️ Peta Daerah Penghasil")
    render_indonesia_map(highlight_spice=selected)
    st.markdown("### 🍽️ Masakan yang Menggunakan Rempah Ini")
    render_dish_grid(filter_spice=selected)

# ── Halaman Masakan ───────────────────────────────────────────
def page_dishes():
    st.markdown("## 🍽️ Masakan Nusantara & Rempahnya")
    st.markdown('<p style="color:#c9a36a;">16 masakan ikonik Indonesia dan rempah-rempah yang membentuk cita rasanya.</p>', unsafe_allow_html=True)
    sel_diff = st.radio("Filter Tingkat Kesulitan", ["Semua","Mudah","Sedang","Tinggi"], horizontal=True)
    if sel_diff == "Semua":
        render_dish_grid()
    else:
        items = []
        from ui_components import _DIFF_COLOR
        for n, d in INDONESIAN_DISHES.items():
            if d.get("tingkat_kesulitan") != sel_diff: continue
            dclr = _DIFF_COLOR.get(sel_diff,"#aaa")
            items.append(f'<div class="dish-card"><div class="dish-emoji">{d["emoji"]}</div><div class="dish-name">{n}</div><div class="dish-region">📍 {d["asal"]}</div><div class="dish-time">⏱ {d.get("waktu_masak","—")} &nbsp;|&nbsp;<span style="color:{dclr}">●</span> {sel_diff}</div><div class="dish-desc">{d["deskripsi"][:115]}…</div><div class="dish-spices">🌿 {", ".join(d["rempah_utama"][:5])}…</div></div>')
        st.markdown(f'<div class="dish-grid">{"".join(items)}</div>', unsafe_allow_html=True)

# ── Halaman Sejarah ───────────────────────────────────────────
def page_history():
    st.markdown("## 📜 Sejarah Rempah Nusantara")
    st.markdown('<p style="color:#c9a36a;">Dari surga rempah yang diperebutkan kerajaan-kerajaan Eropa, hingga warisan kuliner dunia yang diakui.</p>', unsafe_allow_html=True)
    render_history_timeline()

# ── Halaman Tentang Model ─────────────────────────────────────
def page_about():
    st.markdown("## 🤖 Tentang Model AI RempahLens")
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown('<div class="glass-card"><h3 style="color:#ff8c42">🧠 CNN Custom</h3><ul style="color:#e8dcc7;line-height:2;font-size:.88rem"><li>Arsitektur dibangun dari nol (from scratch)</li><li>Conv2D + MaxPool + BatchNorm + Dropout</li><li>5 blok konvolusi bertingkat</li><li>Tanpa pretrained weights</li><li>Dilatih penuh pada dataset rempah</li></ul></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="glass-card"><h3 style="color:#ff8c42">🤖 MobileNetV2</h3><ul style="color:#e8dcc7;line-height:2;font-size:.88rem"><li>Arsitektur ringan & cepat (3.4M params)</li><li>Inverted Residual Blocks</li><li>Pretrained ImageNet (Transfer Learning)</li><li>Ideal untuk inferensi real-time</li><li>Sandler et al., CVPR 2018</li></ul></div>', unsafe_allow_html=True)
    st.markdown("### 🏗️ Arsitektur Training")
    st.code("Input (224x224x3)\n  ↓ Augmentation (Flip, Rotation, Zoom, Contrast)\n  ↓ Rescaling (÷255)\n  ↓ Base Model (frozen) ← ImageNet weights\n  ↓ GlobalAveragePooling2D\n  ↓ BatchNorm → Dropout(0.4)\n  ↓ Dense(256, ReLU) → BatchNorm → Dropout(0.3)\n  ↓ Dense(N_classes, Softmax)\n\nPhase 1 (25 ep): Adam lr=1e-3, base frozen\nPhase 2 (10 ep): Adam lr=1e-5, top-30 layers unfreeze\nOutput: .tflite (fast) + .keras (full)", language="text")

# ── Main ──────────────────────────────────────────────────────
def main():
    st.set_page_config(page_title="RempahLens 🌶️", page_icon="🌶️", layout="wide", initial_sidebar_state="expanded")
    inject_global_css(); render_particles(); render_header()
    with st.sidebar:
        st.markdown('<div style="text-align:center;padding:.6rem 0 1.4rem"><div style="font-size:3.2rem">🌶️</div><p style="color:#ffd9a0;font-weight:700;font-size:1.1rem;margin:.3rem 0">RempahLens</p><p style="color:#9c8464;font-size:.77rem">AI · Rempah · Nusantara</p></div>', unsafe_allow_html=True)
        page = st.radio("nav", ["🏠 Beranda","🔍 Scan Rempah","📖 Ensiklopedia","🍽️ Masakan Nusantara","📜 Sejarah Rempah","🤖 Tentang Model"], label_visibility="hidden")
        st.markdown('<p style="color:#5a3f20;font-size:.72rem;text-align:center;line-height:1.6">RempahLens · UAP Machine Learning<br>Universitas Muhammadiyah Malang<br>Januari 2026</p>', unsafe_allow_html=True)
    dispatch = {
        "🏠 Beranda": page_home, "🔍 Scan Rempah": page_scan,
        "📖 Ensiklopedia": page_encyclopedia, "🍽️ Masakan Nusantara": page_dishes,
        "📜 Sejarah Rempah": page_history, "🤖 Tentang Model": page_about,
    }
    dispatch.get(page, page_home)()

if __name__ == "__main__":
    main()
