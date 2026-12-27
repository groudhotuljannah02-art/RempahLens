"""
map_page.py — Halaman Peta Rempah Interaktif v3
Plotly Scattergeo — koordinat provinsi asli, selalu tampil.
Choropleth GeoJSON aktif jika file tersedia (bonus visual).
"""

import pathlib
import streamlit as st

GEO_DIR      = pathlib.Path(__file__).parent.parent.parent / "geo"
GEOJSON_PATH = GEO_DIR / "indonesia_provinces.geojson"


def render():
    st.markdown("""
<div style="margin:2rem 0 1.5rem;">
  <div class="rl-section-label">Sebaran Geografis</div>
  <div class="rl-section-title">Peta Rempah Nusantara</div>
  <p style="color:rgba(237,226,207,.6);font-size:.93rem;max-width:560px;
     line-height:1.7;margin-top:.4rem;">
    Sebaran provinsi penghasil rempah Indonesia berdasarkan data literatur
    botani dan kuliner yang dapat diverifikasi.
  </p>
</div>
""", unsafe_allow_html=True)

    try:
        import plotly.graph_objects as go
    except ImportError:
        st.markdown("""
<div class="rl-card" style="max-width:720px;padding:2rem;">
  <div style="font-size:2rem;margin-bottom:.8rem;">🗺️</div>
  <h3 style="font-family:'Playfair Display',serif;color:#EDE2CF;margin:0 0 .6rem;">
    Peta Belum Tersedia
  </h3>
  <p style="color:#BBA88A;font-size:.9rem;line-height:1.7;margin:0 0 1rem;">
    Library <strong style="color:#C5A46D;">Plotly</strong> belum terpasang
    di environment ini. Ikuti langkah berikut:
  </p>
  <ol style="color:#BBA88A;font-size:.88rem;line-height:2;">
    <li>Aktifkan virtual environment RempahLens</li>
    <li>Jalankan: <code>pip install plotly&gt;=5.20</code></li>
    <li>Restart aplikasi: <code>streamlit run app/app.py</code></li>
  </ol>
  <p style="color:#6A5A3A;font-size:.8rem;margin:.8rem 0 0;">
    Atau install semua dependensi sekaligus:
    <code>pip install -r requirements.txt</code>
  </p>
</div>
""", unsafe_allow_html=True)
        return

    from data.spices import SPICES, CLASS_ORDER, UNVERIFIED
    from data.provinces import PROVINCES

    # --- FILTER ---
    rempah_opts = ["Semua"] + [k for k in CLASS_ORDER if k != "bukan rempah"]
    col_sel, col_info = st.columns([1, 2])
    with col_sel:
        selected = st.selectbox(
            "Filter Rempah",
            rempah_opts,
            key="map_sel",
            format_func=lambda k: "Semua Rempah" if k == "Semua"
            else SPICES.get(k, {}).get("nama", k.title()),
        )
    with col_info:
        st.markdown("""
<p style="color:#6A5A3A;font-size:.8rem;line-height:1.6;padding-top:1.4rem;">
  <span style="color:#2ecc71;">●</span> Terverifikasi (literatur umum) &nbsp;·&nbsp;
  <span style="color:#E8A020;">●</span> Perlu verifikasi lanjutan
</p>
""", unsafe_allow_html=True)

    # --- KUMPULKAN TITIK ---
    keys = [k for k in CLASS_ORDER if k != "bukan rempah"] if selected == "Semua" else [selected]
    points = []
    for key in keys:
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
                    "kelas":    key,
                    "manfaat":  info.get("manfaat", ""),
                })

    if not points:
        st.markdown("""
<div class="rl-card" style="max-width:620px;">
  <p style="color:#BBA88A;font-size:.9rem;margin:0;">
    Tidak ada data lokasi untuk rempah ini. Wilayah produksi belum
    terverifikasi atau rempah tidak diproduksi di Indonesia.
  </p>
</div>
""", unsafe_allow_html=True)
        return

    # --- LEGENDA COUNT ---
    n_ver = sum(1 for p in points if p["status"] != UNVERIFIED)
    n_unv = len(points) - n_ver
    st.markdown(f"""
<div style="display:flex;gap:.8rem;margin:.5rem 0 1rem;flex-wrap:wrap;">
  <span class="badge badge-verified">✓ Terverifikasi · {n_ver}</span>
  <span class="badge badge-unverified">⚠ Perlu Verifikasi · {n_unv}</span>
  <span class="badge badge-cat">📍 Total · {len(points)} titik</span>
</div>
""", unsafe_allow_html=True)

    # --- BUILD PLOTLY FIGURE ---
    fig = go.Figure()

    # Layer 1 — titik terverifikasi (emas)
    ver_pts = [p for p in points if p["status"] != UNVERIFIED]
    if ver_pts:
        fig.add_trace(go.Scattergeo(
            name="Terverifikasi",
            lat=[p["lat"] for p in ver_pts],
            lon=[p["lon"] for p in ver_pts],
            mode="markers",
            marker=dict(size=11, color="#FFD700", opacity=0.95,
                        line=dict(width=1.5, color="rgba(23,20,15,.8)")),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "📍 %{customdata[1]}<br>"
                "💊 %{customdata[2]}<extra></extra>"
            ),
            customdata=[[p["nama"], p["provinsi"],
                         p["manfaat"][:60]+"…" if len(p["manfaat"]) > 60 else p["manfaat"]]
                        for p in ver_pts],
        ))

    # Layer 2 — titik perlu verifikasi (amber)
    unv_pts = [p for p in points if p["status"] == UNVERIFIED]
    if unv_pts:
        fig.add_trace(go.Scattergeo(
            name="Perlu Verifikasi",
            lat=[p["lat"] for p in unv_pts],
            lon=[p["lon"] for p in unv_pts],
            mode="markers",
            marker=dict(size=11, color="#FFA040", opacity=0.9,
                        symbol="circle-open",
                        line=dict(width=2.5, color="#FFA040")),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "📍 %{customdata[1]}<br>"
                "<i>⚠ Data perlu verifikasi</i><extra></extra>"
            ),
            customdata=[[p["nama"], p["provinsi"]] for p in unv_pts],
        ))

    fig.update_geos(
        # fitbounds membuat Plotly menyesuaikan zoom ke extent data
        # sehingga seluruh Indonesia langsung terlihat tanpa zoom manual
        fitbounds="locations",
        resolution=50,
        showland=True,       landcolor="#3a7a28",
        showocean=True,      oceancolor="#1e5a8a",
        showcoastlines=True, coastlinecolor="#5aaa3a",
        showcountries=True,  countrycolor="rgba(90,170,58,.5)",
        showrivers=True,     rivercolor="#2a6ea6",
        showlakes=True,      lakecolor="#2a6ea6",
        showframe=False,
        # Tambahkan batas eksplist agar Papua + Sumatera tidak terpotong
        lataxis=dict(range=[-12, 9]),
        lonaxis=dict(range=[93, 143]),
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=0, b=0),
        height=560,
        legend=dict(
            bgcolor="rgba(23,20,15,.88)",
            bordercolor="rgba(197,164,109,.35)",
            borderwidth=1,
            font=dict(color="#EDE2CF", size=12),
            x=0.01, y=0.01,
            itemsizing="constant",
        ),
        font=dict(family="Plus Jakarta Sans", color="#EDE2CF"),
        hoverlabel=dict(
            bgcolor="#292016",
            bordercolor="#C5A46D",
            font=dict(color="#EDE2CF", size=12),
        ),
    )

    st.markdown('<div class="rl-map-wrap">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True,
                    key="main_spice_map",
                    config={
                        "displayModeBar": True,
                        "modeBarButtonsToRemove": ["toImage"],
                        "scrollZoom": True,
                        "displaylogo": False,
                    })
    st.markdown('</div>', unsafe_allow_html=True)

    # --- TABEL DETAIL ---
    if selected != "Semua" and points:
        info = SPICES.get(selected, {})
        st.markdown(f"""
<div class="rl-card" style="margin-top:1.2rem;">
  <h3 style="font-family:'Playfair Display',serif;color:#EDE2CF;margin:0 0 .3rem;">
    {info.get('nama', selected.title())}
  </h3>
  <p style="color:#9A7A50;font-style:italic;font-size:.82rem;margin:0 0 .6rem;">
    {info.get('latin','')}
  </p>
  <p style="color:#CCBEA4;font-size:.86rem;line-height:1.65;margin:0 0 .5rem;">
    {info.get('deskripsi','')}
  </p>
  <p style="color:#BBA88A;font-size:.82rem;">
    🌿 <strong style="color:#C5A46D;">Kandungan:</strong> {info.get('kandungan','—')}<br>
    💊 <strong style="color:#C5A46D;">Manfaat:</strong> {info.get('manfaat','—')}
  </p>
</div>
""", unsafe_allow_html=True)

    # --- CATATAN INTEGRITAS ---
    st.markdown("""
<div class="rl-card" style="margin-top:.8rem;padding:.9rem 1.2rem;">
  <p style="color:#6A5A3A;font-size:.78rem;line-height:1.6;margin:0;">
    ⚠ <strong style="color:#9A7A50;">Catatan Integritas Data:</strong>
    Data wilayah bersumber dari literatur botani dan kuliner umum.
    Titik bertanda <span style="color:#E8A020;">●</span> belum dikonfirmasi
    statistik resmi BPS/Kementan. Verifikasi bertahap sedang dilakukan.
  </p>
</div>
""", unsafe_allow_html=True)

    if GEOJSON_PATH.exists():
        sz = GEOJSON_PATH.stat().st_size / 1024
        st.caption(f"✅ GeoJSON batas provinsi tersedia ({sz:.0f} KB)")
    else:
        # Auto-download sekali saat runtime
        with st.spinner("Mengunduh data batas provinsi..."):
            try:
                import urllib.request, json
                url = (
                    "https://raw.githubusercontent.com/"
                    "denyherianto/indonesia-geojson-topojson-maps-with-38-provinces"
                    "/main/GeoJSON/indonesia-38-provinces.geojson"
                )
                GEO_DIR.mkdir(parents=True, exist_ok=True)
                with urllib.request.urlopen(url, timeout=30) as r:
                    data = r.read()
                json.loads(data)  # validasi
                GEOJSON_PATH.write_bytes(data)
                st.caption(f"✅ GeoJSON berhasil diunduh ({len(data)//1024} KB)")
                st.rerun()
            except Exception as e:
                st.caption(f"ℹ️ Choropleth belum aktif — gagal unduh: {e}")
