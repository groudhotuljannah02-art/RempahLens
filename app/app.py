"""
app.py — RempahLens v2  (Entry Point)
Jalankan: streamlit run app/app.py

Arsitektur modular:
  app/pages/      — 6 halaman (home, classify, encyclopedia, map_page, culinary, history)
  app/components/ — layout, map, spice_card
  app/data/       — spices.py, dishes.py, timeline.py, provinces.py
  app/ml/         — infer.py (TFLite)
  app/styles/     — theme.py (CSS)
  geo/            — download_geojson.py + indonesia_provinces.geojson (opsional)
"""
import sys
import pathlib
import importlib

# Tambah root app ke sys.path agar import package bekerja
APP_DIR = pathlib.Path(__file__).parent
sys.path.insert(0, str(APP_DIR))

import streamlit as st

st.set_page_config(
    page_title="RempahLens — Warisan Rempah Nusantara",
    page_icon="🌶️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Inject CSS design system
from styles.theme import inject as inject_css
inject_css(st)

# Mobile header — sticky brand bar, hanya muncul di layar <768px via CSS
st.markdown("""
<div class="rl-mobile-header">
  <div class="rl-mobile-header-brand">🌶️ RempahLens</div>
  <div class="rl-mobile-header-hint">☰ Menu</div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# Router — 6 halaman utama
# ============================================================
PAGES = {
    "home":         ("pages.home",         "render"),
    "classify":     ("pages.classify",     "render"),
    "encyclopedia": ("pages.encyclopedia", "render"),
    "map":          ("pages.map_page",     "render"),
    "culinary":     ("pages.culinary",     "render"),
    "history":      ("pages.history",      "render"),
}

# Baca page dari query params atau session state
params   = st.query_params
page_key = params.get("page", st.session_state.get("page", "home"))
if isinstance(page_key, list):
    page_key = page_key[0]
if page_key not in PAGES:
    page_key = "home"
st.session_state["page"] = page_key

# ============================================================
# Sidebar (tetap ada tapi collapsed — untuk mobile fallback)
# ============================================================
NAV_ITEMS = [
    ("🏠 Beranda",        "home"),
    ("🔍 Klasifikasi AI", "classify"),
    ("📚 Ensiklopedia",   "encyclopedia"),
    ("🗺️ Peta Rempah",   "map"),
    ("🍽️ Masakan",       "culinary"),
    ("📜 Sejarah",        "history"),
]

with st.sidebar:
    st.markdown(
        "<div style='font-family:\"Playfair Display\",serif;"
        "color:#C5A46D;font-size:1.2rem;font-weight:700;"
        "padding:.5rem 0 1rem;'>🌶️ RempahLens</div>",
        unsafe_allow_html=True,
    )
    for label, key in NAV_ITEMS:
        active = key == page_key
        if st.button(
            label,
            key=f"nav_{key}",
            type="primary" if active else "secondary",
            use_container_width=True,
        ):
            st.query_params["page"] = key
            st.session_state["page"] = key
            st.rerun()
    st.markdown("---")
    st.caption("🤖 CNN Custom: **68.75%**")
    st.caption("🤖 MobileNetV2: **92.84%**")
    st.caption("📦 6.510 gambar · 31 kelas")
    st.caption("© 2026 RempahLens · UMM")

# ============================================================
# Topbar Navigasi — brand + tombol dalam SATU baris
# ============================================================
NAV_LABELS = {
    "home":         "Beranda",
    "classify":     "Klasifikasi AI",
    "encyclopedia": "Ensiklopedia",
    "map":          "Peta Rempah",
    "culinary":     "Masakan",
    "history":      "Sejarah",
}

# Satu baris: kolom brand + 6 kolom tombol nav
_nav_cols = st.columns([1.6, 1, 1, 1, 1, 1, 1])

with _nav_cols[0]:
    st.markdown(
        "<div class='rl-topbar-brand'>🌶️ RempahLens</div>",
        unsafe_allow_html=True,
    )

for _col, (_key, _label) in zip(_nav_cols[1:], NAV_LABELS.items()):
    with _col:
        _btn_type = "primary" if _key == page_key else "secondary"
        if st.button(_label, key=f"topnav_{_key}",
                     type=_btn_type,
                     use_container_width=True):
            st.query_params["page"] = _key
            st.session_state["page"] = _key
            st.rerun()

st.markdown('<div class="rl-topbar-rule"></div>', unsafe_allow_html=True)


# ============================================================
# Render halaman aktif
# ============================================================
mod_path, func_name = PAGES[page_key]
try:
    # Reload modul agar perubahan kode langsung terlihat saat dev
    if mod_path in sys.modules:
        mod = importlib.reload(sys.modules[mod_path])
    else:
        mod = importlib.import_module(mod_path)
    getattr(mod, func_name)()
except Exception as _err:
    import traceback
    st.error(f"⚠️ Gagal memuat halaman `{page_key}`: {_err}")
    with st.expander("Detail error (debugging)"):
        st.code(traceback.format_exc())

# end of app.py
