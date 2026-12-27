"""
ui_components.py  –  RempahLens
Komponen UI: animasi 3D, peta Indonesia SVG, flip-card, grid masakan,
timeline sejarah, badge rarity, dan detail panel rempah.
"""
import streamlit as st
from spice_data import SPICE_DATA, REGION_COORDS, INDONESIAN_DISHES, SPICE_HISTORY_FACTS

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,800;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at 15% 0%, #3a1f06 0%, #150803 50%, #080300 100%);
    color: #f5e9d7; font-family: 'Plus Jakarta Sans', sans-serif;
}
.rempah-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.2rem, 5vw, 4rem); font-weight: 800; text-align: center;
    background: linear-gradient(120deg, #ffd27a 0%, #ff8c42 25%, #e84e1b 50%, #ff8c42 75%, #ffd27a 100%);
    background-size: 300% auto; -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent; animation: shimmer 7s ease infinite; line-height: 1.1;
}
@keyframes shimmer { 0% { background-position: 0% center; } 100% { background-position: 300% center; } }
.rempah-subtitle {
    text-align: center; color: #c9a06a; font-size: .95rem; letter-spacing: 4px;
    text-transform: uppercase; margin-bottom: 1.8rem;
}
.spice-particles { position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }
.spice-particles span { position: absolute; animation: float3d linear infinite; }
@keyframes float3d {
    0%   { transform: translateY(105vh) rotateY(0deg) scale(.6); opacity: 0; }
    8%   { opacity: .6; }
    92%  { opacity: .4; }
    100% { transform: translateY(-8vh) rotateY(540deg) scale(1.1); opacity: 0; }
}
.glass-card {
    background: rgba(40,22,8,.58); border: 1px solid rgba(255,190,110,.18); border-radius: 20px;
    padding: 1.5rem 1.8rem; backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 20px 55px rgba(0,0,0,.55); transition: transform .4s ease, box-shadow .4s ease;
}
.glass-card:hover { transform: translateY(-5px); box-shadow: 0 30px 65px rgba(255,140,66,.2); }
.flip-scene { perspective: 1400px; }
.flip-card {
    position: relative; width: 100%; height: 360px;
    transform-style: preserve-3d; transition: transform 1.1s cubic-bezier(.2,.8,.2,1); cursor: pointer;
}
.flip-card.flipped { transform: rotateY(180deg); }
.flip-face {
    position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden;
    border-radius: 22px; display: flex; flex-direction: column;
    align-items: center; justify-content: center; padding: 2rem; text-align: center;
}
.flip-front {
    background: radial-gradient(ellipse at 30% 30%, rgba(255,180,80,.14), rgba(140,50,10,.30));
    border: 1px solid rgba(255,180,100,.22);
}
.flip-back {
    transform: rotateY(180deg);
    background: radial-gradient(ellipse at 70% 70%, rgba(20,8,2,.96), rgba(60,30,8,.96));
    border: 1px solid rgba(255,160,80,.35);
}
.flip-emoji { font-size: 4.6rem; animation: bob 3.5s ease-in-out infinite; filter: drop-shadow(0 8px 24px rgba(255,180,80,.5)); }
@keyframes bob { 0%,100% { transform: translateY(0) rotateZ(-5deg) scale(1); } 50% { transform: translateY(-16px) rotateZ(5deg) scale(1.08); } }
.badge { display: inline-block; padding: .18rem .7rem; border-radius: 20px; font-size: .72rem; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; }
.badge-umum   { background: rgba(39,174,96,.25); color: #2ecc71; border: 1px solid rgba(39,174,96,.4); }
.badge-sedang { background: rgba(241,196,15,.2); color: #f1c40f; border: 1px solid rgba(241,196,15,.4); }
.badge-langka { background: rgba(231,76,60,.2); color: #e74c3c; border: 1px solid rgba(231,76,60,.4); }
.tag { display: inline-block; padding: .15rem .6rem; border-radius: 8px; font-size: .7rem; font-weight: 600; margin: .15rem .1rem; background: rgba(255,180,80,.14); color: #ffb366; border: 1px solid rgba(255,180,80,.25); }
.benefit-bar { background: rgba(255,255,255,.07); border-radius: 8px; padding: .45rem .8rem; margin: .25rem 0; border-left: 3px solid #ff8c42; font-size: .84rem; color: #e8dcc7; }
.map-wrapper { background: linear-gradient(160deg, rgba(10,20,35,.95), rgba(5,10,20,.95)); border: 1px solid rgba(255,180,80,.15); border-radius: 20px; padding: 1rem; overflow: hidden; }
.map-label { font-size: 11px; fill: #ffe6c2; font-family: 'Plus Jakarta Sans', sans-serif; }
.map-dot { transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-out infinite; }
@keyframes pulse { 0% { transform: scale(.5); opacity: .9; } 70% { transform: scale(2.8); opacity: 0; } 100% { transform: scale(2.8); opacity: 0; } }
.map-dot-core { animation: core-glow 2.2s ease-in-out infinite; }
@keyframes core-glow { 0%,100% { opacity: 1; } 50% { opacity: .6; } }
.dish-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 1rem; }
.dish-card { background: linear-gradient(145deg, rgba(255,210,122,.08), rgba(120,40,10,.22)); border: 1px solid rgba(255,180,100,.18); border-radius: 18px; padding: 1.1rem; transition: transform .35s ease, box-shadow .35s ease; }
.dish-card:hover { transform: translateY(-6px) scale(1.015); box-shadow: 0 18px 42px rgba(255,140,66,.18); }
.dish-emoji { font-size: 2.2rem; } .dish-name { font-weight: 700; font-size: 1.05rem; color: #ffd9a0; margin: .3rem 0 .15rem; }
.dish-region { font-size: .72rem; color: #c9a36a; letter-spacing: 1.2px; text-transform: uppercase; }
.dish-time { font-size: .72rem; color: #8fa86a; margin-top: .2rem; }
.dish-desc { font-size: .83rem; color: #d8ccb5; line-height: 1.55; margin-top: .5rem; }
.dish-spices { font-size: .78rem; color: #ffb066; margin-top: .45rem; }
.timeline { position: relative; padding-left: 2.2rem; }
.timeline::before { content: ''; position: absolute; left: .6rem; top: 0; bottom: 0; width: 2px; background: linear-gradient(to bottom, #ff8c42, transparent); border-radius: 2px; }
.timeline-item { position: relative; margin-bottom: 1.6rem; }
.timeline-dot { position: absolute; left: -1.9rem; top: .25rem; width: 14px; height: 14px; border-radius: 50%; background: #ff8c42; box-shadow: 0 0 0 4px rgba(255,140,66,.2), 0 0 14px rgba(255,140,66,.5); animation: dot-pulse 2.5s ease infinite; }
@keyframes dot-pulse { 0%,100% { box-shadow: 0 0 0 4px rgba(255,140,66,.2), 0 0 14px rgba(255,140,66,.4); } 50% { box-shadow: 0 0 0 8px rgba(255,140,66,.1), 0 0 24px rgba(255,140,66,.6); } }
.timeline-year { font-size: .78rem; color: #ff8c42; font-weight: 700; letter-spacing: 1px; }
.timeline-title { font-weight: 700; color: #ffd9a0; font-size: .95rem; margin: .1rem 0; }
.timeline-text { font-size: .82rem; color: #c9b898; line-height: 1.55; }
.aroma-chip { display: inline-block; padding: .22rem .75rem; border-radius: 20px; background: rgba(100,200,180,.12); border: 1px solid rgba(100,200,180,.3); color: #80d8c8; font-size: .78rem; margin: .2rem; }
div[data-testid="stSidebar"] { background: linear-gradient(180deg, #1e0f04 0%, #0e0602 100%); border-right: 1px solid rgba(255,180,100,.15); }
.stButton > button { background: linear-gradient(120deg, #e8701a, #c0381a); color: #fff; border: none; border-radius: 14px; font-weight: 700; font-size: .9rem; padding: .55rem 1.8rem; transition: transform .2s, box-shadow .2s; }
.stButton > button:hover { transform: translateY(-2px) scale(1.03); box-shadow: 0 10px 28px rgba(255,140,66,.4); }
h1, h2, h3 { color: #ffd9a0 !important; }
.stTabs [data-baseweb="tab"] { color: #c9a36a !important; }
.stTabs [aria-selected="true"] { color: #ff8c42 !important; border-bottom-color: #ff8c42 !important; }
div[data-testid="metric-container"] { background: rgba(40,22,8,.55); border: 1px solid rgba(255,180,100,.18); border-radius: 14px; padding: .8rem; }
</style>
"""

PARTICLE_EMOJIS = ["🌶️","🌿","🧄","🧅","🌰","🫚","🍃","🌱","🪵","🌸","⚫","🟫","💚","🤍","🔴","⚪","🌾","🫘"]

def _poly_path(pts):
    pts_px = [_project(lat, lon) for lat, lon in pts]
    return "M" + " L".join(f"{x},{y}" for x, y in pts_px) + " Z"

# Outline pulau dalam koordinat lat/lon asli Bumi — diproyeksikan _project(),
# sehingga bentuk & posisinya proporsional seperti peta Indonesia sungguhan.
_ISLAND_POLYGONS = [
    # SUMATERA — memanjang diagonal Barat-Laut -> Tenggara
    [(5.9,95.3),(4.6,97.8),(3.2,99.2),(1.6,100.5),(0.4,101.1),(-1.0,102.3),
     (-2.4,102.5),(-3.7,102.6),(-4.8,103.6),(-5.9,104.4),(-5.6,105.7),
     (-4.4,105.6),(-3.2,104.2),(-2.0,102.9),(-0.9,101.9),(0.6,100.9),
     (2.2,99.6),(4.0,98.2),(5.2,96.6)],
    # JAWA — memanjang Barat -> Timur
    [(-5.9,105.8),(-6.4,106.8),(-6.6,108.0),(-6.9,109.4),(-6.9,110.5),
     (-7.3,111.5),(-7.4,112.7),(-7.8,113.6),(-8.2,114.5),(-8.6,114.4),
     (-8.3,113.3),(-7.8,112.2),(-7.6,111.0),(-7.1,109.6),(-6.8,108.3),
     (-6.3,107.3),(-5.6,106.2)],
    # KALIMANTAN — pulau besar megabiodiversitas
    [(2.0,109.5),(3.2,110.5),(4.1,112.1),(4.5,114.2),(4.4,116.1),(3.6,117.8),
     (2.4,117.4),(1.4,118.2),(0.6,117.6),(0.2,117.9),(-0.9,117.3),
     (-2.4,116.3),(-3.5,115.0),(-3.6,114.0),(-2.6,113.1),(-1.4,112.6),
     (0.0,111.1),(1.2,109.9)],
    # SULAWESI — lengan utara
    [(1.7,125.1),(1.3,124.4),(0.6,123.2),(0.2,121.8),(-0.5,120.6),(-1.1,120.7),
     (-0.7,121.9),(0.0,123.2),(0.9,124.9)],
    # SULAWESI — badan tengah + lengan timur
    [(0.1,120.8),(-0.6,120.4),(-1.3,120.9),(-1.6,121.7),(-1.1,122.2),
     (-1.7,122.6),(-2.5,122.9),(-2.9,123.3),(-2.4,123.7),(-1.3,123.1),
     (-0.6,122.4),(0.2,121.6)],
    # SULAWESI — leher utara-badan
    [(0.3,121.2),(0.7,121.4),(0.5,122.1),(0.0,121.9)],
    # SULAWESI — badan selatan + lengan tenggara
    [(-1.1,122.1),(-2.3,122.1),(-3.5,120.9),(-4.7,120.4),(-5.6,120.3),
     (-5.8,119.3),(-5.0,119.5),(-3.8,119.9),(-2.6,120.3),(-1.6,121.2)],
    # PAPUA — kepala burung di Barat + badan di Timur
    [(0.4,132.9),(-0.5,132.0),(-1.5,131.0),(-2.5,130.0),(-3.0,128.5),
     (-2.5,128.0),(-1.4,129.2),(-0.4,130.3),(0.6,131.5),(1.3,132.2),
     (1.7,133.1),(2.0,134.1),(1.4,135.0),(-0.2,135.6),(-1.6,136.5),
     (-2.6,138.0),(-3.2,139.0),(-4.3,138.6),(-3.6,137.4),(-2.5,136.0),
     (-1.5,134.5),(-0.5,133.6)],
    # BALI
    [(-8.15,114.9),(-8.25,115.05),(-8.35,115.25),(-8.45,115.2),(-8.4,115.0),
     (-8.3,114.7),(-8.2,114.6)],
    # LOMBOK
    [(-8.5,116.0),(-8.7,116.3),(-8.8,116.65),(-8.6,116.75),(-8.45,116.4)],
    # SUMBAWA
    [(-8.2,116.8),(-8.6,117.2),(-8.9,118.0),(-8.5,118.7),(-8.2,118.2),(-8.1,117.4)],
    # FLORES
    [(-8.3,119.8),(-8.6,120.4),(-8.8,121.2),(-8.4,121.65),(-8.2,120.8),(-8.15,120.0)],
    # SUMBA
    [(-9.4,119.6),(-9.8,120.3),(-9.4,120.8),(-9.1,120.6),(-9.2,120.0)],
    # TIMOR — diagonal Barat-Daya -> Timur-Laut
    [(-9.3,123.6),(-9.6,124.4),(-9.0,125.2),(-8.4,125.2),(-8.3,124.6),(-8.8,124.2)],
    # HALMAHERA — bentuk huruf K
    [(1.6,128.1),(1.2,127.6),(0.6,127.5),(0.4,128.1),(-0.4,128.4),
     (-0.7,127.7),(-1.0,128.0),(-0.5,128.85),(0.5,128.45),(1.2,128.6)],
    # SERAM
    [(-2.9,127.8),(-3.2,128.7),(-3.0,130.5),(-2.65,130.4),(-2.8,129.4),(-2.8,128.4)],
    # BURU
    [(-3.1,126.0),(-3.5,126.2),(-3.4,126.9),(-3.0,126.9),(-2.9,126.3)],
]

# Pulau kecil (titik pantulan): lat, lon, radius(px)
_ISLAND_DOTS = [
    (0.6,97.9,3.2),      # Nias
    (-2.5,99.2,3.0),     # Siberut/Mentawai
    (-1.2,98.6,2.2),     # Pagai
    (0.5,102.5,2.4),     # Batam/Bintan
    (-0.9,109.9,2.6),    # Natuna
    (-2.1,106.1,4.0),    # Bangka
    (-2.9,107.9,4.0),    # Belitung
    (-5.8,112.6,2.8),    # Bawean
    (-6.9,115.5,2.4),    # Kangean
    (-5.6,132.8,2.8),    # Waigeo
    (-4.1,135.5,2.6),    # Yapen
    (0.2,127.3,2.2),     # Morotai
    (-3.4,125.5,2.0),    # Wetar
    (-8.3,122.7,2.4),    # Alor
    (-7.0,124.0,2.0),    # Pantar
]

_ISLAND_LABELS = [
    ("SUMATERA", 0.4, 101.3), ("KALIMANTAN", 0.5, 114.2),
    ("JAWA", -7.3, 110.3), ("SULAWESI", -0.9, 121.5),
    ("PAPUA", -3.7, 136.5),
]

def _islands_svg():
    parts = []
    for pts in _ISLAND_POLYGONS:
        parts.append(
            f'<path d="{_poly_path(pts)}" fill="url(#land)" stroke="#8fd8a8" '
            f'stroke-width="1" stroke-linejoin="round" opacity="0.95"/>'
        )
    for lat, lon, r in _ISLAND_DOTS:
        x, y = _project(lat, lon)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#land)" stroke="#8fd8a8" stroke-width="0.6" opacity="0.95"/>')
    for label, lat, lon in _ISLAND_LABELS:
        x, y = _project(lat, lon)
        parts.append(
            f'<text x="{x}" y="{y}" text-anchor="middle" style="font-size:12px;'
            f'fill:rgba(255,235,200,.55);letter-spacing:3px;'
            f"font-family:'Plus Jakarta Sans',sans-serif\">{label}</text>"
        )
    return "".join(parts)

def _project(lat, lon, w=1000, h=320):
    x = (lon - 94.0) / (142.0 - 94.0) * w
    y = (7.0 - lat) / (7.0 - (-12.0)) * h
    return round(x,1), round(y,1)

def _marker_svg(lat, lon, label, color, delay=0):
    x, y = _project(lat, lon)
    return f'<g><circle class="map-dot" cx="{x}" cy="{y}" r="8" fill="{color}" opacity="0.4" style="animation-delay:{delay:.1f}s"/><circle class="map-dot-core" cx="{x}" cy="{y}" r="3.6" fill="{color}" style="animation-delay:{delay:.1f}s"/><text class="map-label" x="{x+9}" y="{y+4}">{label}</text></g>'

def render_indonesia_map(highlight_spice=None):
    dots = []
    if highlight_spice and highlight_spice in SPICE_DATA:
        regions = SPICE_DATA[highlight_spice]["daerah_asal"]
        color   = SPICE_DATA[highlight_spice]["warna_hex"]
        seen = set()
        for i, r in enumerate(regions):
            if r in REGION_COORDS and r not in seen:
                seen.add(r)
                c = REGION_COORDS[r]
                dots.append(_marker_svg(c["lat"], c["lon"], r, color, delay=i*0.3))
    else:
        sample = ["Sumatera Barat","Jawa Tengah","Jawa Timur","Bali","Sulawesi Selatan","Maluku","Sulawesi Utara","Aceh","Lampung","Kalimantan Timur"]
        for i, r in enumerate(sample):
            if r in REGION_COORDS:
                c = REGION_COORDS[r]
                dots.append(_marker_svg(c["lat"], c["lon"], r, "#ff8c42", delay=i*0.25))
    svg = f'<svg viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block"><defs><radialGradient id="sea" cx="50%" cy="50%" r="80%"><stop offset="0%" stop-color="#0d1e30"/><stop offset="100%" stop-color="#040a10"/></radialGradient><linearGradient id="land" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#2e7d4f"/><stop offset="55%" stop-color="#1a5c35"/><stop offset="100%" stop-color="#0f3d22"/></linearGradient><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="1000" height="320" fill="url(#sea)" rx="16"/><text x="500" y="302" text-anchor="middle" fill="rgba(255,220,160,.25)" font-size="11" font-family="Plus Jakarta Sans, sans-serif" letter-spacing="4">PETA REMPAH NUSANTARA</text>{_islands_svg()}<g filter="url(#glow)">{"".join(dots)}</g></svg>'
    st.markdown(f'<div class="map-wrapper">{svg}</div>', unsafe_allow_html=True)

def render_particles():
    import random; random.seed(99)
    spans = []
    for i in range(22):
        left = random.uniform(0,97); size = random.choice(["1.0rem","1.4rem","1.9rem","2.3rem"])
        dur = random.uniform(10,20); delay = random.uniform(0,16)
        em = PARTICLE_EMOJIS[i % len(PARTICLE_EMOJIS)]
        spans.append(f'<span style="left:{left:.1f}%;font-size:{size};animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s">{em}</span>')
    st.markdown(f'<div class="spice-particles">{"".join(spans)}</div>', unsafe_allow_html=True)

def render_header():
    st.markdown('<h1 class="rempah-title">🌶️ RempahLens</h1><p class="rempah-subtitle">AI · Rempah Nusantara · Kuliner Indonesia</p>', unsafe_allow_html=True)

def inject_global_css():
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

def _rarity_badge(r):
    cls = {"Umum":"umum","Sedang":"sedang","Langka":"langka"}.get(r,"umum")
    return f'<span class="badge badge-{cls}">{r}</span>'

def render_spice_flipcard(name, info):
    emoji = info["emoji"]; latin = info["nama_latin"]; rarity = info.get("rarity","Umum")
    kategori = info.get("kategori",""); kandungan = info.get("kandungan_utama","")
    funfact = info.get("fun_fact","")
    manfaat_items = "".join(f'<div class="benefit-bar">✅ {m}</div>' for m in info["manfaat"])
    st.markdown(f'<div class="flip-scene"><div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-face flip-front"><div class="flip-emoji">{emoji}</div><h2 style="color:#ffd9a0;margin:.35rem 0 .15rem;font-family:\'Playfair Display\',serif">{name}</h2><p style="color:#c9a36a;font-size:.82rem;font-style:italic;margin:.1rem 0">{latin}</p><div style="margin:.6rem 0">{_rarity_badge(rarity)}<span class="tag">{kategori}</span></div><p style="color:#8a7a68;font-size:.72rem;margin-top:.8rem">👆 Klik untuk info lengkap</p></div><div class="flip-face flip-back"><h3 style="color:#ff8c42;margin-bottom:.5rem;font-size:1rem">💊 Manfaat Kesehatan</h3>{manfaat_items}<p style="color:#80d8c8;font-size:.77rem;margin-top:.5rem">🧪 {kandungan}</p><p style="color:#c9a36a;font-size:.74rem;margin-top:.45rem">💡 {funfact}</p></div></div></div>', unsafe_allow_html=True)

def render_spice_detail_panel(name, info):
    aroma = info.get("aroma","—"); sejarah = info.get("sejarah","—")
    daerah = " · ".join(info.get("daerah_asal",[])); masakan = ", ".join(info.get("masakan_terkait",[]))
    st.markdown(f'<div class="glass-card"><h3 style="color:#ff8c42;margin-bottom:.7rem">📝 Deskripsi</h3><p style="color:#e0d3bc;line-height:1.75;font-size:.9rem">{info["deskripsi"]}</p><hr style="border-color:rgba(255,180,80,.15);margin:1rem 0"/><div style="display:flex;gap:.4rem;flex-wrap:wrap;margin-bottom:.8rem"><span class="aroma-chip">👃 {aroma}</span>{_rarity_badge(info.get("rarity","Umum"))}<span class="tag">{info.get("kategori","")}</span></div><h3 style="color:#ff8c42;margin-bottom:.5rem">🏝️ Daerah Penghasil</h3><p style="color:#c9b898;font-size:.85rem">{daerah}</p><h3 style="color:#ff8c42;margin:.8rem 0 .5rem">📜 Sejarah Singkat</h3><p style="color:#c9b898;font-size:.84rem;line-height:1.65;font-style:italic">{sejarah}</p><h3 style="color:#ff8c42;margin:.8rem 0 .5rem">🍽️ Masakan Terkait</h3><p style="color:#ffb366;font-size:.85rem">{masakan}</p></div>', unsafe_allow_html=True)

_DIFF_COLOR = {"Mudah":"#2ecc71","Sedang":"#f1c40f","Tinggi":"#e74c3c"}

def render_dish_grid(filter_spice=None):
    items = []
    for n, d in INDONESIAN_DISHES.items():
        if filter_spice and filter_spice not in d.get("rempah_utama",[]):
            continue
        rempah_str = ", ".join(d["rempah_utama"][:5])
        diff = d.get("tingkat_kesulitan","—"); dclr = _DIFF_COLOR.get(diff,"#aaa")
        waktu = d.get("waktu_masak","—")
        items.append(f'<div class="dish-card"><div class="dish-emoji">{d["emoji"]}</div><div class="dish-name">{n}</div><div class="dish-region">📍 {d["asal"]}</div><div class="dish-time">⏱ {waktu} &nbsp;|&nbsp;<span style="color:{dclr}">●</span> {diff}</div><div class="dish-desc">{d["deskripsi"][:115]}…</div><div class="dish-spices">🌿 {rempah_str}…</div></div>')
    if not items:
        st.info("Tidak ada masakan yang menggunakan rempah ini secara langsung.")
        return
    st.markdown(f'<div class="dish-grid">{"".join(items)}</div>', unsafe_allow_html=True)

def render_history_timeline():
    items = []
    for f in SPICE_HISTORY_FACTS:
        items.append(f'<div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">{f["emoji"]} {f["tahun"]}</div><div class="timeline-title">{f["judul"]}</div><div class="timeline-text">{f["cerita"]}</div></div>')
    st.markdown(f'<div class="glass-card"><h3 style="color:#ff8c42;margin-bottom:1.2rem">📜 Sejarah Rempah Indonesia</h3><div class="timeline">{"".join(items)}</div></div>', unsafe_allow_html=True)

def render_stats_row():
    # Baca jumlah kelas dari class_names.txt jika ada
    import os
    cn_path = os.path.join(os.path.dirname(__file__), "..", "models", "class_names.txt")
    if os.path.exists(cn_path):
        with open(cn_path, encoding="utf-8") as f:
            n_class = len([l for l in f if l.strip()])
    else:
        n_class = len(SPICE_DATA)

    col1,col2,col3,col4 = st.columns(4)
    with col1: st.metric("🌶️ Rempah Dikenali", f"{n_class}")
    with col2: st.metric("🍽️ Resep Masakan", f"{len(INDONESIAN_DISHES)}")
    with col3: st.metric("🗺️ Provinsi Dipetakan", "29")
    with col4: st.metric("📜 Fakta Sejarah", f"{len(SPICE_HISTORY_FACTS)}")
