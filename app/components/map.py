"""
map.py — Komponen peta preview untuk Beranda.
Plotly Scattergeo dengan palet hijau alami realistis.
Fallback SVG jika Plotly tidak tersedia.
"""

import streamlit as st


def _svg_fallback():
    st.markdown("""
<div style="background:rgba(23,20,15,.6);border:1px solid rgba(197,164,109,.2);
     border-radius:16px;padding:1.5rem;text-align:center;">
  <svg viewBox="94 -11 48 20" width="100%" height="200"
       style="display:block;max-width:800px;margin:0 auto;">
    <defs>
      <linearGradient id="seaGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#1a4a6e"/>
        <stop offset="100%" stop-color="#0d2d44"/>
      </linearGradient>
    </defs>
    <rect x="94" y="-11" width="48" height="20" fill="url(#seaGrad2)"/>
    <ellipse cx="102.5" cy="-2" rx="5.5" ry="1.6" fill="#2d5a1b" stroke="#4a8a2a" stroke-width="0.1"/>
    <ellipse cx="110" cy="-7.5" rx="5" ry="0.8" fill="#2d5a1b" stroke="#4a8a2a" stroke-width="0.1"/>
    <ellipse cx="115" cy="-1" rx="4" ry="4" fill="#2d5a1b" stroke="#4a8a2a" stroke-width="0.1"/>
    <ellipse cx="121.5" cy="-2" rx="2" ry="3.5" fill="#2d5a1b" stroke="#4a8a2a" stroke-width="0.1"/>
    <ellipse cx="136" cy="-4" rx="4.5" ry="3" fill="#2d5a1b" stroke="#4a8a2a" stroke-width="0.1"/>
    <text x="118" y="6" fill="#C5A46D" font-size="1.4"
          font-family="serif" text-anchor="middle" opacity="0.7">Nusantara</text>
  </svg>
  <p style="color:rgba(197,164,109,.5);font-size:.75rem;margin:.5rem 0 0;">
    Install Plotly untuk peta interaktif: <code>pip install plotly</code>
  </p>
</div>
""", unsafe_allow_html=True)


def render_map():
    """Preview peta Nusantara di Beranda — hijau alami, key unik."""
    try:
        import plotly.graph_objects as go
    except ImportError:
        _svg_fallback()
        return

    from data.spices import SPICES, CLASS_ORDER, UNVERIFIED
    from data.provinces import PROVINCES

    points = []
    for key in CLASS_ORDER:
        if key == "bukan rempah":
            continue
        info = SPICES.get(key, {})
        for prov in info.get("wilayah", []):
            coord = PROVINCES.get(prov)
            if coord:
                points.append({
                    "lat":      coord["lat"],
                    "lon":      coord["lon"],
                    "nama":     info.get("nama", key.title()),
                    "provinsi": prov,
                    "status":   info.get("status_wilayah", ""),
                })

    if not points:
        st.info("Data lokasi rempah belum tersedia.")
        return

    lats   = [p["lat"] for p in points]
    lons   = [p["lon"] for p in points]
    colors = ["#FFD700" if p["status"] != UNVERIFIED else "#FFA040"
              for p in points]
    hover  = [f"<b>{p['nama']}</b><br>📍 {p['provinsi']}" for p in points]

    fig = go.Figure()
    fig.add_trace(go.Scattergeo(
        lat=lats, lon=lons,
        mode="markers",
        marker=dict(
            size=9, color=colors, opacity=0.9,
            line=dict(width=1.2, color="rgba(23,20,15,.7)"),
        ),
        hovertext=hover,
        hoverinfo="text",
        showlegend=False,
    ))
    fig.update_geos(
        fitbounds="locations",
        resolution=50,
        showland=True,       landcolor="#3a7a28",
        showocean=True,      oceancolor="#1e5a8a",
        showcoastlines=True, coastlinecolor="#5aaa3a",
        showcountries=True,  countrycolor="rgba(90,170,58,.4)",
        showrivers=False,
        showframe=False,
        lataxis=dict(range=[-12, 9]),
        lonaxis=dict(range=[93, 143]),
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=0, b=0),
        height=360,
        font=dict(family="Plus Jakarta Sans", color="#EDE2CF"),
    )
    st.plotly_chart(fig, use_container_width=True,
                    key="home_preview_map",
                    config={"displayModeBar": False, "scrollZoom": False})
