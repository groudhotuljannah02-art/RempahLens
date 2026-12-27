"""
home.py — Halaman Beranda RempahLens v4 Heritage
Hero botanical × museum heritage × no peta animasi.
"""

import os
import streamlit as st
from components.map import render_map
from data.spices import SPICES, CLASS_ORDER, get_sample_image
from data.dishes import DISHES

REMPAH_HIGHLIGHTS = [k for k in CLASS_ORDER if k != "bukan rempah"][:6]


# ── particle backdrop ─────────────────────────────────────────────────────────
def _particles():
    GLYPHS = ["✿", "❋", "✾", "❊", "❈", "✦", "✧", "⚘", "⁕", "✻", "⊹", "✼"]
    spans = "".join(
        f'<span style="left:{5+i*6}%;font-size:{.5+i*.035}rem;'
        f'animation-duration:{10+i*1.5}s;animation-delay:{i*.6}s;'
        f'color:rgba(197,164,109,{.15+i*.01});">'
        f'{GLYPHS[i % len(GLYPHS)]}</span>'
        for i in range(12)
    )
    st.markdown(
        f'<div class="rl-particles" aria-hidden="true">{spans}</div>',
        unsafe_allow_html=True,
    )


# ── hero section ──────────────────────────────────────────────────────────────
def _hero():
    st.markdown("""
<div class="rl-hero">
  <div class="rl-hero-pattern"></div>
  <div class="rl-hero-bottom"></div>
  <div class="rl-hero-eyebrow">✦ Warisan Rempah Nusantara ✦</div>
  <h1 class="rl-hero-title">
    Menelusuri Jejak Rempah,<br>
    <span class="gold">Merangkai Kekayaan</span><br>
    Nusantara
  </h1>
  <div class="rl-hero-desc">
    Jelajahi kekayaan rempah Indonesia melalui kecerdasan buatan, warisan
    kuliner, geografi, dan sejarah yang membentuk identitas Nusantara.
  </div>
  <div class="rl-divider"><span class="rl-divider-icon">❋ ❋ ❋</span></div>
  <p class="rl-editorial">"Siapa yang menguasai rempah, menguasai dunia."</p>
</div>
""", unsafe_allow_html=True)


# ── CTA buttons ───────────────────────────────────────────────────────────────
def _cta_buttons():
    st.markdown('<div class="rl-cta-wrap">', unsafe_allow_html=True)
    if st.button("🔍 Mulai Klasifikasi AI", key="cta_classify",
                 use_container_width=True):
        st.session_state["page"] = "classify"
        st.rerun()
    if st.button("📖 Jelajahi Ensiklopedia", key="cta_enc",
                 use_container_width=True):
        st.session_state["page"] = "encyclopedia"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)


# ── stats strip ───────────────────────────────────────────────────────────────
def _stats():
    n_spices = len([k for k in CLASS_ORDER if k != "bukan rempah"])
    n_dishes = len(DISHES)
    items = [
        ("🌿", str(n_spices), "Kelas Rempah"),
        ("🍽️", str(n_dishes), "Resep Masakan"),
        ("🗺️", "37",         "Provinsi"),
        ("📜", "11",         "Peristiwa Sejarah"),
        ("🤖", "2",          "Model AI"),
        ("🏆", "92.84%",        "Akurasi Terbaik"),
    ]
    cards_html = "".join(f"""
<div class="rl-stat-card">
  <div style="font-size:1.5rem;margin-bottom:.3rem;">{icon}</div>
  <div class="rl-stat-number">{num}</div>
  <div class="rl-stat-label">{label}</div>
</div>""" for icon, num, label in items)
    st.markdown(f"""
<div style="margin:2.5rem 0;">
  <div class="rl-stats-grid">
    {cards_html}
  </div>
</div>
""", unsafe_allow_html=True)


# ── divider ornamen ───────────────────────────────────────────────────────────
def _ornament_divider(text="❋"):
    st.markdown(
        f'<div class="rl-ornament-divider">{text}</div>',
        unsafe_allow_html=True,
    )


# ── peta preview ──────────────────────────────────────────────────────────────
def _section_map():
    st.markdown("""
<div class="rl-bg-teak" style="margin:3rem 0 1.2rem;padding-top:2.2rem;">
  <div class="rl-section-label">Sebaran Geografis</div>
  <div class="rl-section-title">Peta Rempah Nusantara</div>
</div>
""", unsafe_allow_html=True)
    st.markdown('<div class="rl-map-wrap">', unsafe_allow_html=True)
    render_map()
    st.markdown('</div>', unsafe_allow_html=True)


# ── highlight rempah ──────────────────────────────────────────────────────────
def _section_highlights():
    _ornament_divider("✦ ❋ ✦")
    st.markdown("""
<div class="rl-bg-parchment">
  <div class="rl-section-label">Koleksi Herbarium</div>
  <div class="rl-section-title">Rempah Unggulan Nusantara</div>
  <p class="rl-manuscript">Dokumentasi botanikal rempah pilihan dari kepulauan Indonesia</p>
</div>
""", unsafe_allow_html=True)
    cols = st.columns(3)
    for i, key in enumerate(REMPAH_HIGHLIGHTS):
        info = SPICES.get(key, {})
        with cols[i % 3]:
            _mini_card(key, info)


def _mini_card(key: str, info: dict):
    name  = info.get("nama",      key.title())
    latin = info.get("latin",     "")
    cat   = info.get("kategori",  "")
    desc  = info.get("deskripsi", "")
    img_path = get_sample_image(key)
    if img_path and os.path.exists(img_path):
        try:
            st.image(img_path, use_container_width=True)
        except Exception:
            img_path = None
    latin_html = f'<div class="rl-herbarium-label"><em>{latin}</em></div>' if latin else ""
    st.markdown(f"""
<div class="rl-spice-card"
     style="margin-bottom:1.4rem;
            {'border-radius:0 0 18px 18px;border-top:none;' if img_path else ''}">
  <div class="rl-spice-body">
    <div class="rl-spice-name">{name}</div>
    <div class="rl-spice-latin">{latin}</div>
    <span class="rl-spice-cat">{cat}</span>
    {latin_html}
    <p style="font-size:.82rem;color:#BBA88A;margin-top:.6rem;
              line-height:1.6;white-space:normal;overflow-wrap:break-word;">{desc}</p>
  </div>
</div>
""", unsafe_allow_html=True)



def _section_dishes():
    _ornament_divider("◆ ◈ ◆")
    st.markdown("""
<div class="rl-bg-batik" style="margin-bottom:1.4rem;">
  <div class="rl-section-label">Gastronomi Nusantara</div>
  <div class="rl-section-title">Masakan Berbasis Rempah</div>
  <p class="rl-manuscript">Warisan kuliner yang diwariskan turun-temurun oleh leluhur Nusantara</p>
</div>
""", unsafe_allow_html=True)
    # Palet gradasi unik per makanan (fallback bila foto gagal load)
    _PALETTES = [
        "linear-gradient(145deg,#4A1C0A,#8B3A0F,#C5620A)",
        "linear-gradient(145deg,#1A3A1A,#2D6A2D,#5A9E3C)",
        "linear-gradient(145deg,#3D2000,#7A4B00,#C5890A)",
        "linear-gradient(145deg,#1A0A2E,#3D1A5C,#7B3FA0)",
    ]
    featured = list(DISHES.items())[:4]
    cols = st.columns(4)
    for col, (name, dish), bg in zip(cols, featured, _PALETTES):
        asal      = dish.get("asal", "")
        rempah    = dish.get("rempah", [])
        spice_str = ", ".join(s.title() for s in rempah[:4])
        foto_url  = dish.get("foto_url", "")
        emoji     = dish.get("emoji", "🍲")
        with col:
            # st.image bisa load URL via server-side — tidak tergantung browser
            if foto_url:
                try:
                    st.image(foto_url, use_container_width=True)
                except Exception:
                    st.markdown(
                        f'<div class="rl-dish-img-ph" style="background:{bg};">'
                        f'<span style="font-size:5rem;">{emoji}</span></div>',
                        unsafe_allow_html=True)
            else:
                st.markdown(
                    f'<div class="rl-dish-img-ph" style="background:{bg};">'
                    f'<span style="font-size:5rem;">{emoji}</span></div>',
                    unsafe_allow_html=True)
            st.markdown(f"""
<div class="rl-dish-card"
     style="border-top:none;border-radius:0 0 18px 18px;margin-bottom:1rem;">
  <div class="rl-dish-body">
    <div class="rl-dish-name">{name}</div>
    <div class="rl-dish-region">📍 {asal}</div>
    <div class="rl-dish-spices" style="margin-top:.4rem;font-size:.76rem;">🌿 {spice_str}</div>
  </div>
</div>
""", unsafe_allow_html=True)


# ── bottom CTA ────────────────────────────────────────────────────────────────
def _bottom_cta():
    _ornament_divider("✦ ✦ ✦")
    st.markdown("""
<div style="text-align:center;padding:2rem 1rem 1rem;">
  <div class="rl-section-label">Mulai Eksplorasi</div>
  <div class="rl-section-title">Siap Mengenali Rempah?</div>
  <p style="color:rgba(237,226,207,.65);max-width:500px;margin:0 auto 2rem;
            font-size:.93rem;line-height:1.7;">
    Unggah foto rempah Anda dan biarkan AI mengidentifikasi jenisnya secara instan.
  </p>
</div>
""", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("🔍 Coba Klasifikasi AI →", key="bottom_cta",
                     use_container_width=True):
            st.session_state["page"] = "classify"
            st.rerun()


# ── footer ────────────────────────────────────────────────────────────────────
def _footer():
    st.markdown("""
<div class="rl-footer">
  <strong style="color:#C5A46D;">RempahLens</strong>
  — Platform Heritage Digital Rempah Indonesia<br>
  Dibuat untuk UAP Machine Learning · Deep Learning · CNN &amp; MobileNetV2<br>
  Data rempah bersumber dari literatur ilmiah terverifikasi.<br>
  <span style="font-size:.75rem;opacity:.5;">
    © 2026 RempahLens · Menjaga Warisan Rempah Nusantara
  </span>
</div>
""", unsafe_allow_html=True)


# ── main render ───────────────────────────────────────────────────────────────
def render():
    _particles()
    _hero()
    _cta_buttons()
    _stats()
    _section_map()
    _section_highlights()
    _section_dishes()
    _bottom_cta()
    _footer()

