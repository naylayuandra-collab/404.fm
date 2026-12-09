import streamlit as st
import random
import urllib.parse

st.set_page_config(page_title="404.fm", page_icon="🟢", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #121212; color: white; }
    .card { background-color: #181818; padding: 20px; border-radius: 12px; border: 2px solid #1DB954; margin-top: 15px; }
    </style>
""", unsafe_allow_html=True)

data_vibe = {
    "1. OMG DIKEJAR DEADLINE": {
        "lagu": ["Hindia - Evaluasi", "Tulus - Manusia Kuat", "Nadin Amizah - Bertaut", "Sal Priadi - Gala Bunga Matahari", "Feby Putri - Runtuh", "Hindia - Secukupnya", "Tulus - Diri", "Idgitaf - Takut", "Coldplay - Fix You", "Kunto Aji - Rehat"],
        "julukan": ["pejuang tugas", "kurang tidur", "butuh kopi", "lembur terus"],
        "saran": "kerjain pelan-pelan aja, yang penting selesai tepat waktu."
    },
    "2. Falling in love": {
        "lagu": ["Hivi! - Remaja", "Rizky Febian - Bermuara", "Taylor Swift - Lover", "Yovie & Nuno - Janji Suci", "Nadhif Basalamah - Penjaga Hati", "Sal Priadi - Dari Planet Lain", "Maliq & D'Essentials - Adu Rayu", "Tiara Andini - Kupu-Kupu", "Bruno Major - Easily", "Maliq & D'Essentials - Kita Bikin Romantis"],
        "julukan": ["lagi senyum-senyum sendiri", "mood bagus", "full senyum"],
        "saran": "semoga harimu lancar terus ya, jangan lupa sapa dia."
    },
    "3. Mode lock in boss": {
        "lagu": ["Imagine Dragons - Believer", "OneRepublic - Counting Stars", "Eminem - Lose Yourself", "Feast - Peradaban", "The Script - Hall of Fame", "Alan Walker - Faded", "Queen - Don't Stop Me Now", "Kanye West - Stronger", "Blackpink - How You Like That", "NewJeans - Super Shy"],
        "julukan": ["lagi fokus banget", "mode serius", "anti ganggu", "produktif"],
        "saran": "fokusmu lagi bagus banget, lanjutin sampai target hari ini beres."
    },
    "4. Chill": {
        "lagu": ["Juicy Luicy - Sialan", "Bernadya - Untungnya, Bumi Masih Berputar", "Reality Club - Anything You Want", "Hindia - Rumah Ke Rumah", "Sheila On 7 - Hari Bersamanya", "RAN - Dekat di Hati", "Lomba Sihir - Hati dan Paru-Paru", "Bruno Mars - Leave The Door Open", "NIKI - Every Summertime", "Payung Teduh - Angin Pujaan Hujan"],
        "julukan": ["mode santai", "bebas tugas", "waktunya istirahat", "jam kosong"],
        "saran": "nikmatin waktu santaimu, sekali-sekali istirahat itu wajib."
    },
    "5. GAMOOONNNN": {
        "lagu": ["Bernadya - Satu Bulan", "Bernadya - Kata Mereka Ini Berlebihan", "Bernadya - Lama-Lama", "Bernadya - Kini Mereka Tahu", "Juicy Luicy - Lantas", "Juicy Luicy - Tampar", "Juicy Luicy - Tanpa Tergesa", "Juicy Luicy - Mawar Jingga", "Mahalini - Sial", "Mahalini - Melawan Restu"],
        "julukan": ["lagi kepikiran masa lalu", "susah move on", "galau tengah malam"],
        "saran": "dengerin lagunya sampai puas, habis itu pelan-pelan lupain ya."
    }
}
st.markdown("""
    <style>
        label, .stRadio label, .stSlider label {
            color: #E5E5E5 !important;
            font-weight: 500 !important;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #1DB954;'>🟢 404.fm</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #B3B3B3; font-style: italic;'>curated for your current state.</p>", unsafe_allow_html=True)
st.write("---")

# 1. Input Identitas & Mode Kurasi
nama = st.text_input("nama kamu:")
mode_kurasi = st.radio(
    "mode kurasi:",
    ["Acak sesuai Current State", "Filter Artis Spesifik"],
    horizontal=True
)
situasi = st.selectbox("current state:", list(data_vibe.keys()))
semua_lagu_kategori = data_vibe[situasi]["lagu"]

# 2. Input Dinamis Berdasarkan Mode (Tanpa Kontradiksi)
if mode_kurasi == "Acak sesuai Current State":
    maks_acak = min(10, len(semua_lagu_kategori))
    jumlah_lagu = st.slider("jumlah lagu yang diinginkan:", 1, maks_acak, min(5, maks_acak))
else:
    hitungan_artis = {}
    for lagu in semua_lagu_kategori:
        nama_artis = lagu.split(" - ")[0].strip() if " - " in lagu else lagu.split("-")[0].strip()
        hitungan_artis[nama_artis] = hitungan_artis.get(nama_artis, 0) + 1

    opsi_artis = [f"{artis} ({jml} lagu)" for artis, jml in sorted(hitungan_artis.items())]
    artis_pilihan = st.selectbox("pilih artis (otomatis sesuai state):", opsi_artis)

platform = st.radio("putar di platform:", ["Spotify", "YouTube Music"], horizontal=True)

# 3. Eksekusi Rekomendasi
if st.button("buat playlist", type="primary"):
    if nama.strip() == "":
        st.warning("isi dulu nama kamu ya!")
    else:
        info = data_vibe[situasi]

        if mode_kurasi == "Acak sesuai Current State":
            daftar_lagu = random.sample(semua_lagu_kategori, jumlah_lagu)
            sub_info = f"Mode Acak • {len(daftar_lagu)} Lagu"
        else:
            artis_target = artis_pilihan.rsplit(" (", 1)[0]
            daftar_lagu = [
                lagu for lagu in semua_lagu_kategori
                if (lagu.split(" - ")[0].strip() if " - " in lagu else lagu.split("-")[0].strip()) == artis_target
            ]
            sub_info = f"Artis: {artis_target} • {len(daftar_lagu)} Lagu Tersedia"

        # Kartu Ringkasan
        st.markdown(f"""
            <div class="card">
                <h3 style="color: #FFFFFF; text-align: center;">playlist buat {nama}</h3>
                <p style="color: #FACC15; text-align: center; font-weight: bold;">{situasi} ({platform})</p>
                <p style="color: #4ADE80; text-align: center; font-size: 13px; margin-top: -8px;">{sub_info}</p>
                <p style="color: #B3B3B3; font-style: italic; text-align: center;">"{info['saran']}"</p>
            </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.subheader("Daftar Rekomendasi Lagu:")

        for i, lagu in enumerate(daftar_lagu, start=1):
            query = urllib.parse.quote(lagu)
            if platform == "Spotify":
                url = f"https://open.spotify.com/search/{query}"
                warna_tombol = "#1DB954"
                warna_teks = "#121212"
            else:
                url = f"https://music.youtube.com/search?q={query}"
                warna_tombol = "#FF0000"
                warna_teks = "#FFFFFF"

            st.markdown(f"""
                <div style="display: flex; justify-content: space-between; align-items: center; background-color: #282828; padding: 10px 15px; border-radius: 8px; margin-bottom: 8px;">
                    <span style="color: white;"><b>{i}.</b> {lagu}</span>
                    <a href='{url}' target='_blank' style="background-color: {warna_tombol}; color: {warna_teks}; padding: 5px 12px; border-radius: 5px; text-decoration: none; font-weight: bold; font-size: 13px;">Putar ↗</a>
                </div>
            """, unsafe_allow_html=True)