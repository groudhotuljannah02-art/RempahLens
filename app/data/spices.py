"""
spices.py — Data ensiklopedia 31 kelas rempah, mengikuti class_names.txt model
secara persis (urutan folder dataset data/raw). Foto diambil dari dataset
asli data/raw/<kelas>/, jadi setiap kartu menampilkan foto nyata, bukan emoji.

Prinsip integritas data:
- "latin"           : nama ilmiah yang lazim pada literatur botani.
- "wilayah"         : daerah produksi yang umum terdokumentasi.
- "status_wilayah"  : VERIFIED = literatur botani/kuliner umum; UNVERIFIED = belum ada
                      rujukan statistik resmi — tampilkan peringatan di UI.
- "sumber"          : rujukan singkat; None berarti UI menampilkan "Belum terverifikasi".
"""

import os, pathlib

CLASS_ORDER = [
    "adas","andaliman","asam jawa","bawang bombai","bawang merah",
    "bawang putih","biji ketumbar","bukan rempah","bunga lawang",
    "cengkeh","daun jeruk","daun kemangi","daun ketumbar","daun salam",
    "jahe","jinten","kapulaga","kayu manis","kayu secang","kemiri",
    "kemukus","kencur","kluwek","kunyit","lada","lengkuas","pala",
    "saffron","serai","vanili","wijen",
]

CATEGORIES = [
    "Semua","Bumbu Dapur","Bumbu Beraroma","Rempah Kayu & Kulit","Biji & Buah",
    "Rempah Basah (Rimpang)","Rempah Daun","Kelas Negatif",
]

VERIFIED   = "terverifikasi-umum"
UNVERIFIED = "perlu-verifikasi"

# Root proyek = naik 2 level dari app/data/spices.py → RempahLens/
_ROOT = pathlib.Path(__file__).parent.parent.parent

def _first_img(kelas: str) -> str | None:
    """Cari gambar pertama di data/raw/<kelas>/ (di root proyek)."""
    base = _ROOT / "data" / "raw" / kelas
    if base.is_dir():
        for ext in ("*.jpg", "*.jpeg", "*.png"):
            imgs = sorted(base.glob(ext))
            if imgs:
                return str(imgs[0])
    return None


def get_sample_image(kelas: str) -> str | None:
    """Alias publik untuk _first_img — dipakai oleh halaman UI."""
    return _first_img(kelas)

SPICES = {
    "adas": {
        "nama": "Adas (Fennel)", "latin": "Foeniculum vulgare",
        "kategori": "Biji & Buah",
        "deskripsi": "Buah adas beraroma manis segar mirip anis; pada masakan "
            "Indonesia dipakai sebagai bumbu pengharum dan bahan jamu tradisional.",
        "wilayah": ["Jawa Tengah","Jawa Timur"], "status_wilayah": UNVERIFIED,
        "kandungan": "Anethole, fenchone, minyak atsiri",
        "manfaat": "Pelancar pencernaan; komponen jamu tradisional.",
        "fun_fact": "Di Eropa, adas dikenal sebagai fennel dan dipakai sejak zaman Yunani Kuno.",
        "sumber": "Status produksi provinsi perlu verifikasi BPS/Kementan.",
    },
    "andaliman": {
        "nama": "Andaliman", "latin": "Zanthoxylum acanthopodium",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Rempah khas Batak beraroma citrus dengan sensasi kebas di lidah; "
            "bahan wajib arsik dan berbagai masakan Sumatera Utara.",
        "wilayah": ["Sumatera Utara"], "status_wilayah": VERIFIED,
        "kandungan": "Minyak atsiri kaya linalool, sanshool",
        "manfaat": "Antioksidan alami; penambah cita rasa khas masakan Batak.",
        "fun_fact": "Sensasi kebas andaliman berasal dari sanshool — senyawa yang sama pada Sichuan pepper Tiongkok.",
        "sumber": "Literatur botani Zanthoxylum; pusat kuliner Batak Sumatera Utara.",
    },
    "asam jawa": {
        "nama": "Asam Jawa (Tamarind)", "latin": "Tamarindus indica",
        "kategori": "Biji & Buah",
        "deskripsi": "Polong asam manis yang menjadi penyedap masam alami pada "
            "sayur asem, ikan asam pedas, dan banyak masakan Nusantara.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Bali","Nusa Tenggara Barat"],
        "status_wilayah": VERIFIED,
        "kandungan": "Asam tartrat, serat, gula buah",
        "manfaat": "Penyedap masam alami; sumber antioksidan.",
        "fun_fact": "Kata 'tamarind' berasal dari bahasa Arab tamr hindi — kurma India.",
        "sumber": "Profil komoditas pekarangan Jawa-NTB (Kementan).",
    },
    "bawang bombai": {
        "nama": "Bawang Bombai", "latin": "Allium cepa",
        "kategori": "Bumbu Dapur",
        "deskripsi": "Bawang besar berdaging tebal, dasar hampir seluruh bumbu "
            "tumis dan sup; di Indonesia juga dipakai untuk acar.",
        "wilayah": ["Jawa Tengah","Jawa Barat"], "status_wilayah": VERIFIED,
        "kandungan": "Senyawa sulfur, quercetin, vitamin C",
        "manfaat": "Dasar aroma masakan; antioksidan quercetin.",
        "fun_fact": "Nama 'bombai' merujuk kota Bombay (Mumbai), India — asal bibit introduksi ke Nusantara.",
        "sumber": "Sentra produksi bawang bombai Jawa Tengah (Kementan).",
    },
    "bawang merah": {
        "nama": "Bawang Merah", "latin": "Allium cepa var. aggregatum",
        "kategori": "Bumbu Dapur",
        "deskripsi": "Bumbu dapur nomor satu Indonesia — hampir tidak ada "
            "masakan Nusantara yang absen rempah bersenyawa sulfur ini.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Nusa Tenggara Barat","Sumatera Utara"],
        "status_wilayah": VERIFIED,
        "kandungan": "Quercetin, allicin, senyawa sulfur, vitamin C",
        "manfaat": "Antioksidan; antiinflamasi alami; penambah imun.",
        "fun_fact": "Indonesia ekspor bawang merah ke 10+ negara dengan produksi ~1,5 juta ton/tahun (BPS, estimasi).",
        "sumber": "BPS: Statistik Tanaman Sayuran dan Buah-buahan Semusim Indonesia.",
    },
    "bawang putih": {
        "nama": "Bawang Putih", "latin": "Allium sativum",
        "kategori": "Bumbu Dapur",
        "deskripsi": "Siung bawang putih menjadi fondasi rasa gurih pada mayoritas "
            "masakan Indonesia; allicin terbentuk saat siung digerus atau diiris.",
        "wilayah": ["Jawa Tengah","Nusa Tenggara Barat","Sumatera Utara"],
        "status_wilayah": VERIFIED,
        "kandungan": "Allicin, senyawa sulfur organik",
        "manfaat": "Antibakteri alami; menurunkan kolesterol LDL; antioksidan.",
        "fun_fact": "Pyramid Mesir mencatat bawang putih sebagai suplemen stamina pekerja ~3.000 SM.",
        "sumber": "Sentra produksi bawang putih — Kementan; Temanggung & NTB sebagai sentra utama.",
    },
    "biji ketumbar": {
        "nama": "Biji Ketumbar", "latin": "Coriandrum sativum",
        "kategori": "Biji & Buah",
        "deskripsi": "Biji kecil harum manis yang mendasari bumbu rendang, opor, "
            "dan gulai; berbeda aroma dengan daun ketumbar segar.",
        "wilayah": ["Jawa","Bali"], "status_wilayah": UNVERIFIED,
        "kandungan": "Linalool, asam lemak, monoterpena",
        "manfaat": "Antioksidan; pelancar pencernaan.",
        "fun_fact": "Ketumbar ditemukan di makam Ramses II (~1200 SM) — salah satu rempah tertua dunia.",
        "sumber": "Status produksi provinsi perlu verifikasi BPS/Kementan.",
    },
    "bukan rempah": {
        "nama": "Bukan Rempah", "latin": "—",
        "kategori": "Kelas Negatif",
        "deskripsi": "Kelas negatif dalam dataset — gambar yang bukan merupakan rempah "
            "Indonesia. Model akan mengeluarkan prediksi ini bila citra tidak cocok "
            "dengan 30 kelas rempah.",
        "wilayah": [], "status_wilayah": VERIFIED,
        "kandungan": "—",
        "manfaat": "Kelas cadangan untuk mencegah false-positive.",
        "fun_fact": "Kelas negatif penting agar model tidak memaksa setiap foto menjadi rempah.",
        "sumber": "Arsitektur dataset — kelas penolak.",
    },
    "bunga lawang": {
        "nama": "Bunga Lawang (Star Anise)", "latin": "Illicium verum",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Buah berbentuk bintang beraroma anise kuat; bahan utama "
            "rendang Sumatera dan campuran bumbu bakso serta kolak.",
        "wilayah": ["Sumatera Barat","Sumatera Utara"], "status_wilayah": UNVERIFIED,
        "kandungan": "Trans-anethole (hingga 90%), linalool",
        "manfaat": "Antifungal; antibakteri; sumber antioksidan.",
        "fun_fact": "Meski mirip aroma adas, bunga lawang dan adas berbeda genus — kesamaan rasa karena sama-sama kaya anethole.",
        "sumber": "Status produksi perlu verifikasi BPS/Kementan.",
    },
    "cengkeh": {
        "nama": "Cengkeh", "latin": "Syzygium aromaticum",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Kuncup bunga kering kaya eugenol; selama berabad-abad menjadi "
            "komoditas rempah paling berharga di dunia dan penyebab Penjelajahan Eropa ke Nusantara.",
        "wilayah": ["Maluku Utara","Sulawesi Selatan","Sulawesi Tengah","Maluku"],
        "status_wilayah": VERIFIED,
        "kandungan": "Eugenol (70–90%), beta-caryophyllene, asetil eugenol",
        "manfaat": "Antiseptik alami; pereda nyeri gigi; antioksidan kuat.",
        "fun_fact": "Kepulauan Ternate & Tidore (Maluku Utara) pernah menjadi satu-satunya penghasil cengkeh dunia abad ke-15.",
        "sumber": "Sejarah rempah Maluku (Ricklefs, A History of Modern Indonesia); Kementan, profil cengkeh.",
    },
    "daun jeruk": {
        "nama": "Daun Jeruk Purut", "latin": "Citrus hystrix",
        "kategori": "Rempah Daun",
        "deskripsi": "Daun kembar bertangkai khas aroma citrus segar; "
            "essential di rendang, opor, pepes, dan berbagai masakan berkuah.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Bali"], "status_wilayah": UNVERIFIED,
        "kandungan": "Minyak atsiri: sitronelal, linalool",
        "manfaat": "Penyegar masakan; komponen aromatik alami.",
        "fun_fact": "Daun jeruk purut dan kulit buahnya dipakai di Thailand sebagai 'kaffir lime' — nama yang kini dianggap kurang tepat secara kultural.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "daun kemangi": {
        "nama": "Daun Kemangi", "latin": "Ocimum basilicum var. citratum",
        "kategori": "Rempah Daun",
        "deskripsi": "Daun beraroma citrus-lemon segar; ulam wajib di lalapan, "
            "pepes, dan rawon.",
        "wilayah": ["Jawa","Sumatera"], "status_wilayah": UNVERIFIED,
        "kandungan": "Eugenol, linalool, sitral",
        "manfaat": "Antioksidan; sumber beta-karoten.",
        "fun_fact": "Kemangi Indonesia berbeda spesies dengan basil Italia — lebih lembut dan beraroma citrus.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "daun ketumbar": {
        "nama": "Daun Ketumbar (Cilantro)", "latin": "Coriandrum sativum",
        "kategori": "Rempah Daun",
        "deskripsi": "Daun muda ketumbar beraroma herbal segar; taburan sup, "
            "soto, dan hidangan berkuah.",
        "wilayah": ["Jawa","Bali"], "status_wilayah": UNVERIFIED,
        "kandungan": "Minyak atsiri, dekanal",
        "manfaat": "Penyegar hidangan; antioksidan.",
        "fun_fact": "Gen OR6A2 pada sebagian orang membuat daun ketumbar terasa seperti sabun — fenomena genetis nyata.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "daun salam": {
        "nama": "Daun Salam", "latin": "Syzygium polyanthum",
        "kategori": "Rempah Daun",
        "deskripsi": "Daun harum khas yang memperkaya aroma nasi uduk, rendang, "
            "semur, dan gulai; tidak sama dengan bay leaf Eropa.",
        "wilayah": ["Jawa","Kalimantan","Sumatera"], "status_wilayah": UNVERIFIED,
        "kandungan": "Eugenol, minyak atsiri, tanin",
        "manfaat": "Antioksidan; tradisional untuk menurunkan kadar gula darah.",
        "fun_fact": "Daun salam Indonesia berbeda genus dengan laurel/bay leaf Mediterania yang sama-sama dijuluki 'bay leaf'.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "jahe": {
        "nama": "Jahe", "latin": "Zingiber officinale",
        "kategori": "Rempah Basah (Rimpang)",
        "deskripsi": "Rimpang pedas hangat dengan gingerol aktif; bumbu rendang, "
            "wedang jahe, dan ratusan masakan Nusantara.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Sumatera Barat","Sulawesi"],
        "status_wilayah": VERIFIED,
        "kandungan": "Gingerol, shogaol, zingiberene",
        "manfaat": "Antiinflamasi; meredakan mual; menghangatkan tubuh.",
        "fun_fact": "Jahe merah mengandung gingerol lebih tinggi dibanding jahe biasa dan jahe gajah.",
        "sumber": "BPS Statistik Tanaman Obat; Kementan profil jahe.",
    },
    "jinten": {
        "nama": "Jinten (Cumin)", "latin": "Cuminum cyminum",
        "kategori": "Biji & Buah",
        "deskripsi": "Biji berbentuk lonjong beraroma earthy-pedas; komponen "
            "bumbu nasi biryani, kari, dan sate.",
        "wilayah": ["Jawa"], "status_wilayah": UNVERIFIED,
        "kandungan": "Cuminaldehyde, cymene, minyak atsiri",
        "manfaat": "Pelancar pencernaan; antioksidan.",
        "fun_fact": "Jinten dan adas hampir mirip secara visual — dibedakan dari aroma: jinten lebih earthy, adas lebih manis.",
        "sumber": "Status produksi perlu verifikasi BPS/Kementan.",
    },
    "kapulaga": {
        "nama": "Kapulaga", "latin": "Elettaria cardamomum",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Polong kecil hijau beraroma manis pedas segar; "
            "bumbu nasi biryani, kue khas, dan minuman rempah.",
        "wilayah": ["Jawa Barat","Sulawesi Selatan"], "status_wilayah": UNVERIFIED,
        "kandungan": "1,8-cineole (eucalyptol), linalool, alpha-terpineol",
        "manfaat": "Pelancar pencernaan; penyegar nafas alami.",
        "fun_fact": "Kapulaga adalah rempah termahal ketiga di dunia setelah saffron dan vanili.",
        "sumber": "Status produksi perlu verifikasi BPS/Kementan.",
    },
    "kayu manis": {
        "nama": "Kayu Manis (Cinnamon)", "latin": "Cinnamomum verum / C. cassia",
        "kategori": "Rempah Kayu & Kulit",
        "deskripsi": "Kulit batang kering beraroma manis hangat; bumbu nasi "
            "biryani, kue kering, dan minuman rempah.",
        "wilayah": ["Sumatera Barat","Sumatera Selatan","Jambi"],
        "status_wilayah": VERIFIED,
        "kandungan": "Cinnamaldehyde, eugenol, coumarin",
        "manfaat": "Antioksidan; tradisional untuk kontrol gula darah.",
        "fun_fact": "Indonesia merupakan salah satu pengekspor kayu manis (cassia) terbesar dunia — Kerinci, Sumatera Barat sebagai sentra.",
        "sumber": "Kementan profil kayu manis; BPS Statistik Tanaman Perkebunan.",
    },
    "kayu secang": {
        "nama": "Kayu Secang", "latin": "Caesalpinia sappan",
        "kategori": "Rempah Kayu & Kulit",
        "deskripsi": "Serutan kayu berwarna merah yang digunakan untuk minuman "
            "wedang uwuh dan sebagai pewarna alami merah pada kuliner.",
        "wilayah": ["Jawa Tengah","DI Yogyakarta"], "status_wilayah": VERIFIED,
        "kandungan": "Brazilin, brasilein (pigmen merah), flavonoid",
        "manfaat": "Antioksidan kuat; antiinflamasi; antibakteri.",
        "fun_fact": "Brazilwood pohon secang (sappanwood) diduga menjadi asal nama negara Brasil — pedagang Portugis menyamakan kayu Brazil dengan sappanwood Asia.",
        "sumber": "Sentra wedang uwuh Yogyakarta; literatur botani Caesalpinia.",
    },
    "kemiri": {
        "nama": "Kemiri", "latin": "Aleurites moluccanus",
        "kategori": "Biji & Buah",
        "deskripsi": "Biji berminyak yang dibakar atau disangrai sebagai "
            "pengental dan pengkaya rasa bumbu kari, rendang, dan rawon.",
        "wilayah": ["Sulawesi Utara","Maluku","Nusa Tenggara"],
        "status_wilayah": VERIFIED,
        "kandungan": "Lemak tinggi, protein, mineral",
        "manfaat": "Sumber lemak nabati; minyak kemiri tradisional untuk perawatan rambut.",
        "fun_fact": "Kemiri disebut 'kukui' di Hawaii dan menjadi pohon negara bagian Hawaii (State Tree of Hawaii).",
        "sumber": "Profil komoditas kemiri (Kementan); literatur botani Aleurites.",
    },
    "kemukus": {
        "nama": "Kemukus", "latin": "Piper cubeba",
        "kategori": "Biji & Buah",
        "deskripsi": "Lada berekor khas Jawa dengan aroma campuran lada dan kayu "
            "manis; bahan jamu dan bumbu langka masakan tradisional.",
        "wilayah": ["Jawa","Kalimantan"], "status_wilayah": UNVERIFIED,
        "kandungan": "Cubebine, caryophyllene, minyak atsiri",
        "manfaat": "Komponen jamu tradisional; antiseptik saluran kemih.",
        "fun_fact": "Kemukus pernah diperdagangkan di Eropa abad pertengahan sebagai 'tailed pepper' — alternatif lada hitam.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "kencur": {
        "nama": "Kencur", "latin": "Kaempferia galanga",
        "kategori": "Rempah Basah (Rimpang)",
        "deskripsi": "Rimpang beraroma unik campuran kapur dan kayu; bahan kunci "
            "beras kencur (minuman jamu Indonesia) dan bumbu masakan Jawa.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Bali"], "status_wilayah": VERIFIED,
        "kandungan": "Ethyl p-methoxycinnamate, kaempferol",
        "manfaat": "Antiinflamasi; bahan utama jamu beras kencur.",
        "fun_fact": "Kencur hanya tumbuh di Asia Tenggara dan Asia Selatan — tidak ada di masakan Eropa atau Afrika.",
        "sumber": "Profil tanaman obat kencur (BPOM); sentra kencur Jawa Tengah.",
    },
    "kluwek": {
        "nama": "Kluwek (Kepayang)", "latin": "Pangium edule",
        "kategori": "Biji & Buah",
        "deskripsi": "Biji hitam beracun sianida yang harus difermentasi dulu sebelum "
            "aman dimakan; sumber warna hitam pekat dan rasa khas rawon.",
        "wilayah": ["Jawa Timur","Jawa Tengah"], "status_wilayah": VERIFIED,
        "kandungan": "Asam sianida (sebelum fermentasi), flavonoid, protein",
        "manfaat": "Setelah fermentasi: penguat rasa khas rawon; antioksidan.",
        "fun_fact": "Kluwek mengandung asam sianida dan harus direndam berhari-hari untuk menghilangkan racun sebelum dikonsumsi.",
        "sumber": "Literatur botani Pangium edule; kuliner rawon Jawa Timur.",
    },
    "kunyit": {
        "nama": "Kunyit (Turmeric)", "latin": "Curcuma longa",
        "kategori": "Rempah Basah (Rimpang)",
        "deskripsi": "Rimpang kuning cerah kaya kurkumin; mewarnai dan memberi "
            "rasa pada nasi kuning, rendang, kari, dan ratusan masakan Nusantara.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Sumatera Barat","Sulawesi Selatan"],
        "status_wilayah": VERIFIED,
        "kandungan": "Kurkumin, desmethoxycurcumin, zingiberene",
        "manfaat": "Antiinflamasi kuat; antioksidan; tradisional untuk kesehatan hati.",
        "fun_fact": "India menghasilkan ~75% kunyit dunia — Indonesia penyuplai penting ekspor rempah kunyit Asia Tenggara.",
        "sumber": "BPS Statistik Tanaman Obat; Kementan profil kunyit.",
    },
    "lada": {
        "nama": "Lada (Merica)", "latin": "Piper nigrum",
        "kategori": "Biji & Buah",
        "deskripsi": "Lada hitam (buah utuh fermentasi) dan lada putih (buah "
            "dikupas); bumbu kepedasan paling universal di masakan dunia dan Nusantara.",
        "wilayah": ["Bangka Belitung","Kalimantan Barat","Sulawesi"],
        "status_wilayah": VERIFIED,
        "kandungan": "Piperin, karyofilen, monoterpenoid",
        "manfaat": "Meningkatkan penyerapan nutrisi; antioksidan; stimulan pencernaan.",
        "fun_fact": "Bangka Belitung (Lada Muntok) dan Kalimantan Barat (Lada Palembang) merupakan sentra lada putih berkualitas ekspor.",
        "sumber": "BPS Statistik Perkebunan Lada; Kementan profil lada.",
    },
    "lengkuas": {
        "nama": "Lengkuas (Galangal)", "latin": "Alpinia galanga",
        "kategori": "Rempah Basah (Rimpang)",
        "deskripsi": "Rimpang beraroma campuran jahe, kayu manis, dan lada; "
            "komponen wajib rendang, opor, gulai, dan soto.",
        "wilayah": ["Jawa","Sumatera","Kalimantan"], "status_wilayah": UNVERIFIED,
        "kandungan": "1'S-1'-acetoxychavicol acetate, galangin, kaempferol",
        "manfaat": "Antiinflamasi; antibakteri alami.",
        "fun_fact": "Di Thailand dan Asia Tenggara, lengkuas disebut 'galangal' — berbeda dengan fingerroot (temu kunci) yang sering disalahsebut galangal.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "pala": {
        "nama": "Pala (Nutmeg)", "latin": "Myristica fragrans",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Biji pala dan fuli (arillode merah) memberikan aroma warm-spicy "
            "unik; Banda Naira, Maluku adalah tanah air pala dunia.",
        "wilayah": ["Maluku","Maluku Utara","Sulawesi Utara"],
        "status_wilayah": VERIFIED,
        "kandungan": "Miristisin, elemicin, safrol, minyak atsiri",
        "manfaat": "Rempah masakan; aromatik tradisional; komponen bumbu potporri.",
        "fun_fact": "Perebutan monopoli pala dan cengkeh Banda Maluku memicu pembantaian bersejarah oleh VOC Belanda (1621).",
        "sumber": "Sejarah rempah Banda (Ricklefs); Kementan profil pala.",
    },
    "saffron": {
        "nama": "Saffron (Kunyit Iran)", "latin": "Crocus sativus",
        "kategori": "Biji & Buah",
        "deskripsi": "Benang stigma bunga krokus; rempah termahal di dunia. "
            "Meski bukan tanaman asli Indonesia, hadir dalam masakan nasi kebuli "
            "dan beberapa kuliner pengaruh Timur Tengah.",
        "wilayah": ["Tidak diproduksi di Indonesia — impor dari Iran/Kashmir"],
        "status_wilayah": VERIFIED,
        "kandungan": "Crocin (pigmen kuning), safranal, picrocrocin",
        "manfaat": "Antioksidan kuat; tradisional anti-depresan ringan.",
        "fun_fact": "1 kg saffron membutuhkan sekitar 150.000 bunga krokus — dipanen tangan satu per satu.",
        "sumber": "Status: tidak dibudidayakan di Indonesia; semua saffron di Indonesia adalah impor.",
    },
    "serai": {
        "nama": "Serai (Lemongrass)", "latin": "Cymbopogon citratus",
        "kategori": "Rempah Daun",
        "deskripsi": "Batang serai beraroma citrus segar; bahan wajib rendang, "
            "gulai, soto, dan minuman wedang.",
        "wilayah": ["Jawa","Sumatera","Bali"], "status_wilayah": UNVERIFIED,
        "kandungan": "Sitronelal, geraniol, neral",
        "manfaat": "Antioksidan; antimikroba; pelancar pencernaan.",
        "fun_fact": "Minyak serai (citronella) dipakai secara global sebagai pengusir serangga alami.",
        "sumber": "Status produksi perlu verifikasi BPS.",
    },
    "vanili": {
        "nama": "Vanili", "latin": "Vanilla planifolia",
        "kategori": "Bumbu Beraroma",
        "deskripsi": "Polong aromatik dari anggrek merambat; "
            "Indonesia adalah penghasil vanili terbesar kedua dunia setelah Madagaskar.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Bali","Sulawesi"],
        "status_wilayah": VERIFIED,
        "kandungan": "Vanillin (senyawa utama aroma), piperonal",
        "manfaat": "Penyedap dessert kelas dunia; antioksidan.",
        "fun_fact": "Vanili asli jauh lebih mahal dari vanillin sintetis — Indonesia punya peran ekspor penting vanili alam.",
        "sumber": "BPS Statistik Perkebunan; Kementan profil vanili.",
    },
    "wijen": {
        "nama": "Wijen", "latin": "Sesamum indicum",
        "kategori": "Biji & Buah",
        "deskripsi": "Biji kecil kaya minyak dan protein; taburan onde-onde, "
            "apem, dan bumbu pecel; minyak wijen harum dipakai dalam masakan Chinese-Indonesian.",
        "wilayah": ["Jawa Tengah","Jawa Timur","Nusa Tenggara Barat"],
        "status_wilayah": VERIFIED,
        "kandungan": "Sesamin, sesamolin, asam lemak tak jenuh, vitamin E",
        "manfaat": "Sumber antioksidan sesamin; minyak nabati berkualitas tinggi.",
        "fun_fact": "Wijen adalah salah satu tanaman minyak tertua — bukti budidaya sejak 3500 SM di India.",
        "sumber": "BPS Statistik Tanaman Pangan; Kementan profil wijen.",
    },
}
