import streamlit as st
import random
import os
BASE_DIR = os.path.dirname(__file__)
IMAGE_DIR = os.path.join(BASE_DIR, "images")

# Konfigurasi halaman
st.set_page_config(
    page_title="Referensi Outfit Wanita 💖",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS kustom
st.markdown("""
<style>
    .main {
        background-color: #FFF0F5;
        font-family: 'Chewy', cursive, sans-serif;
    }
    .stButton>button {
        background-color: #FFB6C1;
        color: white;
        border-radius: 20px;
        font-size: 16px;
        padding: 10px 20px;
    }
    .stButton>button:hover {
        background-color: #FF69B4;
    }
    .stSelectbox, .stTextInput {
        border-radius: 10px;
    }
    .sidebar .sidebar-content {
        background-color: #F8E8E8;
    }
    h1, h2, h3 {
        color: #FF1493;
        text-align: center;
    }
    .stImage {
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)

# Data Outfit
outfit_acara = {
    "Kerja Kantor": [
        "Blouse putih dengan rok pensil hitam dan heels",
        "Kemeja kotak-kotak dengan celana kulot dan loafers",
        "Dress midi dengan kardigan dan tas tote dan hijab segiempat",
        "blazer dengan celana kulot dan sepatu pantofel hijab pashmina",
        "turtleneck hitam dengan vest celana highweist dan sepatu heels dengan hijab segiempat"
    ],
    "Kencan": [
        "Dress panjang dengan heels tinggi",
        "cardigan  motif dengan rok plisket dan sepatu docmart",
        "Dress floral dengan sandal wedges dan aksesoris"
    ],
    "Hangout": [
        "cardigan kuning dengan rok jeans dan sneakeers",
        "Sweater oversized dengan celana cargo dan backpack",
        "Jumpsuit casual dengan sneakers putih"
    ],
    "Olahraga": [
        "Legging dengan rok atasan jaket dan sepatu yang nyaman",
        "Celana traning dengan kaos olahraga dan sepatu lari",
        "Tracksuit comfy dengan hoodie"
    ],
    "Acara Formal": [
        "Blazer dengan dress panjang",
        "Jumpsuit elegan dengan heels"
    ],
}

outfit_cuaca = {
    "Cerah": ["Dress floral ringan dengan sandal", "Blouse dengan shorts dan topi", "Cardigan warna cerah dan skirt midi"],
    "Hujan": ["Jas hujan dengan boots tinggi", "Poncho dengan celana yang nyaman dan payung", "jas hujan dengan sneakers dan tas waterproof"],
    "Dingin": ["Mantel tebal dengan scarf dan gloves", "Sweater turtleneck dengan pants", "Sweater panjang dengan boots", "hoodie dengan celana cutbray dan hijab segiempat"],
    "Panas": ["kaos berbahan tipis dengan celana longgar dan sendal", "Dress panjang berbahan katun", "kemeja katun dengan rok dan topi"]
}

color_combos = {
    "Merah": ["Dengan hitam untuk edgy", "Dengan putih untuk klasik", "Dengan cream untuk Feminim", "Dengan ivory untuk elegant"],
    "Biru": ["Dengan putih untuk fresh", "Dengan kuning untuk ceria", "Dengan pink untuk dreamy", "Dengan navy untuk santai"],
    "Hijau": ["Dengan coklat untuk earthy", "Dengan kuning untuk vibrant", "Dengan cream untuk soft"],
    "Kuning": ["Dengan biru untuk fresh", "Dengan hitam untuk bold", "Dengan pink untuk manis"],
    "Pink": ["Dengan putih untuk soft", "Dengan abu-abu untuk neutral", "Dengan biru untuk romantic"],
    "Hitam": ["Dengan merah untuk dramatic", "Dengan putih untuk monokrom", "Dengan emas untuk luxurious"],
    "Putih": ["Dengan biru untuk clean", "Dengan hitam untuk berkelas", "Dengan pink untuk feminine"]
}

# Halaman Home
def home_page():
    st.title("🏠 Home")
    st.markdown("""
    Selamat datang di **Referensi Outfit Wanita 💖**  
    Aplikasi ini membantu kamu memilih outfit sesuai:
    - 📌 **Acara**
    - 🌤 **Cuaca**
    - 🎨 **Kombinasi Warna**
    - ⭐ **Contoh Outfit dan Warna**

    Gunakan menu di sidebar untuk mulai eksplorasi ✨
    """)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image(
            os.path.join(IMAGE_DIR, "home.jpg"),
            caption="Inspirasi Outfit",
            width=300
        )

# Halaman Acara
def acara_page():
    st.title("📌 Acara")
    acara = st.selectbox("Pilih acara hari ini:", list(outfit_acara.keys()))
    if st.button("Dapatkan Saran Outfit! 🎉"):
        suggestion = random.choice(outfit_acara[acara])
        st.success(f"Outfit untuk {acara}: {suggestion} °❀⋆.ೃ࿔*")

# Halaman Cuaca
def weather_page():
    st.title("🌤 Cuaca dan Outfit")
    city = ["Jakarta", "Bogor", "Depok", "Tangerang", "Bekasi"]
    city = st.selectbox("Pilih kota kamu:", city)
    cuaca_options = ["Cerah", "Dingin", "Panas", "Hujan"]
    cuaca = st.selectbox("Pilih cuaca saat ini:", cuaca_options)
    if st.button("Outfit Berdasarkan Cuaca! ☁"):
        suggestion = random.choice(outfit_cuaca[cuaca])
        st.success(f"Di kota {city}, untuk cuaca {cuaca}, coba outfit: {suggestion}  ⋆.𐙚 ̊")

# Halaman Warna
def color_page():
    st.title("🎨 Kombinasi Warna")
    warna = st.selectbox("Pilih warna utama:", list(color_combos.keys()))
    if st.button("Dapatkan Kombinasi Warna! 🎨"):
        suggestion = random.choice(color_combos[warna])
        st.success(f"Kombinasi untuk warna {warna}: {suggestion}  .☘︎ ݁˖")

# Halaman Contoh Outfit
def contoh_outfit_page():
    st.title("⭐ Contoh Outfit dan Kombinasi Warna")
    st.markdown("Berikut beberapa gambar contoh outfit:")

    outfits = [
        ("kerja.jpeg", "Outfit kerja"),
        ("formal.jpeg", "Outfit formal"),
        ("hangout.jpeg", "Outfit hangout"),
        ("kencan.jpeg", "Outfit kencan"),
        ("olahraga.jpeg", "Outfit olahraga"),
        ("hujan.jpeg", "Outfit hujan"),
        ("cerah.jpeg", "Outfit cuaca cerah"),
        ("dingin.jpeg", "Outfit cuaca dingin"),
    ]

    for file, caption in outfits:
        st.image(
            os.path.join(IMAGE_DIR, file),
            caption=caption,
            use_column_width=True
        )

    st.markdown("---")
    st.markdown("### 🎨 Contoh Kombinasi Warna")

    colors = [
        ("merah.jpeg", "Kombinasi warna merah"),
        ("kuning.jpeg", "Kombinasi warna kuning"),
        ("hijau.jpeg", "Kombinasi warna hijau"),
        ("pink.jpeg", "Kombinasi warna pink"),
        ("biru.jpeg", "Kombinasi warna biru"),
        ("hitam.jpeg", "Kombinasi warna hitam"),
    ]

    for file, caption in colors:
        st.image(
            os.path.join(IMAGE_DIR, file),
            caption=caption,
            use_column_width=True
        )

# Sidebar Navigasi
st.sidebar.title("Your Assistant Outfit ✨")
page = st.sidebar.radio("Pilih Halaman:", ["🏠 Home", "📌 Acara", "🌤 Cuaca", "🎨 Warna", "⭐Contoh Outfit dan Kombinasi Warna"])

# Routing Halaman
if page == "🏠 Home":
    home_page()
elif page == "📌 Acara":
    acara_page()
elif page == "🌤 Cuaca":
    weather_page()
elif page == "🎨 Warna":
    color_page()
elif page == "⭐Contoh Outfit dan Kombinasi Warna":
    contoh_outfit_page()

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("Made with Kelompok 20 🎀")