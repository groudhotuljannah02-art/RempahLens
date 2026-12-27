"""
layout.py — Komponen layout & ornamen bersama (design system v2).
"""

import streamlit as st

PARTICLE_GLYPHS = ["✦", "✧", "◆", "◇", "❋", "❊", "❖", "✿", "✾", "⬡", "⬢", "❈"]


def particles(n: int = 14):
    spans = "".join(
        f'<span style="left:{(3 + i * 7.3) % 97:.1f}%;'
        f'font-size:{.7 + (i % 4) * .35}rem;'
        f'animation-duration:{9 + (i % 5) * 2.2:.1f}s;'
        f'animation-delay:{(i * .8) % 6:.1f}s;">{PARTICLE_GLYPHS[i % len(PARTICLE_GLYPHS)]}</span>'
        for i in range(n)
    )
    st.markdown(f'<div class="rl-particles" aria-hidden="true">{spans}</div>',
                unsafe_allow_html=True)


def section_header(label: str, title: str, desc: str = ""):
    desc_html = ""
    if desc:
        desc_html = (
            f'<p style="color:rgba(237,226,207,.6);font-size:.93rem;'
            f'max-width:560px;line-height:1.7;margin-top:.4rem;">{desc}</p>'
        )
    st.markdown(f"""
<div style="margin:2rem 0 1.5rem;">
  <div class="rl-section-label">{label}</div>
  <div class="rl-section-title">{title}</div>
  {desc_html}
</div>
""", unsafe_allow_html=True)


def page_header(label_or_title: str, title_or_subtitle: str = "", desc: str = ""):
    """
    Kompatibel dengan dua pola pemanggilan:
      page_header("🔍 Judul", "Subjudul")       — pola lama (2 arg)
      page_header("Label Kecil", "Judul", "Desc") — pola baru (3 arg)
    Heuristik: jika label_or_title mengandung emoji/kalimat panjang → pola lama.
    """
    # Pola lama: argumen pertama = judul besar, argumen kedua = subjudul/deskripsi
    # Tandanya: argumen pertama biasanya mengandung emoji atau > 20 karakter
    if not title_or_subtitle or len(label_or_title) > 24 or any(
        c in label_or_title for c in "🔍📚🗺️🍽️📜🌶️🏠🤖"
    ):
        section_header("", label_or_title, title_or_subtitle)
    else:
        section_header(label_or_title, title_or_subtitle, desc)


def navbar(active: str):
    pages = [
        ("Beranda",      "home"),
        ("Klasifikasi",  "classify"),
        ("Ensiklopedia", "encyclopedia"),
        ("Peta Rempah",  "map"),
        ("Kuliner",      "culinary"),
        ("Sejarah",      "history"),
    ]
    links = []
    for label, key in pages:
        cls = ' class="active"' if key == active else ""
        links.append(f'<a href="?page={key}"{cls}>{label}</a>')
    st.markdown(f'<nav class="rl-nav">{"".join(links)}</nav>',
                unsafe_allow_html=True)
