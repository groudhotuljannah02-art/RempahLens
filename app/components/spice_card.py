"""
spice_card.py — Kartu mini rempah untuk Beranda (design system v2).
"""

import streamlit as st
from PIL import Image
from data.spices import get_sample_image


def mini_card(key: str, info: dict):
    """Kartu rempah ringkas: foto via st.image + detail HTML di bawahnya."""
    img_path = get_sample_image(key)
    name     = info.get("nama", key.title())
    latin    = info.get("latin", "")
    kategori = info.get("kategori", "")
    desc     = info.get("deskripsi", "")[:110] + "…"

    if img_path:
        try:
            st.image(Image.open(img_path), use_container_width=True)
        except Exception:
            pass

    st.markdown(f"""
<div class="rl-spice-card" style="margin-bottom:1rem;border-radius:0 0 18px 18px;border-top:none;">
  <div class="rl-spice-body">
    <div class="rl-spice-name">{name}</div>
    <div class="rl-spice-latin">{latin}</div>
    <span class="rl-spice-cat">{kategori}</span>
    <p style="font-size:.82rem;color:#BBA88A;margin-top:.55rem;line-height:1.5;">{desc}</p>
  </div>
</div>
""", unsafe_allow_html=True)
