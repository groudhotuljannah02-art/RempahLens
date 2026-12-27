"""
culinary.py — Halaman Masakan Indonesia v5
54 hidangan, filter region + rempah + search, foto premium Wikimedia.
"""

import streamlit as st
from data.dishes import DISHES

DIFF_COLOR = {"Mudah": "#2ecc71", "Sedang": "#E8C840", "Tinggi": "#E07050"}
REGIONS = ["Semua", "Sumatera", "Jawa", "Bali & Nusa Tenggara",
           "Kalimantan", "Sulawesi", "Maluku & Papua"]


def render():
    n_total = len(DISHES)
    st.markdown(f"""
<div style="margin:2rem 0 1.5rem;">
  <div class="rl-section-label">Kuliner Nusantara</div>
  <div class="rl-section-title">Masakan Indonesia Berbasis Rempah</div>
  <p style="color:rgba(237,226,207,.6);font-size:.93rem;max-width:620px;
     line-height:1.7;margin-top:.4rem;">
    Koleksi {n_total} hidangan Nusantara dari Aceh hingga Papua — setiap masakan
    menyimpan lapisan rasa dari rempah pilihan yang diakui dunia.
  </p>
</div>
""", unsafe_allow_html=True)

    # --- FILTER ---
    col_s, col_r, col_rem = st.columns([2, 1, 1])
    with col_s:
        query = st.text_input(
            "🔍 Cari makanan",
            placeholder="Nama masakan…",
            key="cul_search",
        )
    with col_r:
        region_filter = st.selectbox(
            "📍 Daerah", REGIONS, key="cul_region",
        )
    with col_rem:
        all_rempah = sorted({r for d in DISHES.values() for r in d.get("rempah", [])})
        rempah_filter = st.selectbox(
            "🌿 Rempah",
            ["Semua"] + all_rempah,
            key="cul_rempah",
            format_func=lambda k: "Semua" if k == "Semua" else k.title(),
        )

    # --- LOGIKA FILTER ---
    filtered = {}
    for nama, dish in DISHES.items():
        if query and query.lower() not in nama.lower():
            continue
        if region_filter != "Semua" and dish.get("region", "") != region_filter:
            continue
        if rempah_filter != "Semua" and rempah_filter not in dish.get("rempah", []):
            continue
        filtered[nama] = dish

    st.markdown(
        f'<p style="color:#6A5A3A;font-size:.8rem;margin:.3rem 0 1rem;">'
        f'<span class="badge badge-cat">{len(filtered)} dari {len(DISHES)} hidangan</span></p>',
        unsafe_allow_html=True,
    )

    if not filtered:
        st.markdown("""
<div class="rl-card" style="max-width:620px;">
  <p style="color:#BBA88A;font-size:.9rem;margin:0;">
    Tidak ada masakan yang cocok dengan filter ini.
  </p>
</div>
""", unsafe_allow_html=True)
        return

    # --- GRID 3 KOLOM ---
    cols = st.columns(3)
    for i, (nama, dish) in enumerate(filtered.items()):
        clr        = DIFF_COLOR.get(dish.get("kesulitan", ""), "#9A7A50")
        rempah_all = dish.get("rempah", [])
        rempah_str = " · ".join(r.title() for r in rempah_all[:4])
        if len(rempah_all) > 4:
            rempah_str += f" +{len(rempah_all)-4}"
        foto_url   = dish.get("foto_url", "")
        foto_attr  = dish.get("foto_attr", "")
        foto_ok    = False
        region_lbl = dish.get("region", "")

        with cols[i % 3]:
            # --- FOTO ---
            if foto_url:
                try:
                    st.image(foto_url, use_container_width=True)
                    foto_ok = True
                except Exception:
                    pass
            if not foto_ok:
                st.markdown(
                    f'<div class="rl-dish-img-ph">{dish.get("emoji","🍲")}</div>',
                    unsafe_allow_html=True,
                )

            # --- CARD ---
            radius = "border-radius:0 0 18px 18px;border-top:none;" if foto_ok \
                     else "border-radius:18px;"
            st.markdown(f"""
<div class="rl-dish-card"
     style="{radius}margin-bottom:.4rem;">
  <div class="rl-dish-body">
    <div class="rl-dish-name"
         style="white-space:normal;overflow-wrap:break-word;">{nama}</div>
    <div style="display:flex;gap:.4rem;flex-wrap:wrap;margin:.3rem 0 .4rem;">
      <span class="badge badge-cat">{region_lbl}</span>
    </div>
    <div class="rl-dish-region">📍 {dish.get('asal','')}</div>
    <div class="rl-dish-meta">
      ⏱ {dish.get('waktu','')} &nbsp;·&nbsp;
      <span style="color:{clr};">●</span> {dish.get('kesulitan','')}
    </div>
    <div class="rl-dish-desc"
         style="white-space:normal;overflow-wrap:break-word;line-height:1.65;
                margin-top:.4rem;">
      {dish.get('deskripsi','')}
    </div>
    <div class="rl-dish-spices"
         style="margin-top:.5rem;font-size:.77rem;color:#9A7A50;">
      🌿 {rempah_str}
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

            with st.expander("Detail & Sumber"):
                rempah_full = ", ".join(r.title() for r in rempah_all)
                st.markdown(f"""
<p style="color:#C5A46D;font-size:.85rem;line-height:1.75;margin:0 0 .5rem;">
  🌿 <strong>Rempah:</strong><br>
  <span style="color:#BBA88A;">{rempah_full}</span>
</p>
""", unsafe_allow_html=True)
                src = dish.get("sumber", "—")
                st.caption(f"📌 Sumber: {src}")
                if foto_attr:
                    st.caption(f"📷 Foto: {foto_attr}")
