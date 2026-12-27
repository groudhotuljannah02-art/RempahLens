"""
theme.py — Design System RempahLens v5 "Arsip Nusantara"
Fase 2: integrasi aset budaya nyata (Wikimedia Commons, CC BY-SA).

Lapisan visual tiap halaman:
  foto rempah asli (focal) → tekstur kertas/tenun → pola batik kontras → konten.
Aset dimuat dari assets/heritage/ lokal (file:// URI); fallback CDN Wikimedia.
"""

import pathlib

ROOT   = pathlib.Path(__file__).parent.parent.parent
ASSETS = ROOT / "assets" / "heritage"

# ── CDN fallback (thumb Wikimedia 1600px) ─────────────────────────────────────
_CDN = "https://upload.wikimedia.org/wikipedia/commons/thumb"
CDN_FALLBACK = {
    "spices/bumbu_rempah_indonesia.jpg": f"{_CDN}/c/cd/Bumbu_dan_Rempah-rempah_Indonesia.jpg/1600px-Bumbu_dan_Rempah-rempah_Indonesia.jpg",
    "spices/rempah_bali.jpg":             f"{_CDN}/4/4b/Common_Spices_in_Bali%2C_Indonesia.jpg/1600px-Common_Spices_in_Bali%2C_Indonesia.jpg",
    "spices/cengkeh_closeup.jpg":         f"{_CDN}/e/ed/Clove_close_up.jpg/1600px-Clove_close_up.jpg",
    "spices/lada_hitam.jpg":               f"{_CDN}/5/57/Black_Pepper_%28Piper_nigrum%29.jpg/1600px-Black_Pepper_%28Piper_nigrum%29.jpg",
    "photography/pengeringan_pala.jpg":   f"{_CDN}/a/aa/Drying_nutmeg.jpg/1600px-Drying_nutmeg.jpg",
    "photography/pengrajin_batik.jpg":    f"{_CDN}/8/85/Pengrajin_batik_Trusmi_01.jpg/1600px-Pengrajin_batik_Trusmi_01.jpg",
    "photography/banda_neira.jpg":        f"{_CDN}/2/25/Banda%2C_KITLV_37C204.tiff/lossy-page1-1600px-Banda%2C_KITLV_37C204.tiff.jpg",
    "textiles/tenun_sasak.jpg":           f"{_CDN}/3/39/Traditional_sasak_weaving.jpg/1600px-Traditional_sasak_weaving.jpg",
    "patterns/batik_cap_blok.jpg":        f"{_CDN}/c/ca/Selection_of_Tjap_printing_blocks_with_traditional_Batik_patterns.jpg/1600px-Selection_of_Tjap_printing_blocks_with_traditional_Batik_patterns.jpg",
    "wood_carving/ukiran_jepara.jpg":     f"{_CDN}/8/85/Pengrajin_batik_Trusmi_01.jpg/1600px-Pengrajin_batik_Trusmi_01.jpg",
}


def asset(rel: str) -> str:
    """URI aset: file:// lokal bila ada, selain itu CDN Wikimedia."""
    p = ASSETS / rel
    if p.exists():
        try:
            return p.as_uri()
        except Exception:
            pass
    return CDN_FALLBACK.get(rel, "")


# ── Google Fonts ──────────────────────────────────────────────────────────────
GOOGLE_FONTS = (
    "@import url('https://fonts.googleapis.com/css2?"
    "family=Playfair+Display:ital,wght@0,400;0,600;0,700;0,800;1,400;1,600&"
    "family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&"
    "family=Plus+Jakarta+Sans:wght@300;400;500;600;700&"
    "family=IM+Fell+English:ital@0;1&display=swap');"
)

# ── SVG Patterns inline — opacity nyata (bukan 5–9% samar) ───────────────────

# Kawung — 4 elips; stroke 1.4px opacity .28 → terlihat jelas di latar gelap
_KAWUNG = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='52' height='52'%3E"
    "%3Cellipse cx='26' cy='13' rx='10' ry='11' fill='none' stroke='%23C5A46D' stroke-width='1.4' stroke-opacity='0.28'/%3E"
    "%3Cellipse cx='26' cy='39' rx='10' ry='11' fill='none' stroke='%23C5A46D' stroke-width='1.4' stroke-opacity='0.28'/%3E"
    "%3Cellipse cx='13' cy='26' rx='11' ry='10' fill='none' stroke='%23C5A46D' stroke-width='1.4' stroke-opacity='0.28'/%3E"
    "%3Cellipse cx='39' cy='26' rx='11' ry='10' fill='none' stroke='%23C5A46D' stroke-width='1.4' stroke-opacity='0.28'/%3E"
    "%3Ccircle cx='26' cy='26' r='3.5' fill='none' stroke='%23C5A46D' stroke-width='1' stroke-opacity='0.22'/%3E"
    "%3C/svg%3E"
)

# Parang — diagonal tajam; opacity .22
_PARANG = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='44' height='44'%3E"
    "%3Cpath d='M0,44 L44,0' stroke='%23C5A46D' stroke-width='1.2' stroke-opacity='0.22'/%3E"
    "%3Cpath d='M-11,44 L33,0' stroke='%23C5A46D' stroke-width='0.7' stroke-opacity='0.14'/%3E"
    "%3Cpath d='M11,44 L55,0' stroke='%23C5A46D' stroke-width='0.7' stroke-opacity='0.14'/%3E"
    "%3Cpath d='M5,44 L44,8' stroke='%238B6914' stroke-width='0.6' stroke-opacity='0.16'/%3E"
    "%3C/svg%3E"
)

# Teak grain — serat kayu horizontal halus; opacity .18
_TEAK = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='80'%3E"
    "%3Cpath d='M0,0 Q40,6 80,0' stroke='%2373513B' stroke-width='1' fill='none' stroke-opacity='0.18'/%3E"
    "%3Cpath d='M0,20 Q40,26 80,20' stroke='%2373513B' stroke-width='0.8' fill='none' stroke-opacity='0.15'/%3E"
    "%3Cpath d='M0,40 Q40,46 80,40' stroke='%2373513B' stroke-width='1' fill='none' stroke-opacity='0.18'/%3E"
    "%3Cpath d='M0,60 Q40,66 80,60' stroke='%2373513B' stroke-width='0.8' fill='none' stroke-opacity='0.15'/%3E"
    "%3Cpath d='M0,80 Q40,86 80,80' stroke='%2373513B' stroke-width='1' fill='none' stroke-opacity='0.18'/%3E"
    "%3C/svg%3E"
)

# Kertas arsip — noise titik krem; opacity .12
_KERTAS = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60'%3E"
    "%3Ccircle cx='10' cy='10' r='0.6' fill='%23C5A46D' fill-opacity='0.18'/%3E"
    "%3Ccircle cx='30' cy='5' r='0.5' fill='%23C5A46D' fill-opacity='0.14'/%3E"
    "%3Ccircle cx='50' cy='20' r='0.6' fill='%23C5A46D' fill-opacity='0.16'/%3E"
    "%3Ccircle cx='5' cy='40' r='0.5' fill='%23C5A46D' fill-opacity='0.14'/%3E"
    "%3Ccircle cx='45' cy='50' r='0.6' fill='%23C5A46D' fill-opacity='0.18'/%3E"
    "%3Ccircle cx='20' cy='55' r='0.5' fill='%23C5A46D' fill-opacity='0.14'/%3E"
    "%3Ccircle cx='55' cy='35' r='0.5' fill='%23C5A46D' fill-opacity='0.14'/%3E"
    "%3C/svg%3E"
)

# Tenun grid — silang horizontal/vertikal terinspirasi kain tenun
_TENUN = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20'%3E"
    "%3Cline x1='0' y1='10' x2='20' y2='10' stroke='%23C5A46D' stroke-width='0.6' stroke-opacity='0.18'/%3E"
    "%3Cline x1='10' y1='0' x2='10' y2='20' stroke='%23C5A46D' stroke-width='0.6' stroke-opacity='0.14'/%3E"
    "%3Crect x='8' y='8' width='4' height='4' fill='%23C5A46D' fill-opacity='0.07'/%3E"
    "%3C/svg%3E"
)

# ── CSS utama ─────────────────────────────────────────────────────────────────
CSS = GOOGLE_FONTS + """
/* ============================================================
   BASE & RESET
   ============================================================ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    transition-duration: .01ms !important;
  }
}

/* Background dasar — hitam hangat; foto masuk di hero via pseudo */
.stApp {
    background-color: #17140F;
    color: #EDE2CF;
    font-family: 'Plus Jakarta Sans', sans-serif;
    min-height: 100vh;
}

.block-container {
    max-width: 1320px !important;
    padding: 0 2rem 6rem !important;
    padding-top: 1rem !important;
}

/* ============================================================
   TIPOGRAFI EDITORIAL
   ============================================================ */
h1, h2, h3, h4 { color: #EDE2CF !important; }
h1, h2 { font-family: 'Playfair Display', serif !important; }
h3     { font-family: 'Plus Jakarta Sans', sans-serif !important; font-weight: 600; }
p      { line-height: 1.72; color: #CCBEA4; }

.rl-hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.8rem, 5.5vw, 5rem);
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -.6px;
    color: #EDE2CF;
    margin: 0;
    text-shadow: 0 2px 32px rgba(0,0,0,.7);
}
.rl-hero-title .gold {
    background: linear-gradient(135deg, #E8C87A 0%, #C5A46D 50%, #A07840 100%);
    -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent;
}

.rl-section-label {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: .72rem; font-weight: 700;
    letter-spacing: 5px; text-transform: uppercase;
    color: #C5A46D; margin-bottom: .5rem;
}
.rl-section-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(1.6rem, 3vw, 2.6rem); font-weight: 700;
    color: #EDE2CF; margin: 0 0 1.4rem; line-height: 1.2;
}
.rl-editorial {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.3rem; font-style: italic;
    color: #C5A46D; letter-spacing: .5px;
}
.rl-manuscript {
    font-family: 'IM Fell English', serif;
    font-size: 1rem; font-style: italic;
    color: rgba(197,164,109,.75); letter-spacing: .3px; line-height: 1.8;
}

/* ============================================================
   HERO — lapisan gradient + tekstur kawung (CSS murni)
   ============================================================ */
.rl-hero {
    position: relative;
    min-height: 92vh;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    text-align: center;
    padding: 6rem 2rem 5rem;
    overflow: hidden;
    margin-bottom: 0;
    isolation: isolate;
    background:
        radial-gradient(ellipse 80% 50% at 50% 0%,
            rgba(197,164,109,.35) 0%, rgba(139,105,20,.18) 40%, rgba(23,20,15,0) 70%),
        radial-gradient(ellipse 60% 40% at 10% 85%,
            rgba(139,80,30,.32) 0%, rgba(23,20,15,0) 65%),
        radial-gradient(ellipse 50% 35% at 90% 75%,
            rgba(80,105,55,.22) 0%, rgba(23,20,15,0) 65%),
        linear-gradient(170deg, #2A1E0C 0%, #1D1609 40%, #120E08 100%);
    border-bottom: 2px solid rgba(197,164,109,.30);
    box-shadow: inset 0 -80px 120px rgba(23,20,15,.8);
}

/* Pola kawung di atas gradient — motif budaya terlihat jelas */
.rl-hero-pattern {
    position: absolute; inset: 0; z-index: 1;
    background-image: url("KAWUNG_URL");
    background-repeat: repeat;
    opacity: .45;
    pointer-events: none;
}

/* Vignette tepi hero — kedalaman arsip */
.rl-hero-pattern::after {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(ellipse 90% 80% at 50% 45%,
        rgba(23,20,15,0) 40%, rgba(18,14,8,.55) 100%);
}

.rl-hero > * { position: relative; z-index: 2; }

.rl-hero-eyebrow {
    display: inline-block;
    font-size: .72rem; font-weight: 700;
    letter-spacing: 6px; text-transform: uppercase;
    color: #C5A46D; margin-bottom: 1.6rem;
    border: 1px solid rgba(197,164,109,.35);
    padding: .35rem 1.4rem; border-radius: 50px;
    background: rgba(17,10,4,.55);
    animation: fadeUp .7s ease both;
}
.rl-hero-desc {
    max-width: 600px; margin: 1.8rem auto 2.6rem;
    color: rgba(237,226,207,.82); font-size: 1.05rem; line-height: 1.75;
    animation: fadeUp .7s .3s ease both;
    text-shadow: 0 1px 8px rgba(0,0,0,.6);
}

/* Garis bawah hero — transisi ke konten */
.rl-hero-bottom {
    position: absolute; bottom: 0; left: 0; right: 0; height: 160px; z-index: 1;
    background: linear-gradient(to bottom, transparent, #17140F);
    pointer-events: none;
}

/* ============================================================
   SECTION BACKGROUNDS — tiap section berbeda karakter
   ============================================================ */

/* Kertas arsip krem — Ensiklopedia & Herbarium */
.rl-bg-parchment {
    background:
        linear-gradient(160deg, rgba(139,105,20,.10) 0%, rgba(23,20,15,0) 60%,
                         rgba(115,81,59,.08) 100%),
        rgba(30,22,10,.92);
    border-radius: 20px; padding: 2.4rem;
    border: 1px solid rgba(197,164,109,.18);
    border-top: 2px solid rgba(197,164,109,.35);
    position: relative; overflow: hidden;
}
.rl-bg-parchment::before {
    content: '';
    position: absolute; inset: 0;
    background-image: url("KERTAS_URL");
    background-repeat: repeat; opacity: 1;
    pointer-events: none; border-radius: 20px;
}

/* Kayu teak gelap — Sejarah & Museum */
.rl-bg-teak {
    background: linear-gradient(to bottom, rgba(44,32,16,.88), rgba(17,10,4,.97));
    border-radius: 20px; padding: 2.4rem;
    border: 1px solid rgba(115,81,59,.4);
    position: relative; overflow: hidden;
}
.rl-bg-teak::before {
    content: '';
    position: absolute; inset: 0;
    background-image: url("TEAK_URL");
    background-repeat: repeat; opacity: 1;
    pointer-events: none; border-radius: 20px;
}

/* Batik parang — Kuliner & section dinamis */
.rl-bg-batik {
    background: linear-gradient(135deg, rgba(64,84,59,.14) 0%, rgba(23,20,15,0) 50%,
                rgba(115,81,59,.10) 100%);
    border-radius: 20px; padding: 2.4rem;
    border: 1px solid rgba(197,164,109,.14);
    position: relative; overflow: hidden;
}
.rl-bg-batik::before {
    content: '';
    position: absolute; inset: 0;
    background-image: url("PARANG_URL");
    background-repeat: repeat; opacity: .9;
    pointer-events: none; border-radius: 20px;
}

/* Tenun grid — Peta & statistik */
.rl-bg-tenun {
    background: rgba(30,20,8,.75);
    border-radius: 20px; padding: 2rem;
    border: 1px solid rgba(197,164,109,.2);
    position: relative; overflow: hidden;
}
.rl-bg-tenun::before {
    content: '';
    position: absolute; inset: 0;
    background-image: url("TENUN_URL");
    background-repeat: repeat; opacity: 1;
    pointer-events: none; border-radius: 20px;
}

/* ============================================================
   BINGKAI FOTO BUDAYA — heritage photo frame
   ============================================================ */
.rl-photo-frame {
    position: relative;
    border-radius: 4px;
    overflow: hidden;
}
.rl-photo-frame::before {
    content: '';
    position: absolute; inset: 8px; z-index: 2;
    border: 1px solid rgba(197,164,109,.35);
    border-radius: 2px; pointer-events: none;
}
.rl-photo-frame::after {
    content: '';
    position: absolute; inset: 0; z-index: 1;
    background: linear-gradient(to bottom,
        rgba(17,10,4,0) 55%,
        rgba(17,10,4,.7) 100%);
    pointer-events: none;
}
.rl-photo-frame img {
    width: 100%; display: block;
    filter: sepia(.12) contrast(1.06) saturate(.92);
    transition: filter .5s ease, transform .6s ease;
}
.rl-photo-frame:hover img {
    filter: sepia(.04) contrast(1.08) saturate(1.05);
    transform: scale(1.025);
}
.rl-photo-caption {
    position: absolute; bottom: 0; left: 0; right: 0; z-index: 3;
    padding: .5rem .8rem;
    font-family: 'IM Fell English', serif;
    font-size: .72rem; font-style: italic;
    color: rgba(237,226,207,.7);
    background: linear-gradient(transparent, rgba(17,10,4,.8));
}

/* ============================================================
   ORNAMEN PEMISAH — tajam dan terlihat
   ============================================================ */
.rl-divider {
    display: flex; align-items: center; gap: 1rem;
    margin: 1rem auto 2.6rem; max-width: 480px; justify-content: center;
}
.rl-divider::before, .rl-divider::after {
    content: ''; flex: 1; height: 1px;
    background: linear-gradient(to right, transparent, rgba(197,164,109,.5), transparent);
}
.rl-divider-icon { color: #C5A46D; font-size: .9rem; letter-spacing: 6px; }

/* Ornamen garis emas berganda — terlihat, bukan bayangan */
.rl-gold-rule {
    border: none; height: 1px;
    background: linear-gradient(to right,
        transparent,
        rgba(197,164,109,.6) 20%,
        rgba(232,200,122,.85) 50%,
        rgba(197,164,109,.6) 80%,
        transparent);
    margin: 2.5rem 0; position: relative;
}
.rl-gold-rule::after {
    content: '◆';
    position: absolute; top: 50%; left: 50%;
    transform: translate(-50%, -50%);
    color: #C5A46D; font-size: .65rem;
    background: #17140F; padding: 0 .6rem;
}

/* Section divider bergaya arsip museum — dua garis + ornamen tengah */
.rl-museum-rule {
    display: flex; align-items: center; gap: .8rem;
    margin: 2rem 0 3rem;
}
.rl-museum-rule::before, .rl-museum-rule::after {
    content: ''; flex: 1; height: 1px;
    background: rgba(197,164,109,.3);
}
.rl-museum-rule-label {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: .64rem; font-weight: 700; letter-spacing: 5px;
    text-transform: uppercase; color: rgba(197,164,109,.55);
    white-space: nowrap;
}

/* Ornament divider dengan glyph */
.rl-ornament-divider {
    text-align: center; margin: 1.8rem 0 2.8rem;
    position: relative; color: rgba(197,164,109,.6);
    font-size: .8rem; letter-spacing: 8px;
}
.rl-ornament-divider::before, .rl-ornament-divider::after {
    content: ''; position: absolute; top: 50%; width: 28%; height: 1px;
}
.rl-ornament-divider::before { left: 6%;  background: linear-gradient(to right, transparent, rgba(197,164,109,.45)); }
.rl-ornament-divider::after  { right: 6%; background: linear-gradient(to left, transparent, rgba(197,164,109,.45)); }

/* ============================================================
   BINGKAI UKIRAN — border ornamen ukiran kayu
   ============================================================ */
.rl-carved-frame {
    position: relative;
    border: 1px solid rgba(197,164,109,.3);
    border-radius: 12px;
    padding: 2rem;
}
.rl-carved-frame::before {
    content: '';
    position: absolute; top: 5px; left: 5px; right: 5px; bottom: 5px;
    border: 1px solid rgba(197,164,109,.14);
    border-radius: 9px; pointer-events: none;
}
/* Ornamen sudut — 4 sudut ukiran */
.rl-carved-frame::after {
    content: '◆';
    position: absolute; top: -6px; left: 50%;
    transform: translateX(-50%);
    color: #C5A46D; font-size: .6rem;
    background: #17140F; padding: 0 .4rem;
}

/* ============================================================
   HERITAGE CARD — kartu museum dengan pola kawung
   ============================================================ */
.rl-heritage-card {
    background: linear-gradient(135deg, rgba(41,32,22,.88) 0%, rgba(23,20,15,.97) 100%);
    border: 1px solid rgba(197,164,109,.25);
    border-radius: 20px; padding: 1.8rem;
    position: relative; overflow: hidden;
}
.rl-heritage-card::before {
    content: '';
    position: absolute; inset: 0;
    background-image: url("KAWUNG_URL");
    background-repeat: repeat; opacity: .45;
    pointer-events: none; border-radius: 20px;
}
.rl-heritage-card::after {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(to right,
        transparent, #C5A46D 30%, #E8C87A 50%, #C5A46D 70%, transparent);
}

/* ============================================================
   HERBARIUM FRAME — Ensiklopedia
   ============================================================ */
.rl-herbarium-frame {
    border: 1px solid rgba(197,164,109,.28);
    border-radius: 16px; padding: 1.6rem;
    background: linear-gradient(135deg, rgba(44,32,16,.75), rgba(23,20,15,.92));
    position: relative;
}
.rl-herbarium-frame::before {
    content: '';
    position: absolute; top: 7px; left: 7px; right: 7px; bottom: 7px;
    border: 1px solid rgba(197,164,109,.12);
    border-radius: 10px; pointer-events: none;
}
.rl-herbarium-label {
    font-family: 'IM Fell English', serif;
    font-size: .82rem; font-style: italic;
    color: rgba(197,164,109,.7); letter-spacing: .5px;
    text-align: center; margin-top: .8rem;
    border-top: 1px solid rgba(197,164,109,.18);
    padding-top: .6rem;
}

/* ============================================================
   BUTTONS
   ============================================================ */
.stButton > button {
    background: linear-gradient(135deg, #C5A46D, #9A6B30) !important;
    color: #17140F !important; border: none !important;
    border-radius: 50px !important; font-weight: 700 !important;
    font-size: .88rem !important; padding: .65rem 1.8rem !important;
    transition: all .3s ease !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 28px rgba(197,164,109,.35) !important;
    filter: brightness(1.1) !important;
}
.stButton > button[kind="secondary"] {
    background: transparent !important;
    color: #C5A46D !important;
    border: 1.5px solid rgba(197,164,109,.4) !important;
}

/* ============================================================
   TOPBAR — brand + st.button satu baris
   ============================================================ */
.rl-topbar-brand {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem; font-weight: 700;
    color: #C5A46D; white-space: nowrap;
    letter-spacing: .5px; padding: .55rem 0;
    display: flex; align-items: center;
}
.rl-topbar-rule {
    border: none; height: 1px; margin: 0 0 1.5rem;
    background: linear-gradient(to right,
        transparent,
        rgba(197,164,109,.3) 20%,
        rgba(197,164,109,.3) 80%,
        transparent);
}
div[data-testid="stHorizontalBlock"]:first-of-type {
    background: rgba(17,12,7,.97);
    padding: .3rem 0; margin: 0 -2rem 0;
    border-bottom: 1px solid rgba(197,164,109,.2);
    backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
}

/* ============================================================
   SIDEBAR — navigasi mobile
   ============================================================ */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1A1208 0%, #120E08 100%) !important;
    border-right: 1px solid rgba(197,164,109,.25) !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    border: 1px solid rgba(197,164,109,.2) !important;
    color: rgba(237,226,207,.75) !important;
    border-radius: 10px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: .88rem !important; font-weight: 500 !important;
    padding: .55rem 1rem !important;
    transition: all .2s ease !important;
    text-align: left !important;
    margin-bottom: .3rem !important;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(197,164,109,.12) !important;
    border-color: rgba(197,164,109,.45) !important;
    color: #EDE2CF !important;
}
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #C5A46D, #A07840) !important;
    border-color: #C5A46D !important;
    color: #17140F !important;
    font-weight: 700 !important;
}
/* Tombol expand sidebar (hamburger) — jadikan lebih terlihat di mobile */
button[data-testid="collapsedControl"] {
    background: rgba(197,164,109,.15) !important;
    border: 1px solid rgba(197,164,109,.35) !important;
    border-radius: 8px !important;
    color: #C5A46D !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button {
    background: transparent !important;
    color: rgba(237,226,207,.65) !important;
    border: 1px solid transparent !important;
    border-radius: 50px !important;
    font-size: .72rem !important; font-weight: 600 !important;
    letter-spacing: .8px !important; text-transform: uppercase !important;
    padding: .32rem .4rem !important;
    transition: all .2s ease !important; box-shadow: none !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button:hover {
    background: rgba(197,164,109,.12) !important;
    color: #EDE2CF !important;
    border-color: rgba(197,164,109,.3) !important;
    transform: none !important; box-shadow: none !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"] {
    background: #C5A46D !important;
    color: #17140F !important;
    border-color: #C5A46D !important;
    font-weight: 700 !important; box-shadow: none !important; transform: none !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"]:hover {
    filter: brightness(1.08) !important; transform: none !important; box-shadow: none !important;
}
.rl-mobile-nav { display: none; }

/* ============================================================
   CARDS
   ============================================================ */
.rl-card {
    background: rgba(44,32,16,.72);
    border: 1px solid rgba(197,164,109,.2);
    border-radius: 20px; padding: 1.6rem 1.8rem;
    box-shadow: 0 20px 50px rgba(0,0,0,.45);
    transition: transform .4s ease, box-shadow .4s ease;
    position: relative; overflow: hidden;
}
.rl-card::after {
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(to right, transparent, rgba(197,164,109,.35), transparent);
}
.rl-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 30px 60px rgba(197,164,109,.18);
}

/* Stats card */
.rl-stat-card {
    background: rgba(44,32,16,.72);
    border: 1px solid rgba(197,164,109,.25);
    border-top: 2px solid rgba(197,164,109,.55);
    border-radius: 16px; padding: 2rem 1.2rem 1.8rem; text-align: center;
    position: relative; overflow: hidden;
    transition: transform .3s ease, box-shadow .3s ease;
    min-height: 160px;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
}
.rl-stat-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 16px 40px rgba(197,164,109,.16);
    border-color: rgba(197,164,109,.38);
}
.rl-stat-card::before {
    content: ''; position: absolute; inset: 0;
    background-image: url("KAWUNG_URL");
    background-repeat: repeat; opacity: .35; pointer-events: none;
}
.rl-stat-number {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem; font-weight: 800;
    background: linear-gradient(135deg, #E8C87A, #C5A46D);
    -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1; position: relative;
}
.rl-stat-label {
    font-size: .78rem; color: rgba(197,164,109,.85);
    letter-spacing: 2px; text-transform: uppercase;
    margin-top: .4rem; font-weight: 600; position: relative;
}

/* ============================================================
   SPICE CARDS
   ============================================================ */
.rl-spice-card {
    background: rgba(44,32,16,.68);
    border: 1px solid rgba(197,164,109,.18);
    border-radius: 18px; overflow: visible;
    transition: transform .35s ease, box-shadow .35s ease;
    cursor: pointer; height: auto;
    position: relative;
}
.rl-spice-card::after {
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(to right, transparent, rgba(197,164,109,.25), transparent);
}
.rl-spice-card:hover {
    transform: translateY(-8px) scale(1.015);
    box-shadow: 0 22px 48px rgba(197,164,109,.22);
    border-color: rgba(197,164,109,.4);
}
.rl-spice-img {
    width: 100%; height: 200px; object-fit: cover; display: block;
    filter: sepia(.08) saturate(.92) brightness(.88);
    transition: filter .4s ease;
    border-radius: 18px 18px 0 0;
}
.rl-spice-card:hover .rl-spice-img {
    filter: sepia(.02) saturate(1.08) brightness(.98);
}
.rl-spice-img-ph {
    width: 100%; height: 200px;
    background: linear-gradient(145deg, #2c2010, #1c1509);
    display: flex; align-items: center; justify-content: center;
    color: rgba(197,164,109,.35); font-size: 2.4rem;
    border-radius: 18px 18px 0 0;
}
.rl-spice-body { padding: 1.1rem 1.2rem 1.3rem; height: auto; overflow: visible; }
.rl-spice-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.08rem; font-weight: 700; color: #EDE2CF;
    margin: 0 0 .2rem;
    white-space: normal; overflow-wrap: break-word;
}
.rl-spice-latin {
    font-size: .78rem; color: #9A7A50; font-style: italic; margin: 0 0 .6rem;
    white-space: normal; overflow: visible;
}
.rl-spice-cat {
    display: inline-block; padding: .18rem .7rem; border-radius: 20px;
    font-size: .68rem; font-weight: 700; letter-spacing: .5px; text-transform: uppercase;
    background: rgba(197,164,109,.14); color: #C5A46D;
    border: 1px solid rgba(197,164,109,.28);
}

/* ============================================================
   BADGES
   ============================================================ */
.badge {
    display: inline-block; padding: .18rem .72rem; border-radius: 20px;
    font-size: .68rem; font-weight: 700; letter-spacing: .8px;
    text-transform: uppercase; margin: .1rem;
}
.badge-verified   { background: rgba(39,174,96,.18);  color: #2ecc71; border: 1px solid rgba(39,174,96,.35); }
.badge-unverified { background: rgba(243,156,18,.15); color: #E8A020; border: 1px solid rgba(243,156,18,.35); }
.badge-negative   { background: rgba(145,77,50,.18);  color: #E07050; border: 1px solid rgba(145,77,50,.35); }
.badge-cat        { background: rgba(197,164,109,.14); color: #C5A46D; border: 1px solid rgba(197,164,109,.28); }

/* ============================================================
   DISH CARDS
   ============================================================ */
.rl-dish-card {
    background: rgba(44,32,16,.62);
    border: 1px solid rgba(197,164,109,.16);
    border-radius: 18px; overflow: visible;
    transition: transform .35s ease, box-shadow .35s ease;
    height: auto; position: relative;
}
.rl-dish-card:hover {
    transform: translateY(-7px);
    box-shadow: 0 20px 44px rgba(197,164,109,.2);
    border-color: rgba(197,164,109,.35);
}
.rl-dish-img {
    width: 100%; height: 200px; object-fit: cover;
    filter: sepia(.08) saturate(.9) brightness(.85);
    transition: filter .4s ease;
    border-radius: 18px 18px 0 0;
}
.rl-dish-card:hover .rl-dish-img { filter: sepia(.02) saturate(1.05) brightness(.96); }
.rl-dish-img-ph {
    width: 100%; height: 220px;
    display: flex; align-items: center; justify-content: center;
    font-size: 5rem; border-radius: 18px 18px 0 0;
    position: relative; overflow: hidden;
}
.rl-dish-img-ph::before {
    content: ''; position: absolute; inset: 0;
    background-image: url("PARANG_URL");
    background-repeat: repeat; opacity: .35;
    border-radius: 18px 18px 0 0;
}
.rl-dish-img-ph span { position: relative; z-index: 1; filter: drop-shadow(0 4px 12px rgba(0,0,0,.5)); }
.rl-dish-body { padding: 1.1rem 1.2rem 1.3rem; height: auto; overflow: visible; }
.rl-dish-name {
    font-family: 'Playfair Display', serif;
    font-weight: 700; font-size: 1rem; color: #EDE2CF;
    margin: 0 0 .15rem; white-space: normal; overflow: visible; word-break: normal;
}
.rl-dish-region { font-size: .72rem; color: #9A7A50; letter-spacing: 1.2px; text-transform: uppercase; }
.rl-dish-meta   { display: flex; gap: .6rem; margin-top: .35rem; font-size: .72rem; color: #8B7A58; flex-wrap: wrap; }
.rl-dish-desc   { font-size: .84rem; color: #CCBEA4; line-height: 1.55; margin-top: .5rem; overflow-wrap: break-word; }
.rl-dish-spices { font-size: .78rem; color: #C5A46D; margin-top: .5rem; line-height: 1.5; }

/* ============================================================
   TIMELINE — Manuskrip
   ============================================================ */
.rl-timeline { position: relative; padding-left: 2.5rem; }
.rl-timeline::before {
    content: ''; position: absolute; left: .8rem; top: 0; bottom: 0; width: 1.5px;
    background: linear-gradient(to bottom, #C5A46D, rgba(197,164,109,.05));
    border-radius: 2px;
}
.rl-tl-item { position: relative; margin-bottom: 2.4rem; }
.rl-tl-dot {
    position: absolute; left: -2.2rem; top: .3rem;
    width: 14px; height: 14px; border-radius: 50%;
    background: #C5A46D;
    box-shadow: 0 0 0 4px rgba(197,164,109,.18), 0 0 16px rgba(197,164,109,.5);
    animation: tl-pulse 3s ease infinite;
}
@keyframes tl-pulse {
    0%,100% { box-shadow: 0 0 0 4px rgba(197,164,109,.18), 0 0 16px rgba(197,164,109,.4); }
    50%      { box-shadow: 0 0 0 8px rgba(197,164,109,.08), 0 0 28px rgba(197,164,109,.65); }
}
.rl-tl-period { font-size: .74rem; font-weight: 700; letter-spacing: 1.5px; color: #C5A46D; text-transform: uppercase; }
.rl-tl-title  { font-family: 'Playfair Display', serif; font-size: 1.08rem; font-weight: 700; color: #EDE2CF; margin: .18rem 0 .5rem; }
.rl-tl-text   { font-size: .86rem; color: #BBA88A; line-height: 1.65; }
.rl-tl-source { font-size: .74rem; color: #7A6040; margin-top: .5rem; font-style: italic; }

/* ============================================================
   MAP
   ============================================================ */
.rl-map-wrap {
    background: linear-gradient(160deg, rgba(10,8,5,.98), rgba(5,4,2,.98));
    border: 1px solid rgba(197,164,109,.18);
    border-radius: 20px; overflow: hidden; padding: 1rem;
}
.map-dot      { transform-box: fill-box; transform-origin: center; animation: dot-pulse 2.4s ease-out infinite; }
@keyframes dot-pulse { 0% { transform:scale(.4); opacity:.9; } 70% { transform:scale(2.8); opacity:0; } 100% { transform:scale(2.8); opacity:0; } }
.map-dot-core { animation: dot-glow 2.4s ease-in-out infinite; }
@keyframes dot-glow { 0%,100% { opacity:1; } 50% { opacity:.55; } }

/* ============================================================
   PREDICTION BAR — JANGAN DIUBAH
   ============================================================ */
.rl-pred-wrap { margin: .5rem 0; }
.rl-pred-row  { display: flex; align-items: center; gap: .6rem; margin-bottom: .4rem; }
.rl-pred-label{ font-size: .86rem; color: #EDE2CF; min-width: 160px; }
.rl-pred-pct  { font-size: .82rem; color: #C5A46D; min-width: 48px; text-align: right; }
.rl-pred-bg   { flex: 1; background: rgba(255,255,255,.07); border-radius: 8px; height: 10px; overflow: hidden; }
.rl-pred-fill {
    height: 100%; border-radius: 8px;
    background: linear-gradient(90deg, #C5A46D, #914D32);
    transition: width .9s cubic-bezier(.4,0,.2,1);
}

/* ============================================================
   PARTICLES
   ============================================================ */
.rl-particles { position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }
.rl-particles span { position: absolute; animation: float3d linear infinite; }
@keyframes float3d {
    0%   { transform: translateY(105vh) rotateY(0deg) scale(.5); opacity: 0; }
    8%   { opacity: .25; }
    92%  { opacity: .15; }
    100% { transform: translateY(-8vh) rotateY(540deg) scale(1.1); opacity: 0; }
}

/* ============================================================
   SEARCH & INPUT
   ============================================================ */
.stTextInput > div > div > input {
    background: rgba(44,32,16,.75) !important;
    color: #EDE2CF !important;
    border: 1px solid rgba(197,164,109,.28) !important;
    border-radius: 10px !important;
}
.stTextInput > div > div > input:focus {
    border-color: #C5A46D !important;
    box-shadow: 0 0 0 2px rgba(197,164,109,.22) !important;
}
.stSelectbox > div > div {
    background: rgba(44,32,16,.75) !important;
    color: #EDE2CF !important;
    border: 1px solid rgba(197,164,109,.28) !important;
    border-radius: 10px !important;
}

/* ============================================================
   SIDEBAR
   ============================================================ */
div[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1c1508 0%, #0d0a05 100%) !important;
    border-right: 1px solid rgba(197,164,109,.14) !important;
}
div[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    color: rgba(237,226,207,.7) !important;
    border: 1px solid rgba(197,164,109,.2) !important;
    border-radius: 10px !important;
    text-align: left !important; justify-content: flex-start !important;
    padding: .55rem 1rem !important; font-size: .84rem !important;
}
div[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(197,164,109,.12) !important;
    color: #EDE2CF !important;
    border-color: rgba(197,164,109,.38) !important;
    transform: none !important; box-shadow: none !important;
}

/* ============================================================
   METRIC & TABS
   ============================================================ */
div[data-testid="metric-container"] {
    background: rgba(44,32,16,.58) !important;
    border: 1px solid rgba(197,164,109,.2) !important;
    border-radius: 16px !important; padding: 1rem !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"] {
    font-family: 'Playfair Display', serif !important;
    font-size: 2rem !important; color: #C5A46D !important;
}
div[data-testid="metric-container"] [data-testid="stMetricLabel"] {
    font-size: .74rem !important; letter-spacing: 1.5px !important;
    text-transform: uppercase !important; color: #9A7A50 !important;
}
.stTabs [data-baseweb="tab"] { color: #9A7A50 !important; font-weight: 500 !important; }
.stTabs [aria-selected="true"] { color: #C5A46D !important; border-bottom-color: #C5A46D !important; }

/* Upload area */
div[data-testid="stFileUploader"] {
    background: rgba(44,32,16,.4) !important;
    border: 1.5px dashed rgba(197,164,109,.38) !important;
    border-radius: 16px !important;
}

/* ============================================================
   FOOTER
   ============================================================ */
.rl-footer {
    text-align: center; padding: 2.4rem 1rem;
    border-top: 1px solid rgba(197,164,109,.14);
    margin-top: 4rem; color: #6A5A3A; font-size: .8rem; line-height: 1.8;
    position: relative;
}
.rl-footer::before {
    content: '◆ ◈ ◆'; display: block;
    color: rgba(197,164,109,.35); font-size: .6rem; letter-spacing: 8px; margin-bottom: .8rem;
}
.rl-footer a { color: #C5A46D; text-decoration: none; }
.rl-footer a:hover { text-decoration: underline; }

/* Atribusi foto Wikimedia — kecil di bawah halaman yang pakai foto */
.rl-photo-credit {
    font-size: .68rem; color: rgba(197,164,109,.45);
    font-style: italic; text-align: center;
    margin-top: .3rem;
}

/* ============================================================
   ANIMATIONS
   ============================================================ */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(28px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes shimmerGold {
    0%,100% { opacity: .8; }
    50%      { opacity: 1; }
}
@keyframes floatLeaf {
    0%   { transform: translateY(0) rotate(0deg); }
    33%  { transform: translateY(-12px) rotate(4deg); }
    66%  { transform: translateY(-6px) rotate(-3deg); }
    100% { transform: translateY(0) rotate(0deg); }
}
@keyframes revealOrnament {
    from { opacity: 0; transform: scale(.92); }
    to   { opacity: 1; transform: scale(1); }
}
@keyframes dot-pulse { 0% { transform:scale(.4); opacity:.9; } 70% { transform:scale(2.8); opacity:0; } 100% { transform:scale(2.8); opacity:0; } }
@keyframes dot-glow  { 0%,100% { opacity:1; } 50% { opacity:.55; } }

.rl-hero > * { animation: fadeUp .8s ease both; }
.rl-hero > *:nth-child(1) { animation-delay: .05s; }
.rl-hero > *:nth-child(2) { animation-delay: .15s; }
.rl-hero > *:nth-child(3) { animation-delay: .25s; }
.rl-hero > *:nth-child(4) { animation-delay: .35s; }
.rl-hero > *:nth-child(5) { animation-delay: .45s; }
.rl-hero-title .gold { animation: shimmerGold 4s ease-in-out infinite; }
.rl-leaf-float { animation: floatLeaf 6s ease-in-out infinite; }
.rl-ornament-reveal { animation: revealOrnament .8s ease both; }

/* ============================================================
   CLASSIFY PAGE
   ============================================================ */
/* CTA button wrap — centered desktop, full-width mobile */
.rl-cta-wrap {
    max-width: 400px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: .6rem;
}

/* Word-break global — tidak ada kata terbelah aneh */
.rl-spice-name, .rl-dish-name, .rl-spice-latin,
.rl-spice-body p, .rl-dish-body, .rl-card p {
    word-break: normal !important;
    overflow-wrap: break-word !important;
    hyphens: none !important;
}

/* ============================================================
   STATS GRID — CSS grid murni agar tidak kena override st.columns */
.rl-stats-grid {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: .75rem;
    padding: .5rem;
    background: rgba(30,20,8,.75);
    border-radius: 20px;
    border: 1px solid rgba(197,164,109,.2);
    position: relative; overflow: hidden;
}
.rl-stats-grid::before {
    content: ''; position: absolute; inset: 0;
    background-image: url("TENUN_URL");
    background-repeat: repeat; opacity: 1;
    pointer-events: none; border-radius: 20px;
}
.rl-clf-header {
    margin: 2rem 0 1.5rem;
    padding: 1.8rem 2rem;
    background:
        linear-gradient(135deg, rgba(139,105,20,.12) 0%, rgba(23,20,15,0) 60%,
                         rgba(115,81,59,.08) 100%),
        rgba(28,20,10,.85);
    border-radius: 16px;
    border-left: 3px solid rgba(197,164,109,.5);
    border-top: 1px solid rgba(197,164,109,.18);
    position: relative; overflow: hidden;
}
.rl-clf-header::before {
    content: ''; position: absolute; inset: 0;
    background-image: url("KAWUNG_URL");
    background-repeat: repeat; opacity: .12;
    pointer-events: none;
}
.rl-clf-panel-label {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: .82rem; font-weight: 700;
    color: #C5A46D; letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: .8rem;
    display: flex; align-items: center;
}

/* Radio button model AI — touch-friendly */
div[data-testid="stRadio"] > label {
    font-size: .88rem !important;
    color: rgba(237,226,207,.8) !important;
    padding: .4rem 0 !important;
    display: block !important;
    line-height: 1.5 !important;
}
div[data-testid="stRadio"] > div {
    gap: .6rem !important;
}
div[data-testid="stRadio"] label {
    min-height: 44px !important;
    display: flex !important;
    align-items: center !important;
    padding: .5rem .6rem !important;
    border-radius: 8px !important;
    border: 1px solid rgba(197,164,109,.15) !important;
    background: rgba(44,32,16,.4) !important;
    cursor: pointer !important;
    white-space: normal !important;
    overflow-wrap: break-word !important;
    word-break: break-word !important;
}
div[data-testid="stRadio"] label:has(input:checked) {
    border-color: rgba(197,164,109,.5) !important;
    background: rgba(197,164,109,.12) !important;
}

/* ============================================================
   HIDE STREAMLIT DEFAULT UI
   ============================================================ */
#MainMenu { visibility: hidden !important; }
header[data-testid="stHeader"] { display: none !important; }
footer { visibility: hidden !important; }
div[data-testid="stDecoration"] { display: none !important; }

/* ============================================================
   OVERFLOW & CLIPPING FIX
   ============================================================ */
div[data-testid="stImage"]         { overflow: visible !important; }
div[data-testid="stImage"] img     { border-radius: 12px; max-width: 100%; height: auto; }
div[data-testid="column"]          { overflow: visible !important; }
div[data-testid="stVerticalBlock"] { overflow: visible !important; }
.streamlit-expanderContent         { overflow: visible !important; height: auto !important; }
.streamlit-expanderHeader          { color: #C5A46D !important; font-size: .88rem !important; font-weight: 600 !important; }
p, span, div, h1, h2, h3, h4, h5, li { overflow-wrap: break-word; word-break: normal; }
div[data-testid="stPlotlyChart"]   { overflow: visible !important; }
div[data-testid="stPlotlyChart"] > div { border-radius: 16px; overflow: hidden; }
.stMarkdown p  { color: #EDE2CF; }
.stMarkdown li { color: #CCBEA4; }
.stCaption     { color: #7A6040 !important; }
code { color: #C5A46D !important; background: rgba(197,164,109,.1) !important; }

/* ============================================================
   RESPONSIVE
   ============================================================ */

/* Mobile nav bar — hidden */
.rl-mobile-nav-bar { display: none; }
.rl-mobile-header   { display: none; }

/* ============================================================
   RESPONSIVE MOBILE
   ============================================================ */
@media (max-width: 768px) {

    .block-container { padding: 0 .5rem 4rem !important; max-width: 100% !important; }

    /* ── TOPBAR — 2 baris: brand atas, 6 nav tombol bawah rata lebar ── */
    div[data-testid="stHorizontalBlock"]:first-of-type {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: wrap !important;
        overflow: visible !important;
        gap: .2rem !important;
        padding: .4rem .4rem !important;
        margin: 0 -.5rem .5rem !important;
        position: sticky !important;
        top: 0 !important; z-index: 999 !important;
        background: rgba(17,10,4,.98) !important;
        border-bottom: 1px solid rgba(197,164,109,.22) !important;
    }
    /* Kolom brand — full width baris 1 */
    div[data-testid="stHorizontalBlock"]:first-of-type > div:first-child {
        flex: 0 0 100% !important;
        width: 100% !important;
        max-width: 100% !important;
        padding-bottom: .2rem !important;
        border-bottom: 1px solid rgba(197,164,109,.1) !important;
    }
    /* 6 kolom nav — rata lebar di baris 2, masing-masing ~1/3 */
    div[data-testid="stHorizontalBlock"]:first-of-type > div:not(:first-child) {
        flex: 1 1 calc(33.33% - .2rem) !important;
        min-width: 0 !important;
        max-width: calc(33.33% - .2rem) !important;
    }
    /* Tombol nav — kecil & seragam */
    div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button {
        font-size: .64rem !important;
        padding: .28rem .2rem !important;
        min-height: 32px !important;
        border-radius: 6px !important;
        white-space: nowrap !important;
        width: 100% !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
    }
    /* Tab aktif */
    div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"] {
        color: #1C140D !important; font-weight: 800 !important;
        background: #E5CFA3 !important; border-color: #C5A46D !important;
    }

    /* ── KOLOM KONTEN — stack vertikal 1 kolom penuh ── */
    div[data-testid="stHorizontalBlock"]:not(:first-of-type) {
        flex-direction: column !important;
        flex-wrap: nowrap !important;
        gap: .6rem !important;
        width: 100% !important;
    }
    div[data-testid="stHorizontalBlock"]:not(:first-of-type) > div {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
        max-width: 100% !important;
        margin-left: 0 !important;
        margin-right: 0 !important;
    }

    /* ── HERO ── */
    .rl-hero { padding: 3.5rem 1rem 3rem; min-height: 65vh; }
    .rl-hero-title { font-size: 1.9rem !important; line-height: 1.1; }
    .rl-hero-desc { font-size: .88rem !important; margin: 1rem auto 1.8rem !important; }
    .rl-hero-eyebrow { font-size: .6rem !important; letter-spacing: 3px !important; }

    /* ── SEMUA TOMBOL (kecuali nav) — full width ── */
    .stButton > button {
        width: 100% !important; white-space: normal !important;
        overflow: visible !important; text-overflow: unset !important;
        font-size: .9rem !important; padding: .65rem 1rem !important;
        min-height: 44px !important;
    }

    /* ── CTA wrap ── */
    .rl-cta-wrap { max-width: 100% !important; width: 100% !important; padding: 0; }

    /* ── SECTION TITLES ── */
    .rl-section-title { font-size: 1.3rem !important; }
    .rl-section-label { font-size: .62rem !important; letter-spacing: 3px !important; }
    .rl-topbar-rule { display: none; }

    /* ── STATS GRID — 2 kolom x 3 baris ── */
    .rl-stats-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: .5rem !important; padding: .5rem !important;
    }
    .rl-stat-card { min-height: 100px !important; padding: .9rem .5rem !important; }
    .rl-stat-number { font-size: 1.7rem !important; }
    .rl-stat-label { font-size: .6rem !important; letter-spacing: .8px; }

    /* ── KARTU — word-break rapi ── */
    .rl-spice-name, .rl-dish-name, .rl-spice-latin {
        word-break: normal !important;
        overflow-wrap: break-word !important;
        hyphens: none !important;
    }
    .rl-spice-img { height: 160px; }
    .rl-dish-img-ph { height: 140px; font-size: 3rem !important; }

    /* ── SECTIONS ── */
    .rl-bg-parchment, .rl-bg-teak, .rl-bg-batik, .rl-bg-tenun {
        padding: 1.2rem .9rem !important; border-radius: 12px !important;
    }
    .rl-clf-header { padding: 1.1rem .9rem; margin: .8rem 0 1rem; }
    .rl-card { padding: 1.1rem !important; border-radius: 14px !important; }

    /* ── RADIO BUTTONS MODEL AI ── */
    div[data-testid="stRadio"] label {
        min-height: 48px !important; padding: .6rem .8rem !important;
        font-size: .82rem !important; white-space: normal !important;
        word-break: break-word !important; line-height: 1.4 !important;
        width: 100% !important;
    }

    .rl-particles { display: none !important; }
    .rl-ornament-divider { font-size: .78rem; margin: 1.1rem 0; }
    .rl-footer { font-size: .68rem; padding: 1.1rem .7rem; }
}
"""

# Ganti placeholder URL pattern di CSS
CSS = (CSS
    .replace("KAWUNG_URL", _KAWUNG)
    .replace("PARANG_URL", _PARANG)
    .replace("TEAK_URL",   _TEAK)
    .replace("KERTAS_URL", _KERTAS)
    .replace("TENUN_URL",  _TENUN)
)


def inject(st) -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
