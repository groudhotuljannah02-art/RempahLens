"""
dishes.py — 36 masakan Indonesia (16 asli + 20 tambahan) v3.
Foto: Wikimedia Commons — URL diverifikasi via API Commons (imageinfo.url).
Lisensi + pemotret dicantumkan pada field foto_attr.

Wilayah pengelompokan (field "region") untuk filter daerah:
  Sumatera, Jawa, Bali & Nusa Tenggara, Kalimantan, Sulawesi, Maluku & Papua
"""

DISHES = {
    # ==================== SUMATERA ====================
    "Rendang": {
        "emoji": "🥩", "region": "Sumatera",
        "asal": "Sumatera Barat (Minangkabau)",
        "deskripsi": (
            "Masakan daging sapi dimasak lambat berjam-jam dalam santan dan bumbu "
            "rempah lengkap hingga kering dan berwarna cokelat gelap. Dinobatkan CNN Travel "
            "sebagai makanan terenak di dunia (2011 & 2017)."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/da/Rendang-padang.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "daun jeruk",
                   "daun salam", "cengkeh", "kayu manis", "kapulaga",
                   "bawang merah", "bawang putih", "lada"],
        "waktu": "3–5 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner Minangkabau; CNN Travel Best Foods 2011/2017.",
    },
    "Ayam Pop": {
        "emoji": "🍗", "region": "Sumatera",
        "asal": "Sumatera Barat (Minangkabau)",
        "deskripsi": (
            "Ayam rebus berbumbu kunyit yang digoreng singkat — pasangan "
            "wajib nasi kapau; kuliner legendaris ranah Minang."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/6/6e/Ayam_pop.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "serai", "daun jeruk", "kapulaga",
                   "bawang putih", "bawang merah"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner kapau/Minangkabau.",
    },
    "Soto Padang": {
        "emoji": "🍲", "region": "Sumatera",
        "asal": "Sumatera Barat (Padang)",
        "deskripsi": (
            "Soto daging sapi berkuah bening berkaldu kental dengan "
            "kerupuk udang dan irisan daging goreng kriuk."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/b/b8/Soto_Padang_1.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY 3.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "daun salam",
                   "kapulaga", "cengkeh", "bawang merah", "bawang putih", "lada"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Padang.",
    },
    "Gulai Tunjang": {
        "emoji": "🦶", "region": "Sumatera",
        "asal": "Sumatera Barat (Minangkabau)",
        "deskripsi": (
            "Gulai kaki sapi (tunjang) dalam santan dengan rempah "
            "komplit Minang — tekstur kenyal, kuah kaya."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Gulai_tunjang.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "kapulaga",
                   "cengkeh", "kayu manis", "bawang merah", "bawang putih", "lada"],
        "waktu": "2 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner Minangkabau.",
    },
    "Mie Aceh": {
        "emoji": "🍝", "region": "Sumatera",
        "asal": "Aceh",
        "deskripsi": (
            "Mie tebal kuning dengan kuah kari kental kaya rempah, berisi udang, "
            "cumi, atau kepiting — kekayaan rempah mencerminkan posisi Aceh sebagai "
            "gerbang perdagangan rempah Nusantara."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/f4/Mie_Aceh_with_beef.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 2.0",
        "rempah": ["kunyit", "jinten", "biji ketumbar", "kapulaga", "kayu manis",
                   "cengkeh", "bunga lawang", "bawang merah", "bawang putih",
                   "jahe", "lada"],
        "waktu": "45 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Aceh.",
    },
    "Pempek": {
        "emoji": "🍢", "region": "Sumatera",
        "asal": "Sumatera Selatan (Palembang)",
        "deskripsi": (
            "Olahan ikan tenggiri dan sagu yang dimakan dengan kuah cuko "
            "asam-pedas-manis; makanan khas Palembang yang mendunia."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/f5/Pempek_Palembang.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["bawang putih", "bawang merah", "asam jawa", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Palembang/Sumatera Selatan.",
    },
    "Gulai Ikan": {
        "emoji": "🐟", "region": "Sumatera",
        "asal": "Sumatera Barat (Minangkabau)",
        "deskripsi": (
            "Ikan dimasak dalam kuah santan kuning kental dengan bumbu rempah "
            "komplit — salah satu olahan ikan terkaya rempah di Nusantara."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/1/15/Gulai_Ikan_Patin_102520.jpg",
        "foto_attr": "Wikimedia Commons / CC BY 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "daun jeruk",
                   "bawang merah", "bawang putih", "kapulaga", "kayu manis", "bunga lawang"],
        "waktu": "45 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Minangkabau.",
    },

    # ==================== JAWA ====================
    "Rawon": {
        "emoji": "🥣", "region": "Jawa",
        "asal": "Jawa Timur",
        "deskripsi": (
            "Sup daging sapi hitam pekat yang warna hitamnya berasal dari kluwek "
            "fermentasi — ikon kuliner Jawa Timur."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/5/56/Rawon.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kluwek", "kunyit", "jahe", "lengkuas", "serai",
                   "bawang merah", "bawang putih", "daun jeruk", "daun salam"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Surabaya/Jawa Timur.",
    },
    "Soto Ayam": {
        "emoji": "🍜", "region": "Jawa",
        "asal": "Jawa",
        "deskripsi": (
            "Sup kuning jernih berbumbu kunyit, serai, dan jahe dengan isi ayam "
            "suwir; varian tersebar di seluruh Indonesia dari Betawi hingga Lamongan."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/0/05/Soto_ayam.JPG",
        "foto_attr": "Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "serai", "daun jeruk", "daun salam",
                   "bawang merah", "bawang putih", "lada", "kapulaga"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Jawa; varian regional seluruh Indonesia.",
    },
    "Gudeg": {
        "emoji": "🍛", "region": "Jawa",
        "asal": "Yogyakarta",
        "deskripsi": (
            "Gori (nangka muda) dimasak berjam-jam dalam areh santan dan "
            "gula merah — sajian ikon budaya kuliner Yogyakarta."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/d9/Gudeg_Ayam.jpg",
        "foto_attr": "Indonesiagood / Wikimedia Commons / CC BY 4.0",
        "rempah": ["daun salam", "lengkuas", "serai", "bawang merah", "bawang putih", "lada"],
        "waktu": "4–5 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Yogyakarta.",
    },
    "Nasi Liwet": {
        "emoji": "🍚", "region": "Jawa",
        "asal": "Jawa Tengah (Solo)",
        "deskripsi": (
            "Nasi dimasak bersama santan, serai, dan daun salam lalu disajikan "
            "dengan suwiran ayam, telur, dan sayur labu — kuliner keraton Solo."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/fc/Nasi_Liwet_Solo.jpg",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["serai", "daun salam", "daun jeruk", "lengkuas",
                   "bawang merah", "bawang putih", "kemiri"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner keraton Surakarta.",
    },
    "Tongseng": {
        "emoji": "🍖", "region": "Jawa",
        "asal": "Jawa Tengah (Solo)",
        "deskripsi": (
            "Olahan daging kambing berkuah santan manis-gurih dengan kubis dan "
            "tomat — sepupu dekat satay, sajian khas Solo."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Tongseng_Dish.jpg",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "daun salam",
                   "kapulaga", "cengkeh", "bawang merah", "bawang putih", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Solo/Surakarta.",
    },
    "Opor Ayam": {
        "emoji": "🍲", "region": "Jawa",
        "asal": "Jawa Tengah",
        "deskripsi": (
            "Ayam masak santan putih dengan bumbu ketumbar, kemiri, dan "
            "serai; sajian wajib Lebaran di seluruh Jawa."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Opor_ayam_kampung.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["biji ketumbar", "kemiri", "serai", "daun salam", "daun jeruk",
                   "jahe", "lengkuas", "bawang merah", "bawang putih", "kayu manis"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Jawa Tengah; tradisi Lebaran.",
    },
    "Pecel": {
        "emoji": "🥬", "region": "Jawa",
        "asal": "Jawa Timur (Blitar) / Jawa Tengah",
        "deskripsi": (
            "Sayuran rebus disiram bumbu kacang pedas dengan sambal "
            "kacang khas — sajian rakyat kaya rempah kencur."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Nasi_Pecel_Khas_Blitar.jpg",
        "foto_attr": "Supardisahabu / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kencur", "bawang putih", "bawang merah", "asam jawa", "lada"],
        "waktu": "25 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner rakyat Jawa Timur/Tengah.",
    },
    "Nasi Gandul": {
        "emoji": "🍛", "region": "Jawa",
        "asal": "Jawa Tengah (Pati)",
        "deskripsi": (
            "Nasi dengan semur daging berkuah santan kental manis khas Pati; "
            "disantap dengan lontong atau nasi panas."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/a/ab/Nasi_Gandul_1.jpg",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kayu manis", "cengkeh", "pala", "lada", "bawang merah", "bawang putih"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Pati, Jawa Tengah.",
    },
    "Nasi Goreng": {
        "emoji": "🍳", "region": "Jawa",
        "asal": "Indonesia (Nasional)",
        "deskripsi": (
            "Nasi putih digoreng bersama bumbu kecap manis, bawang, dan cabai. "
            "Makanan nasional Indonesia yang hadir di setiap sudut negeri."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Nasi_goreng_indonesia.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["bawang merah", "bawang putih", "bawang bombai", "lada", "daun kemangi"],
        "waktu": "15–20 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner nasional Indonesia.",
    },
    "Semur Daging": {
        "emoji": "🫕", "region": "Jawa",
        "asal": "Betawi / Jawa",
        "deskripsi": (
            "Daging sapi dalam kuah kecap manis cokelat gelap dengan "
            "pala dan cengkeh — pengaruh masakan Belanda-Betawi yang khas."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/4/40/Semur_Daging_Kentang.JPG",
        "foto_attr": "Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["pala", "cengkeh", "kayu manis", "bawang merah", "bawang putih",
                   "bawang bombai", "lada", "jahe"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Betawi; pengaruh masak-memasak era kolonial.",
    },
    "Lodeh": {
        "emoji": "🥗", "region": "Jawa",
        "asal": "Jawa Tengah / Yogyakarta",
        "deskripsi": (
            "Sayur-sayuran dalam kuah santan berbumbu ringan; sajian sederhana "
            "yang menjadi pasangan serasi nasi putih."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/dc/Sayur_Lodeh_Ibu_Sulastri.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["serai", "daun salam", "lengkuas", "kunyit", "bawang merah",
                   "bawang putih", "kemiri"],
        "waktu": "30 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner Jawa Tengah/Yogyakarta.",
    },
    "Nasi Kuning": {
        "emoji": "🌼", "region": "Jawa",
        "asal": "Indonesia (Nasional)",
        "deskripsi": (
            "Nasi berwarna kuning cerah dari kunyit, dikukus bersama santan "
            "dan serai; sajian tumpeng dan perayaan syukuran."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/9/96/Nasi_Kuning_dan_Ungkep_Ayam.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "serai", "daun salam", "daun jeruk", "lengkuas"],
        "waktu": "45 menit", "kesulitan": "Mudah",
        "sumber": "Tradisi tumpeng Jawa; kuliner nasional.",
    },
    "Pepes Ikan": {
        "emoji": "🌿", "region": "Jawa",
        "asal": "Jawa Barat (Sunda)",
        "deskripsi": (
            "Ikan dibumbui dan dibungkus daun pisang lalu dikukus; "
            "cara memasak sehat yang mempertahankan rasa rempah."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/2/2d/Pepes_ikan_emas_%28pais_lauk_mas%29_Sunda.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "serai", "daun jeruk", "daun kemangi",
                   "bawang merah", "bawang putih", "kemiri", "jahe"],
        "waktu": "50 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Sunda/Jawa Barat.",
    },
    "Ayam Rica-Rica": {
        "emoji": "🌶️", "region": "Sulawesi",
        "asal": "Sulawesi Utara (Manado)",
        "deskripsi": (
            "Ayam goreng berbumbu rica (cabai) berlimpah dengan serai dan jahe; "
            "masakan Manado terkenal paling pedas di Indonesia."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/5/52/Ayam_rica-rica_1.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["serai", "jahe", "bawang merah", "bawang putih",
                   "daun jeruk", "daun kemangi"],
        "waktu": "45 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner khas Manado/Sulawesi Utara.",
    },
    "Wedang Rempah": {
        "emoji": "☕", "region": "Jawa",
        "asal": "Jawa Tengah / Yogyakarta",
        "deskripsi": (
            "Minuman rempah hangat berisi jahe, kayu manis, cengkeh, dan "
            "kayu secang yang memberi warna merah; tradisi kesehatan Jawa."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/2/2a/Wedang_Uwuh_Merah.jpg",
        "foto_attr": "Wikimedia Commons / CC0 Public Domain",
        "rempah": ["jahe", "kayu manis", "cengkeh", "kayu secang",
                   "kapulaga", "serai"],
        "waktu": "15 menit", "kesulitan": "Mudah",
        "sumber": "Tradisi wedang uwuh Yogyakarta; kuliner jamu Jawa.",
    },

    # ==================== BALI & NUSA TENGGARA ====================
    "Ayam Betutu": {
        "emoji": "🍖", "region": "Bali & Nusa Tenggara",
        "asal": "Bali",
        "deskripsi": (
            "Ayam utuh dibumbui base genep (bumbu lengkap Bali) lalu dipanggang "
            "atau dikukus berjam-jam hingga meresap ke seluruh serat daging."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/1/16/Ayam_Betutu_Bali.jpg",
        "foto_attr": "Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "kencur", "lengkuas", "serai",
                   "daun jeruk", "daun salam", "bawang merah", "bawang putih",
                   "lada", "kemiri", "kapulaga"],
        "waktu": "4–8 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Bali; base genep bumbu sakral Bali.",
    },
    "Sate Lilit": {
        "emoji": "🍢", "region": "Bali & Nusa Tenggara",
        "asal": "Bali",
        "deskripsi": (
            "Daging cincang dibalutkan ke batang serai atau bambu lalu dibakar — "
            "sate khas Bali yang wangi rempahnya melekat pada serai."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/ff/Sate_Lilit.jpg",
        "foto_attr": "Kresnanta / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["serai", "kunyit", "jahe", "lengkuas", "bawang merah",
                   "bawang putih", "kemiri", "lada"],
        "waktu": "45 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Bali.",
    },
    "Ayam Taliwang": {
        "emoji": "🍗", "region": "Bali & Nusa Tenggara",
        "asal": "Lombok (NTB)",
        "deskripsi": (
            "Ayam kampung muda dibakar dengan bumbu pelalah pedas khas "
            "Taliwang — ikon kuliner Lombok."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/4/4c/Ayam_bakar_khas_Taliwang_2.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY 3.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "bawang merah",
                   "bawang putih", "lada", "kemiri"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Lombok/NTB.",
    },
    "Plecing Kangkung": {
        "emoji": "🥬", "region": "Bali & Nusa Tenggara",
        "asal": "Lombok (NTB)",
        "deskripsi": (
            "Kangkung rebus disiram sambal tomat-terasi pedas khas Lombok — "
            "pendamping wajib ayam taliwang."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/fe/Pelecing_kangkung.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY 3.0",
        "rempah": ["lada", "terasi-belacan", "asam jawa"],
        "waktu": "20 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner khas Lombok/NTB.",
    },
    "Se'i Sapi": {
        "emoji": "🥓", "region": "Bali & Nusa Tenggara",
        "asal": "Kupang (NTT)",
        "deskripsi": (
            "Daging sapi diasapi perlahan memakai kayu kosambi hingga merah "
            "kehitzam — teknik pengasapan tradisional NTT."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/e/ee/Sei_sapi_Kupang.jpg",
        "foto_attr": "Astari28 / Wikimedia Commons / CC0 Public Domain",
        "rempah": ["bawang putih", "lada", "bawang merah"],
        "waktu": "3 jam (asap)", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Kupang/NTT.",
    },

    # ==================== KALIMANTAN ====================
    "Soto Banjar": {
        "emoji": "🍲", "region": "Kalimantan",
        "asal": "Kalimantan Selatan (Banjarmasin)",
        "deskripsi": (
            "Soto ayam berkuah bening rempah dengan lontong/ketupat, telur, "
            "dan perkedel — wangi rempahnya khas Banjar."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Soto_Banjar_ketupat.jpg",
        "foto_attr": "Midori / Wikimedia Commons / CC BY 3.0",
        "rempah": ["kayu manis", "cengkeh", "pala", "kapulaga", "jahe",
                   "lengkuas", "serai", "daun salam", "bawang merah", "bawang putih"],
        "waktu": "75 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Banjar/Kalsel.",
    },
    "Ketupat Kandangan": {
        "emoji": "🍚", "region": "Kalimantan",
        "asal": "Kalimantan Selatan (Kandangan)",
        "deskripsi": (
            "Ketupat disajikan dengan gulai ikan haruan (chanal) berkuah santan "
            "kuning kental — sajian lebaran khas daerah banua."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/8/8e/Ketupat_Kandangan_Haruan.jpg",
        "foto_attr": "Haikal Riyadhi / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "kapulaga",
                   "kayu manis", "bawang merah", "bawang putih", "lada"],
        "waktu": "2 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Kandangan/Kalsel.",
    },

    # ==================== SULAWESI ====================
    "Coto Makassar": {
        "emoji": "🥣", "region": "Sulawesi",
        "asal": "Sulawesi Selatan (Makassar)",
        "deskripsi": (
            "Sup daging sapi berkuah kacang dan rempah dengan burasa — "
            "saran pagi ikonik Makassar."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/5/5f/Coto_makassar.jpg",
        "foto_attr": "Pungkas nurrohman / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kayu manis", "cengkeh", "pala", "kapulaga", "jinten",
                   "biji ketumbar", "lada", "bawang merah", "bawang putih"],
        "waktu": "3 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Makassar/Sulsel.",
    },
    "Konro": {
        "emoji": "🦴", "region": "Sulawesi",
        "asal": "Sulawesi Selatan (Makassar)",
        "deskripsi": (
            "Sup iga sapi berkuah rempah cokelat kehitaman kluwek — "
            "pasangan klasik burasa dan coto."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Sop_Konro.JPG",
        "foto_attr": "Veriyanta Kusuma / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kluwek", "kayu manis", "cengkeh", "pala", "kapulaga",
                   "jinten", "biji ketumbar", "bawang merah", "bawang putih", "lada"],
        "waktu": "3 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Makassar/Sulsel.",
    },
    "Tinutuan": {
        "emoji": "🥣", "region": "Sulawesi",
        "asal": "Sulawesi Utara (Manado)",
        "deskripsi": (
            "Bubur campur sayur labu, jagung, dan daun melinjo — sarapan "
            "sehat khas Manado yang hangat dan lembut."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/9/93/Tinutuan_bubur_Manado.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["serai", "daun salam", "lada"],
        "waktu": "40 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner khas Manado/Sulut.",
    },
    "Ikan Woku": {
        "emoji": "🐟", "region": "Sulawesi",
        "asal": "Sulawesi Utara (Manado)",
        "deskripsi": (
            "Ikan kakap dimasak bumbu woku — daun woku, kemangi, dan rempah "
            "khas Manado yang sangat aromatik."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/0/01/Kakap_Woku.JPG",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "serai", "daun jeruk", "daun kemangi",
                   "bawang merah", "bawang putih", "lada"],
        "waktu": "45 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Manado/Sulut.",
    },

    # ==================== MALUKU & PAPUA ====================
    "Papeda": {
        "emoji": "🥣", "region": "Maluku & Papua",
        "asal": "Papua / Maluku",
        "deskripsi": (
            "Bubur sagu kental bergulung, disantap dengan kuah ikan kuning "
            "berrempah — makanan pokok asli Papua dan Maluku."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/1/1e/Papeda_Ikan_Kuah_Kuning.jpg",
        "foto_attr": "Rachmalin / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "serai", "daun jeruk",
                   "bawang merah", "bawang putih", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner asli Papua/Maluku.",
    },
    "Ikan Kuah Kuning": {
        "emoji": "🍲", "region": "Maluku & Papua",
        "asal": "Maluku / Papua",
        "deskripsi": (
            "Ikan baronang atau kakap dalam kuah kunyit kuning segar dengan "
            "kemangi — pasangan klasik papeda."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Ikan_Kuah_Kuning-1.jpg",
        "foto_attr": "Oceanmuse / Wikimedia Commons / CC BY 4.0",
        "rempah": ["kunyit", "jahe", "serai", "daun jeruk", "daun kemangi",
                   "bawang merah", "bawang putih", "lada"],
        "waktu": "40 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Maluku/Papua.",
    },

    # ==================== TAMBAHAN V4 — JAWA ====================
    "Soto Betawi": {
        "emoji": "🍲", "region": "Jawa",
        "asal": "Jakarta (Betawi)",
        "deskripsi": (
            "Soto daging sapi dengan santan dan susu berkuah krem — "
            "kekayaan rasa kuliner cosmopolitan Jakarta."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/7/7b/Soto_Betawi_Glodok.JPG",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kunyit", "jahe", "serai", "daun salam", "kapulaga",
                   "cengkeh", "pala", "bawang merah", "bawang putih", "lada"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Jakarta/Betawi.",
    },
    "Lontong Balap": {
        "emoji": "🍢", "region": "Jawa",
        "asal": "Jawa Timur (Surabaya)",
        "deskripsi": (
            "Lontong, lento (begor), tahu, dan lentho dalam kuah kecambah — "
            "sajian legendaris Surabaya yang gurih dan mengenyangkan."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Lontong_Balap.jpg",
        "foto_attr": "Abdisaverio / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["bawang putih", "kemiri", "ketumbar", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Surabaya.",
    },
    "Garang Asem": {
        "emoji": "🍗", "region": "Jawa",
        "asal": "Jawa Tengah (Boyolali)",
        "deskripsi": (
            "Ayam berkuah asam segar dalam bungkus daun pisang, dengan belimbing "
            "wuluh dan cabai rawit — pepes segar khas Jawa Tengah."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/8/8b/Garang_asem_Pj.JPG",
        "foto_attr": "Kembangraps / Wikimedia Commons / CC0 Public Domain",
        "rempah": ["serai", "daun salam", "bawang merah", "bawang putih", "lada"],
        "waktu": "45 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner khas Boyolali/Jawa Tengah.",
    },
    "Sate Madura": {
        "emoji": "🍢", "region": "Jawa",
        "asal": "Madura (Jawa Timur)",
        "deskripsi": (
            "Tusukan daging ayam atau kambing dibakar dan disiram bumbu kacang "
            "manis-gurih — sate paling terkenal dari Madura."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/f/f9/Sate_ayam_madura.jpg",
        "foto_attr": "Icfam90 / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "bawang merah", "bawang putih", "jinten", "biji ketumbar", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Madura.",
    },
    "Nasi Kucing": {
        "emoji": "🍙", "region": "Jawa",
        "asal": "Yogyakarta / Solo",
        "deskripsi": (
            "Porsi kecil nasi dengan lauk sambal, dibungkus daun "
            "pisang — kuliner rakyat malam khas Jogja-Solo."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Nasi_kucing_langgi.jpg",
        "foto_attr": "Crisco 1492 / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["bawang merah", "bawang putih", "daun kemangi", "lada"],
        "waktu": "30 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner rakyat Yogyakarta/Solo.",
    },
    "Mie Kocok Bandung": {
        "emoji": "🍜", "region": "Jawa",
        "asal": "Jawa Barat (Bandung)",
        "deskripsi": (
            "Mie kocok dengan kaki sapi, koyor, dan tahu dalam kuah kaldu bening "
            "rempah — hidangan hangat legendaris Bandung."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/2/22/Mie_Kocok_Bandung.jpg",
        "foto_attr": "Gunawan Kartapranata / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["bawang putih", "bawang merah", "lada", "pala", "jahe"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Bandung.",
    },

    # ==================== TAMBAHAN V4 — SUMATERA & LAINNYA ====================
    "Tempoyak": {
        "emoji": "🥣", "region": "Sumatera",
        "asal": "Sumatera Selatan / Melayu",
        "deskripsi": (
            "Daging durian fermentasi asam yang diolah menjadi sambal atau kuah "
            "pindang — warisan rasa palembang-melayu yang khas."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/d/d0/Tempoyak.jpg",
        "foto_attr": "bingregory / Wikimedia Commons / CC BY 2.0",
        "rempah": ["bawang merah", "bawang putih", "lada"],
        "waktu": "24 jam fermentasi + 30 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Melayu/Sumatera Selatan.",
    },
    "Bika Ambon": {
        "emoji": "🍰", "region": "Sumatera",
        "asal": "Sumatera Utara (Medan)",
        "deskripsi": (
            "Kue berongga kenyal beraroma pandan dan kelapa yang difermentasi "
            "berjam-jam — ironi nama, namun ikon kuliner Medan."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/4/43/Kue_bika_ambon.JPG",
        "foto_attr": "Midori / Wikimedia Commons / CC BY 3.0",
        "rempah": ["kayu manis", "cengkeh", "pala", "kapulaga"],
        "waktu": "4 jam fermentasi", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Medan/Sumut.",
    },
    "Gulai Ikan Patin": {
        "emoji": "🐟", "region": "Sumatera",
        "asal": "Riau / Sumatera Selatan",
        "deskripsi": (
            "Ikan patin dimasak gulai santan dengan cabai hijau dan rempah "
            "gulai Melayu — sajian sungai Musi dan Siak."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/1/15/Gulai_Ikan_Patin_102520.jpg",
        "foto_attr": "Abdul Hanif Arromy / Wikimedia Commons / CC BY 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "daun jeruk",
                   "bawang merah", "bawang putih", "kapulaga", "kayu manis", "bunga lawang"],
        "waktu": "45 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Melayu/Riau-Sumsel.",
    },
    "Pendap": {
        "emoji": "🐟", "region": "Sumatera",
        "asal": "Bengkulu",
        "deskripsi": (
            "Ikan dibumbui kelapa sangrai dan dikukus dalam bungkus daun pisang "
            "hingga rempahnya meresap — kuliner khas Bengkulu."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Pendap_from_Bengkulu_-_IMG_20220210_181317_298.jpg",
        "foto_attr": "Naval Scene / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "bawang merah",
                   "bawang putih", "lada"],
        "waktu": "90 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Bengkulu.",
    },

    # ==================== TAMBAHAN V4 — SULAWESI ====================
    "Pallubasa": {
        "emoji": "🥣", "region": "Sulawesi",
        "asal": "Sulawesi Selatan (Makassar)",
        "deskripsi": (
            "Sup daging berkuah kelapa sangrai dengan pulkun (jeroan) — "
            "sepupu coto Makassar dengan karakter lebih gurih."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/9/97/Pallubasa.jpg",
        "foto_attr": "Cahyo Ramadhani / Wikimedia Commons / CC BY-SA 3.0",
        "rempah": ["kayu manis", "cengkeh", "pala", "kapulaga", "jinten",
                   "biji ketumbar", "bawang merah", "bawang putih", "lada"],
        "waktu": "2.5 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Makassar/Sulsel.",
    },
    "Kapurung": {
        "emoji": "🥣", "region": "Sulawesi",
        "asal": "Sulawesi Selatan (Luwu)",
        "deskripsi": (
            "Olahan sagu digulung menjadi bakso besar, disantap berkuah sayur "
            "dan ikan teri — makanan khas daerah Luwu."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/1/15/Kapurung_Luwu.jpg",
        "foto_attr": "Si Gam / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["bawang merah", "bawang putih", "lada", "jahe"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner khas Luwu/Sulsel.",
    },
    "Barongko": {
        "emoji": "🧁", "region": "Sulawesi",
        "asal": "Sulawesi Selatan (Makassar)",
        "deskripsi": (
            "Kue panggang tradisional Makassar dari pisang epi dan santan, "
            "dibungkus daun pisang — hidangan kerajaan Gowa."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/5/5e/Barongko_hendak_dimakan.jpg",
        "foto_attr": "Gunarta / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["pala", "kayu manis", "kapulaga"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner tradisional Makassar.",
    },
    "Nasi Bekepor": {
        "emoji": "🍚", "region": "Kalimantan",
        "asal": "Kalimantan Timur",
        "deskripsi": (
            "Nasi bekepor adalah nasi rempah khas Kutai yang dimatangkan dengan cara diasap, "
            "menghasilkan aroma smoky yang unik dan cita rasa rempah yang kuat."
        ),
        "foto_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Lemang_dihidang_bersama_rendang_ayam.jpg?width=800",
        "foto_attr": "Puiyean88 / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["serai", "daun salam", "kunyit", "jahe", "bawang merah",
                   "bawang putih", "lada", "kemiri"],
        "waktu": "2 jam", "kesulitan": "Tinggi",
        "sumber": "Kuliner khas Kutai/Kaltim.",
    },
    "Juhu Singkah": {
        "emoji": "🥬", "region": "Kalimantan",
        "asal": "Kalimantan Tengah (Dayak Ngaju)",
        "deskripsi": (
            "Juhu singkah adalah sayur umbut rotan muda yang dimasak dengan ikan "
            "haruan dan rempah khas Dayak Ngaju — rasanya pahit-alami-manis."
        ),
        "foto_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Kandas_Singkah_Potok.jpg?width=800",
        "foto_attr": "Martini Rahman / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "bawang merah",
                   "bawang putih", "lada"],
        "waktu": "75 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner Dayak Ngaju/Kalteng.",
    },
    "Ikan Patin Baubar": {
        "emoji": "🐟", "region": "Kalimantan",
        "asal": "Kalimantan Selatan",
        "deskripsi": (
            "Ikan patin diasap (baubar) hingga kering wangi lalu dimasak "
            "gulai habang pedas khas Banjar — kombinasi asap dan rempah."
        ),
        "foto_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Gangan_paliat_patin.jpg?width=800",
        "foto_attr": "Ezagren / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["kunyit", "jahe", "lengkuas", "serai", "kapulaga",
                   "kayu manis", "bawang merah", "bawang putih", "lada"],
        "waktu": "2 jam", "kesulitan": "Sedang",
        "sumber": "Kuliner Banjar/Kalsel.",
    },
    "Lawar": {
        "emoji": "🥗", "region": "Bali & Nusa Tenggara",
        "asal": "Bali",
        "deskripsi": (
            "Campuran sayur, kelapa, dan daging cincang dengan bumbu base genep "
            "— sajian ritual dan sehari-hari masyarakat Bali."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/a/a0/Lawar.jpg",
        "foto_attr": "ちちゃ / Wikimedia Commons / CC BY 2.1 JP",
        "rempah": ["kunyit", "jahe", "kencur", "lengkuas", "serai",
                   "daun jeruk", "bawang merah", "bawang putih", "lada"],
        "waktu": "60 menit", "kesulitan": "Sedang",
        "sumber": "Kuliner ritual Bali.",
    },
    "Jagung Bose": {
        "emoji": "🌽", "region": "Bali & Nusa Tenggara",
        "asal": "Nusa Tenggara Timur",
        "deskripsi": (
            "Bubur jagung giling lembut dengan kacang dan labu — makanan "
            "pokok tradisional NTT sebelum beras tersebar."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/7/71/Jagung_Bose.jpg",
        "foto_attr": "Blogger Eksis / Wikimedia Commons / CC BY-SA 4.0",
        "rempah": ["daun salam", "serai", "lada"],
        "waktu": "40 menit", "kesulitan": "Mudah",
        "sumber": "Kuliner tradisional NTT.",
    },

    # ==================== NASIONAL / LAINNYA ====================
    "Nasi Biryani": {
        "emoji": "🍚", "region": "Sumatera",
        "asal": "Aceh / Melayu (pengaruh Arab-India)",
        "deskripsi": (
            "Nasi basmati atau beras panjang dimasak dengan rempah aromatik "
            "pengaruh kuliner Timur Tengah-India; lazim di komunitas Melayu dan Aceh."
        ),
        "foto_url": "https://upload.wikimedia.org/wikipedia/commons/3/37/Nasi_Kebuli_Jakarta.JPG",
        "foto_attr": "Wikimedia Commons / CC BY-SA 3.0 (Nasi Kebuli — padanan biryani Indonesia)",
        "rempah": ["kapulaga", "cengkeh", "kayu manis", "bunga lawang", "jinten",
                   "biji ketumbar", "kunyit", "bawang bombai", "bawang putih",
                   "jahe", "saffron"],
        "waktu": "75 menit", "kesulitan": "Tinggi",
        "sumber": "Kuliner Melayu/Aceh pengaruh kuliner Arab-India.",
    },
}
