"""
encyclopedia.py — Halaman Ensiklopedia 31 Rempah v3
Foto dari dataset di atas card, deskripsi tidak terpotong.
"""

import os
import streamlit as st
from PIL import Image
from data.spices import SPICES, CLASS_ORDER, CATEGORIES, get_sample_image, UNVERIFIED

# Pastikan "Semua" ada di index pertama
_CAT_OPTS = ["Semua"] + [c for c in CATEGORIES if c != "Semua"]


def render():
    st.markdown("""
<div style="margin:2rem 0 1.5rem;">
  <div class="rl-section-label">Koleksi Digital</div>
  <div class="rl-section-title">Ensiklopedia Rempah Nusantara</div>
  <p style="color:rgba(237,226,207,.6);font-size:.93rem;max-width:560px;
     line-height:1.7;margin-top:.4rem;">
    Jelajahi 30 kelas rempah Indonesia — foto asli dari dataset,
    nama latin, kandungan, manfaat, dan wilayah produksi.
  </p>
</div>
""", unsafe_allow_html=True)

    # --- FILTER ---
    col_s, col_c = st.columns([2, 1])
    with col_s:
        query = st.text_input(
            "🔍 Cari rempah",
            placeholder="Ketik nama Indonesia atau nama latin…",
            key="enc_search",
        )
    with col_c:
        cat_filter = st.selectbox("Kategori", _CAT_OPTS, key="enc_cat")

    # --- FILTER LOGIKA ---
    keys = [k for k in CLASS_ORDER if k != "bukan rempah"]
    if query:
        q = query.lower()
        keys = [k for k in keys if
                q in k or
                q in SPICES.get(k, {}).get("nama",  "").lower() or
                q in SPICES.get(k, {}).get("latin", "").lower()]
    if cat_filter and cat_filter != "Semua":
        keys = [k for k in keys
                if SPICES.get(k, {}).get("kategori") == cat_filter]

    if not keys:
        st.markdown("""
<div class="rl-card" style="max-width:620px;">
  <p style="color:#BBA88A;font-size:.9rem;margin:0;">
    Tidak ada rempah yang cocok dengan pencarian.
  </p>
</div>
""", unsafe_allow_html=True)
        return

    st.markdown(f"""
<div style="display:flex;align-items:center;gap:.8rem;margin:.6rem 0 1.4rem;">
  <span class="badge badge-cat">{len(keys)} rempah</span>
</div>
""", unsafe_allow_html=True)

    # --- GRID 3 KOLOM ---
    cols = st.columns(3)
    for i, key in enumerate(keys):
        info = SPICES.get(key, {})
        with cols[i % 3]:
            _spice_card(key, info)


def _spice_card(key: str, info: dict):
    status    = info.get("status_wilayah", "")
    badge_cls = "badge-unverified" if status == UNVERIFIED else "badge-verified"
    badge_lbl = "⚠ Perlu Verifikasi" if status == UNVERIFIED else "✓ Terverifikasi"
    name      = info.get("nama",     key.title())
    latin     = info.get("latin",    "")
    kategori  = info.get("kategori", "")
    deskripsi = info.get("deskripsi", "")
    kandungan = info.get("kandungan", "—")
    manfaat   = info.get("manfaat",   "—")
    fun_fact  = info.get("fun_fact",  "")
    wilayah   = info.get("wilayah",   [])
    sumber    = info.get("sumber",    "")

    # Foto dari dataset via st.image (SEBELUM card HTML)
    img_path = get_sample_image(key)
    img_ok   = False
    if img_path and os.path.exists(img_path):
        try:
            st.image(Image.open(img_path), use_container_width=True)
            img_ok = True
        except Exception:
            pass

    # Card info
    radius_style = (
        "border-radius:0 0 18px 18px;border-top:none;"
        if img_ok else "border-radius:18px;"
    )
    st.markdown(f"""
<div class="rl-spice-card"
     style="margin-bottom:.4rem;{radius_style}">
  <div class="rl-spice-body">
    <div class="rl-spice-name"
         style="white-space:normal;overflow-wrap:break-word;">{name}</div>
    <div class="rl-spice-latin">{latin}</div>
    <div>
      <span class="badge {badge_cls}">{badge_lbl}</span>
      <span class="badge badge-cat">{kategori}</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

    with st.expander("Lihat detail lengkap"):
        # Deskripsi — tidak dipotong
        st.markdown(f"""
<div style="color:#CCBEA4;font-size:.88rem;line-height:1.75;
            white-space:normal;overflow-wrap:break-word;
            margin-bottom:.8rem;">
  {deskripsi}
</div>
""", unsafe_allow_html=True)

        st.markdown(f"""
<p style="color:#BBA88A;font-size:.84rem;line-height:1.75;margin:0 0 .4rem;">
  🌿 <strong style="color:#C5A46D;">Kandungan:</strong> {kandungan}<br>
  💊 <strong style="color:#C5A46D;">Manfaat:</strong> {manfaat}
</p>
""", unsafe_allow_html=True)

        if wilayah:
            st.markdown(f"""
<p style="color:#9A7A50;font-size:.82rem;line-height:1.6;margin:.4rem 0 0;">
  🏝 <strong>Wilayah Produksi:</strong> {" · ".join(wilayah)}
</p>
""", unsafe_allow_html=True)
            if status == UNVERIFIED:
                st.caption("⚠ Data wilayah belum dikonfirmasi statistik resmi BPS/Kementan.")

        if fun_fact:
            st.markdown(f"""
<div class="rl-card"
     style="padding:.8rem 1rem;border-color:rgba(197,164,109,.22);margin-top:.6rem;">
  <p style="font-size:.84rem;color:#C5A46D;margin:0;line-height:1.6;">
    💡 {fun_fact}
  </p>
</div>
""", unsafe_allow_html=True)

        if sumber:
            st.caption(f"📌 Sumber: {sumber}")
