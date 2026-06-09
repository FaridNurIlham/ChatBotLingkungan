import streamlit as st
from FSM import EcoFSM

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="🌍 EcoHero Challenge Bot",
    page_icon="🌱",
    layout="wide"
)

# =====================================
# CSS
# =====================================
st.markdown("""
<style>

.main {
    background-color: #eff8ef;
}

.block-container {
    padding: 1.5rem 1.5rem 2rem;
}

.stMetric {
    background: linear-gradient(180deg, #ffffff 0%, #ecfff0 100%);
    padding: 16px;
    border-radius: 18px;
    border: 1px solid rgba(46, 139, 87, 0.18);
    box-shadow: 0 14px 40px rgba(46, 139, 87, 0.08);
}

.stMetric *,
.stMetric span,
.stMetric div {
    color: #0f2f1a !important;
}

.stMetric .stMetricValue,
.stMetric .css-1n1j5qk {
    font-weight: 700 !important;
    font-size: 1.6rem !important;
}

.stMetric .stMetricLabel,
.stMetric .css-1jnk0jw {
    color: #4a6c55 !important;
    font-size: 0.95rem !important;
}

.feature-box {
    padding: 18px;
    border-radius: 16px;
    background-color: #ffffff;
    border: 1px solid rgba(46, 139, 87, 0.14);
    margin-bottom: 14px;
    box-shadow: 0 10px 30px rgba(30, 60, 35, 0.06);
}

[data-theme="dark"] .main {
    background-color: #0a1b10 !important;
}

[data-theme="dark"] .block-container {
    background-color: transparent !important;
}

[data-theme="dark"] .stMetric {
    background-color: #11261a !important;
    border-color: rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 14px 40px rgba(0, 0, 0, 0.18) !important;
}

[data-theme="dark"] .stMetric *,
[data-theme="dark"] .stMetric span,
[data-theme="dark"] .stMetric div {
    color: #f7fff7 !important;
}

[data-theme="dark"] .stMetric .stMetricLabel,
[data-theme="dark"] .stMetric .css-1jnk0jw {
    color: #b9d6c0 !important;
}

[data-theme="dark"] .stMetric .stMetricValue,
[data-theme="dark"] .stMetric .css-1n1j5qk {
    color: #ffffff !important;
}

div[role="progressbar"] > div > div {
    background: linear-gradient(90deg, #2e8b57, #5fc98f) !important;
}

button, .stButton button {
    border-radius: 999px !important;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SESSION STATE
# =====================================
if "bot" not in st.session_state:

    st.session_state.bot = EcoFSM()

    st.session_state.history = [
        {
            "role": "assistant",
            "content": st.session_state.bot.get_response()
        }
    ]

bot = st.session_state.bot

# =====================================
# DATA USER
# =====================================
score = bot.score
badge = bot.engine.get_badge(score)
level = bot.engine.get_level(score)
progress = bot.engine.get_progress(score)

# =====================================
# HEADER
# =====================================
st.title("🌍 EcoHero Challenge Bot")

st.caption(
    "Chatbot Edukasi Lingkungan Berbasis FSM"
)

st.divider()

# =====================================
# METRIC
# =====================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🏆 Skor", score)

with col2:
    st.metric("⭐ Level", level)

with col3:
    st.metric("🎖️ Badge", badge)

with col4:
    st.metric(
        "📈 Progress",
        f"{int(progress * 100)}%"
    )

st.progress(progress)

st.divider()

# =====================================
# TABS
# =====================================
tab1, tab2, tab3 = st.tabs(
    [
        "💬 EcoBot",
        "🌍 Fitur",
        "📖 Panduan"
    ]
)

# =====================================
# TAB CHAT
# =====================================
with tab1:

    col_chat, col_info = st.columns([3, 1])

    # ===============================
    # CHAT AREA
    # ===============================
    with col_chat:

        chat_container = st.container(height=500)

        with chat_container:

            for msg in st.session_state.history:

                with st.chat_message(
                    msg["role"]
                ):
                    st.markdown(
                        msg["content"]
                    )

        prompt = st.chat_input(
            "Ketik challenge, kuis, aksi, simulasi, karbon, tips..."
        )

        if prompt:

            st.session_state.history.append(
                {
                    "role": "user",
                    "content": prompt
                }
            )

            bot.step(prompt)

            st.session_state.history.append(
                {
                    "role": "assistant",
                    "content": bot.get_response()
                }
            )

            st.rerun()

    # ===============================
    # INFO PANEL
    # ===============================
    with col_info:

        st.subheader("📌 Status")

        st.info(
            f"State Saat Ini:\n\n{bot.state.name}"
        )

        st.markdown("---")

        st.subheader("👤 Profil")

        st.write(
            f"🏆 Skor : {score}"
        )

        st.write(
            f"⭐ Level : {level}"
        )

        st.write(
            f"🎖️ Badge : {badge}"
        )

        st.markdown("---")

        if st.button(
            "🔄 Reset Bot"
        ):

            st.session_state.bot = EcoFSM()

            st.session_state.history = [
                {
                    "role": "assistant",
                    "content":
                    st.session_state.bot.get_response()
                }
            ]

            st.rerun()

# =====================================
# TAB FITUR
# =====================================
with tab2:

    st.header(
        "🌍 Fitur EcoHero Bot"
    )

    st.markdown("""
### 🌱 Daily Eco Challenge
Menjawab tantangan harian ramah lingkungan.

### ❓ Kuis Lingkungan
Menguji pengetahuan tentang lingkungan.

### 🌳 Eco Action Tracker
Mencatat aktivitas ramah lingkungan.

### 🎯 Misi Harian
Menampilkan target kegiatan ramah lingkungan.

### 🌍 Eco Simulator
Simulasi pengambilan keputusan yang berdampak pada lingkungan.

### 🌫️ Kalkulator Jejak Karbon
Menghitung estimasi emisi CO₂ berdasarkan kendaraan dan jarak tempuh.

### 💡 Eco Tips Assistant
Memberikan tips menjaga lingkungan.

### 🏆 Skor & Badge
Mengumpulkan poin dan meningkatkan level pengguna.
""")

# =====================================
# TAB PANDUAN
# =====================================
with tab3:

    st.header(
        "📖 Cara Menggunakan"
    )

    st.markdown("""
### 🌱 Challenge

Ketik:

challenge

Lalu jawab:

ya / tidak

---

### ❓ Kuis

Ketik:

kuis

Lalu jawab:

a atau b

---

### 🌳 Action Tracker

Ketik:

aksi

Pilih:

1 = Menanam Pohon

2 = Membawa Tumbler

3 = Naik Sepeda

4 = Daur Ulang Sampah

---

### 🎯 Misi

Ketik:

misi

---

### 🌍 Simulator

Ketik:

simulasi

Pilih jawaban yang tersedia.

---

### 🌫️ Kalkulator Karbon

Ketik:

karbon

Pilih kendaraan:

motor
mobil
bus
kereta
sepeda

Masukkan jarak tempuh (km).

---

### 💡 Tips Lingkungan

Ketik:

tips

Pilih topik:

menghemat listrik
mencegah banjir
mengurangi sampah plastik
hemat air

---

### 🏆 Skor

Ketik:

skor
""")