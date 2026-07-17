import streamlit as st
import pandas as pd
import pickle
import os

# ==========================================
# 1. KONFIGURASI HALAMAN DASAR
# ==========================================
st.set_page_config(page_title="NIDS Ultra-Fast Analyzer", page_icon="🛡️", layout="wide")

# ==========================================
# 2. SISTEM PATHING ANTI-BADAI
# ==========================================
# Mencari tahu secara absolut di mana file app.py ini berada, lalu melangkah ke folder models
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.abspath(os.path.join(CURRENT_DIR, '..', 'models', 'best_model.pkl'))

# ==========================================
# 3. FUNGSI LOAD MODEL (Dengan Caching biar cepat)
# ==========================================
@st.cache_resource
def load_model_data(path):
    if not os.path.exists(path):
        return None, None
    with open(path, 'rb') as f:
        saved_data = pickle.load(f)
    return saved_data['model'], saved_data['features']

model, features = load_model_data(MODEL_PATH)

# ==========================================
# 4. HEADER APLIKASI
# ==========================================
st.title("NIDS Ultra-Fast Analyzer")
st.markdown("Sistem Deteksi Intrusi Jaringan (NIDS) yang dioptimalkan hanya menggunakan **5 Parameter Krusial** berbasis *Machine Learning*.")

# Jika model belum di-training atau file tidak ketemu, hentikan eksekusi UI
if model is None:
    st.error(f"Model belum ditemukan di direktori: {MODEL_PATH}")
    st.stop()

# ==========================================
# 5. NAVIGASI TABS (Memenuhi Syarat UAS Soal 4)
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs(["🚀 Model Demo", "📊 Dashboard EDA", "🧠 Interpretasi Hasil", "📚 Dokumentasi"])

# --- TAB 1: MODEL DEMO ---
with tab1:
    st.subheader("Input Parameter Paket Jaringan")
    st.markdown("Masukkan nilai metrik lalu lintas jaringan untuk mendeteksi apakah paket tersebut normal atau sebuah serangan.")
    
    # Bikin form input dinamis berdasarkan 5 fitur andalanmu
    user_input = {}
    col1, col2 = st.columns(2)
    
    for i, feature in enumerate(features):
        with col1 if i % 2 == 0 else col2:
            # Default value 0.0
            user_input[feature] = st.number_input(f"Masukkan nilai untuk {feature}:", value=0.0, format="%.2f")
            
    st.divider()
    
    if st.button("Analisis Paket Sekarang", use_container_width=True):
        input_df = pd.DataFrame([user_input])
        
        # Eksekusi Prediksi
        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1]
        
        if prediction == 1:
            st.error(f"🚨 ANOMALI/SERANGAN TERDETEKSI! (Probabilitas: {probability:.2%})")
            st.markdown("Paket jaringan ini memiliki pola yang sangat mirip dengan perilaku eksploitasi pada dataset UNSW-NB15.")
        else:
            st.success(f"✅ LALU LINTAS AMAN (Probabilitas Serangan: {probability:.2%})")
            st.markdown("Paket jaringan ini teridentifikasi sebagai aktivitas wajar.")

# --- TAB 2: DASHBOARD EDA ---
with tab2:
    st.subheader("Dashboard Exploratory Data Analysis (EDA)")
    st.info("Sistem ini membuktikan bahwa arsitektur NIDS yang rumit dapat disederhanakan tanpa kehilangan performa.")
    st.markdown("Berdasarkan evaluasi *Feature Importance* menggunakan algoritma *Random Forest*, kita berhasil memangkas lebih dari 40 atribut asli pada dataset UNSW-NB15 menjadi hanya **5 atribut paling krusial**.")
    st.markdown("* **Tujuan Reduksi:** Memastikan model sangat ringan, proses inferensi cepat, dan cocok untuk ditanamkan (*deployment*) pada perangkat *resource-constrained* seperti *router* IoT.")
    st.markdown(f"* **Fitur Terpilih:** {', '.join(features)}")

# --- TAB 3: INTERPRETASI HASIL ---
with tab3:
    st.subheader("Bagaimana AI Mengambil Keputusan?")
    st.markdown("Berdasarkan ekstraksi visualisasi SHAP (SHapley Additive exPlanations), model XGBoost kita sangat bergantung pada:")
    st.markdown(f"* **Parameter TTL (ct_state_ttl, sttl):** Nilai *Time to Live* sering menjadi indikator mutlak karena *attacker* sering memanipulasi struktur dasar paket untuk menghindari deteksi atau melakukan *scanning* jaringan.")
    st.markdown(f"* **Parameter Beban Jaringan (sload, dload, rate):** Lonjakan *load* data atau jumlah transmisi (*rate*) paket per detik secara drastis merupakan karakteristik utama dari serangan *Denial of Service* (DoS) maupun aksi *Brute Force*.")

# --- TAB 4: DOKUMENTASI ---
with tab4:
    st.subheader("Dokumentasi Sistem")
    st.markdown("**1. Sumber Data:** Dataset UNSW-NB15 (Standard Industri Keamanan Siber)")
    st.markdown("**2. Algoritma Prediksi:** XGBoost Classifier")
    st.markdown("**3. Metodologi:** *End-to-End Machine Learning Pipeline* (EDA -> Pemodelan -> Evaluasi SHAP -> Streamlit Deployment)")
    st.markdown("**4. Cara Penggunaan:** Masukkan angka hasil ekstraksi *network traffic* ke dalam form di tab **Model Demo**, klik tombol analisis, dan *decision engine* akan segera memberikan vonis secara *real-time*.")
