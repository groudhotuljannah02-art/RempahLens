"""
classify.py — Halaman Klasifikasi AI RempahLens v2.2
Upload gambar → pilih model → TFLite inference → 1 nama rempah besar + detail.

Tampilan:
- Hanya 1 nama rempah (atau "Bukan Rempah") yang muncul besar setelah scan
- Bar chart Top-5 sebagai pendukung di bawahnya
- Default model: MobileNetV2
"""

import streamlit as st
from PIL import Image
from data.spices import SPICES, get_sample_image

MODEL_LABELS = {
    "mobilenet":  "MobileNetV2 — Transfer Learning  ·  92.84% akurasi",
    "cnn_custom": "CNN Custom from Scratch  ·  68.75% akurasi",
}

MODEL_DESC = {
    "mobilenet": (
        "Dilatih ulang dari bobot ImageNet. Cocok untuk penggunaan produksi "
        "dengan akurasi tertinggi."
    ),
    "cnn_custom": (
        "Arsitektur 5-blok Conv2D dibangun dari nol. Lebih ringan, "
        "ideal sebagai perbandingan metode."
    ),
}

# Kelas rempah terbaik yang ditampilkan sebagai hasil final
# Jika "bukan rempah" menang tapi ada rempah ≥ 8% → tampilkan rempah itu
SPICE_RESCUE = 0.05


def _pick_result(results: list[dict]) -> tuple[str, float, bool]:
    """
    Pilih 1 kelas terbaik untuk ditampilkan.
    Return: (class_key, confidence, is_rescued)
      is_rescued=True  → "bukan rempah" menang tapi kita rescue ke rempah kandidat
      is_rescued=False → prediksi langsung
    """
    if not results:
        return "bukan rempah", 0.0, False

    top = results[0]

    if top["class"] != "bukan rempah":
        return top["class"], top["confidence"], False

    # "bukan rempah" menang — cari kandidat rempah signifikan
    for r in results[1:]:
        if r["class"] != "bukan rempah" and r["confidence"] >= SPICE_RESCUE:
            return r["class"], r["confidence"], True

    return "bukan rempah", top["confidence"], False


def render():
    st.markdown("""
<div class="rl-clf-header">
  <div class="rl-section-label">Kecerdasan Buatan</div>
  <div class="rl-section-title">Klasifikasi Rempah dengan AI</div>
  <p style="color:rgba(237,226,207,.6);font-size:.93rem;max-width:560px;line-height:1.7;margin-top:.4rem;">
    Unggah foto rempah, pilih model, dan biarkan AI mengidentifikasi
    jenisnya dari 31 kelas rempah Nusantara.
  </p>
</div>
""", unsafe_allow_html=True)

    # --- CEK MODEL ---
    try:
        from ml.infer import available_models
        avail = available_models()
    except Exception as e:
        st.error(f"⚠️ Gagal memuat modul inferensi: {e}")
        return

    if not avail:
        st.markdown("""
<div class="rl-card" style="border-color:rgba(243,156,18,.3);max-width:620px;">
  <p style="color:#E8A020;font-weight:700;margin:0 0 .5rem;">⚠️ Model Belum Tersedia</p>
  <p style="color:#BBA88A;font-size:.88rem;line-height:1.65;margin:0;">
    Letakkan file berikut ke folder <code>models/</code> lalu restart aplikasi:<br>
    <code>mobilenet.tflite</code> · <code>cnn_custom.tflite</code> · <code>class_names.txt</code>
  </p>
</div>
""", unsafe_allow_html=True)
        return

    # --- UPLOAD + PILIH MODEL ---
    col_up, col_opt = st.columns([1, 1], gap="large")

    with col_up:
        st.markdown("""
<div class="rl-clf-panel-label">
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#C5A46D" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:.4rem;"><rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>
  Unggah Gambar Rempah
</div>""", unsafe_allow_html=True)
        uploaded = st.file_uploader(
            "Format: JPG / JPEG / PNG",
            type=["jpg", "jpeg", "png"],
            key="clf_upload",
        )
        if uploaded:
            img = Image.open(uploaded).convert("RGB")
            st.image(img, caption="Gambar yang diunggah", use_container_width=True)

    with col_opt:
        st.markdown("""
<div class="rl-clf-panel-label">
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#C5A46D" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:.4rem;"><circle cx="12" cy="12" r="3"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M4.93 4.93a10 10 0 0 0 0 14.14"/></svg>
  Pilih Model AI
</div>""", unsafe_allow_html=True)

        # Default ke mobilenet (lebih akurat)
        default_idx = avail.index("mobilenet") if "mobilenet" in avail else 0
        model_choice = st.radio(
            "Model",
            options=avail,
            index=default_idx,
            format_func=lambda k: MODEL_LABELS.get(k, k),
            key="clf_model",
        )
        desc = MODEL_DESC.get(model_choice or avail[default_idx], "")
        st.markdown(f"""
<div class="rl-card" style="margin-top:.8rem;padding:1rem 1.2rem;">
  <p style="font-size:.84rem;color:#BBA88A;line-height:1.65;margin:0;">{desc}</p>
</div>
""", unsafe_allow_html=True)

        st.markdown("<div style='height:.8rem'></div>", unsafe_allow_html=True)
        run_btn = st.button(
            "🚀 Klasifikasi Sekarang",
            key="clf_run",
            disabled=not uploaded,
            use_container_width=True,
        )

    # --- INFERENSI ---
    if uploaded and run_btn:
        with st.spinner("Memproses gambar dengan model AI…"):
            try:
                from ml.infer import predict
                img_inf  = Image.open(uploaded)
                results  = predict(img_inf, model_key=model_choice, top_k=5)
            except Exception as e:
                st.error(f"❌ Error inferensi: {e}")
                return

        best_key, best_conf, rescued = _pick_result(results)
        display_name = best_key.replace("_", " ").title()
        is_spice     = best_key != "bukan rempah"
        info         = SPICES.get(best_key) if is_spice else None

        st.markdown("<hr style='border-color:rgba(197,164,109,.12);margin:1.8rem 0'>",
                    unsafe_allow_html=True)

        # ── HASIL UTAMA ──────────────────────────────────────────────────────
        # Satu blok besar: nama rempah + confidence + catatan rescue
        if is_spice:
            conf_pct    = best_conf * 100
            rescue_note = (
                f'<p style="color:#f39c12;font-size:.78rem;margin:.5rem 0 0;">'
                f'⚠ Model awalnya ragu — kemungkinan terbaik berdasarkan kemiripan '
                f'{conf_pct:.1f}%</p>'
            ) if rescued else ""

            st.markdown(f"""
<div style="
  background:linear-gradient(135deg,rgba(41,32,22,.97),rgba(23,20,15,.99));
  border:1.5px solid rgba(197,164,109,.4);border-radius:16px;
  padding:1.6rem 2rem;margin-bottom:2rem;">
  <div style="font-size:.68rem;letter-spacing:.22em;color:#C5A46D;
              text-transform:uppercase;font-family:'Plus Jakarta Sans',sans-serif;
              margin-bottom:.5rem;">Hasil Klasifikasi</div>
  <div style="font-family:'Playfair Display',serif;font-size:2.4rem;
              font-weight:700;color:#EDE2CF;line-height:1.1;">{display_name}</div>
  <div style="font-size:.82rem;color:#9A8060;margin-top:.5rem;">
    Confidence: <strong style="color:#C5A46D;">{conf_pct:.1f}%</strong>
  </div>
  {rescue_note}
</div>
""", unsafe_allow_html=True)

        else:
            st.markdown("""
<div style="
  background:linear-gradient(135deg,rgba(41,32,22,.97),rgba(23,20,15,.99));
  border:1.5px solid rgba(145,77,50,.35);border-radius:16px;
  padding:1.6rem 2rem;margin-bottom:2rem;">
  <div style="font-size:.68rem;letter-spacing:.22em;color:#E07050;
              text-transform:uppercase;font-family:'Plus Jakarta Sans',sans-serif;
              margin-bottom:.5rem;">Hasil Klasifikasi</div>
  <div style="font-family:'Playfair Display',serif;font-size:2.4rem;
              font-weight:700;color:#EDE2CF;line-height:1.1;">Bukan Rempah</div>
  <p style="color:#9A8060;font-size:.85rem;line-height:1.65;margin:.7rem 0 0;">
    Pastikan foto menampilkan rempah secara jelas, pencahayaan cukup,
    dan satu jenis rempah per gambar. Gunakan <strong>MobileNetV2</strong> untuk akurasi terbaik.
  </p>
</div>
""", unsafe_allow_html=True)

        # ── DETAIL + CHART ───────────────────────────────────────────────────
        col_res, col_det = st.columns([1, 1], gap="large")

        with col_res:
            st.markdown("""
<div style="font-size:.7rem;letter-spacing:.15em;color:#C5A46D;text-transform:uppercase;
            font-family:'Plus Jakarta Sans',sans-serif;margin-bottom:.8rem;">
  Distribusi Prediksi Top-5
</div>
""", unsafe_allow_html=True)
            for r in results:
                pct  = r["confidence"] * 100
                name = r["class"].replace("_", " ").title()
                highlighted = (r["class"] == best_key and is_spice)
                bar_color  = "#C5A46D" if highlighted else "rgba(197,164,109,.3)"
                name_color = "color:#EDE2CF;font-weight:600;" if highlighted else "color:#9A8060;"
                st.markdown(f"""
<div class="rl-pred-wrap">
  <div class="rl-pred-row">
    <span class="rl-pred-label" style="{name_color}">{name}</span>
    <span class="rl-pred-pct">{pct:.1f}%</span>
  </div>
  <div class="rl-pred-bg">
    <div class="rl-pred-fill" style="width:{pct:.1f}%;background:{bar_color};"></div>
  </div>
</div>
""", unsafe_allow_html=True)

        with col_det:
            if info:
                img_path = get_sample_image(best_key)
                if img_path:
                    try:
                        st.image(img_path, use_container_width=True)
                    except Exception:
                        pass

                verif     = info.get("status_wilayah", "")
                badge_cls = "badge-verified" if verif == "VERIFIED" else "badge-unverified"
                badge_lbl = "✓ Terverifikasi" if verif == "VERIFIED" else "⚠ Perlu Verifikasi"

                st.markdown(f"""
<div class="rl-card">
  <h3 style="color:#EDE2CF;margin:0 0 .15rem;font-family:'Playfair Display',serif;">
    {info['nama']}
  </h3>
  <p style="color:#9A7A50;font-style:italic;font-size:.82rem;margin:0 0 .6rem;">
    {info['latin']}
  </p>
  <span class="badge {badge_cls}">{badge_lbl}</span>
  <p style="color:#CCBEA4;font-size:.86rem;line-height:1.65;margin:.8rem 0 .6rem;">
    {info['deskripsi']}
  </p>
  <hr style="border:none;border-top:1px solid rgba(197,164,109,.12);margin:.6rem 0">
  <p style="color:#BBA88A;font-size:.82rem;line-height:1.6;margin:0;">
    🌿 <strong style="color:#C5A46D;">Kandungan:</strong> {info['kandungan']}<br>
    💊 <strong style="color:#C5A46D;">Manfaat:</strong> {info['manfaat']}
  </p>
  <p style="color:#6A5A3A;font-size:.74rem;margin-top:.6rem;font-style:italic;">
    Sumber: {info.get('sumber','—')}
  </p>
</div>
""", unsafe_allow_html=True)
            elif not is_spice:
                st.markdown("""
<div class="rl-card" style="border-color:rgba(145,77,50,.2);">
  <p style="color:#C5A46D;font-weight:700;margin:0 0 .6rem;">💡 Tips Foto</p>
  <ul style="color:#BBA88A;font-size:.86rem;line-height:1.9;margin:0;padding-left:1.2rem;">
    <li>Rempah mengisi sebagian besar frame</li>
    <li>Cahaya cukup, hindari bayangan keras</li>
    <li>Foto dari atas (top-view)</li>
    <li>Satu jenis rempah per foto</li>
    <li>Gunakan model <strong>MobileNetV2</strong></li>
  </ul>
</div>
""", unsafe_allow_html=True)

        # --- MASAKAN TERKAIT ---
        if info and is_spice:
            from data.dishes import DISHES
            terkait = {n: d for n, d in DISHES.items()
                       if best_key in d.get("rempah", [])}
            if terkait:
                st.markdown("<div style='margin-top:2rem;'>", unsafe_allow_html=True)
                st.markdown("""
<div style="margin-bottom:1rem;">
  <div class="rl-section-label">Kuliner Terkait</div>
  <div class="rl-section-title" style="font-size:1.4rem;">
    Masakan yang Menggunakan Rempah Ini
  </div>
</div>
""", unsafe_allow_html=True)
                mcols = st.columns(min(3, len(terkait)))
                for i, (nama, dish) in enumerate(list(terkait.items())[:3]):
                    with mcols[i]:
                        foto_url = dish.get("foto_url", "")
                        if foto_url:
                            img_html = f'<img src="{foto_url}" style="width:100%;height:180px;object-fit:cover;border-radius:10px 10px 0 0;" loading="lazy" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\'">'
                            ph_html  = f'<div class="rl-dish-img-ph" style="display:none">{dish["emoji"]}</div>'
                        else:
                            img_html = ""
                            ph_html  = f'<div class="rl-dish-img-ph">{dish["emoji"]}</div>'
                        st.markdown(f"""
<div class="rl-dish-card">
  {img_html}{ph_html}
  <div class="rl-dish-body">
    <div class="rl-dish-name">{nama}</div>
    <div class="rl-dish-region">📍 {dish['asal']}</div>
    <div class="rl-dish-meta">⏱ {dish['waktu']} · 👨‍🍳 {dish['kesulitan']}</div>
    <div class="rl-dish-desc"
         style="white-space:normal;overflow-wrap:break-word;">
      {dish['deskripsi']}
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
