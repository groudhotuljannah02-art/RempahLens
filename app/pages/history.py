"""
history.py — Timeline Sejarah Rempah Nusantara v2
Design system baru: .rl-timeline, .rl-tl-item, animasi dot.
"""

import streamlit as st
from data.timeline import TIMELINE


def render():
    st.markdown("""
<div style="margin:2rem 0 1.5rem;">
  <div class="rl-section-label">Perjalanan Waktu</div>
  <div class="rl-section-title">Sejarah Rempah Nusantara</div>
  <p style="color:rgba(237,226,207,.6);font-size:.93rem;max-width:600px;line-height:1.7;margin-top:.4rem;">
    Selama ribuan tahun rempah-rempah Nusantara bukan sekadar bumbu dapur —
    rempah menggerakkan armada dagang, membentuk kerajaan, dan mengubah
    peta geopolitik dunia.
  </p>
</div>

<div class="rl-divider"><span class="rl-divider-icon">❋ ❋ ❋</span></div>
""", unsafe_allow_html=True)

    st.markdown('<div class="rl-timeline">', unsafe_allow_html=True)
    for ev in TIMELINE:
        try:
            st.markdown(f"""
<div class="rl-tl-item">
  <div class="rl-tl-dot"></div>
  <div class="rl-tl-period">{ev.get('periode','')}</div>
  <div class="rl-tl-title"
       style="white-space:normal;overflow-wrap:break-word;">{ev.get('judul','')}</div>
  <div class="rl-tl-text"
       style="white-space:normal;overflow-wrap:break-word;line-height:1.75;">
    {ev.get('narasi','')}
  </div>
  <div class="rl-tl-source">📌 {ev.get('sumber','')}</div>
</div>
""", unsafe_allow_html=True)
        except Exception:
            pass
    st.markdown('</div>', unsafe_allow_html=True)

    # footer timeline
    st.markdown("""
<div style="text-align:center;margin-top:3rem;padding-top:1.5rem;
  border-top:1px solid rgba(197,164,109,.1);">
  <p class="rl-editorial">
    "Siapa yang menguasai rempah, menguasai dunia."
  </p>
  <p style="color:#6A5A3A;font-size:.78rem;margin-top:.5rem;">
    — Pepatah era Penjelajahan Eropa, abad ke-15
  </p>
</div>
""", unsafe_allow_html=True)
