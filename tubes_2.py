import streamlit as st
import time
import plotly.graph_objects as go
import numpy as np
import sys

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Analisi Algotitma Jabat Tangan", layout="centered")

# Custom CSS untuk mempercantik tampilan UI
st.markdown("""
    <style>
    .main { background-color: #f9f9f9; }
    .stMetric { 
        background-color: #ffffff; 
        padding: 15px; 
        border-radius: 10px; 
        border: 1px solid #e6e9ef;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05); 
    }
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI ALGORITMA ---

# Versi Iteratif: Menggunakan perulangan FOR (Deterministik)
def hitung_handshake_iteratif(n):
    total = 0
    for i in range(1, n + 1):
        total += (i - 1)
    return total

# Versi Rekursif: Menggunakan fungsi yang memanggil diri sendiri (Linear)
def hitung_handshake_rekursif(n):
    if n <= 1:
        return 0
    return (n - 1) + hitung_handshake_rekursif(n - 1)

# Fungsi untuk mengukur waktu eksekusi secara presisi
def measure_time(func, n_val):
    start = time.perf_counter()
    res = func(n_val)
    end = time.perf_counter()
    return res, (end - start) *1000  # Hasil dikonversi ke milidetik (ms)

# --- ANTARMUKA PENGGUNA (UI) ---
st.title("Analisis Algoritma Jabat Tangan")
st.write("Menganalisis perbandingan performa algoritma Jabat Tangan secara Iteratif vs Rekursif.")
st.markdown("---")

# Bagian 1: Input Data Manual
st.subheader("1. Input Parameter")
n_input = st.number_input("Masukkan Jumlah Orang (n):", min_value=1, max_value=2000, value=100, step=1)

# Persiapan Eksekusi
# Menaikkan limit rekursi agar tidak error saat input n besar
sys.setrecursionlimit(5000)

# Menjalankan fungsi dan mengukur waktu
res_it, time_it = measure_time(hitung_handshake_iteratif, n_input)
res_rek, time_rek = measure_time(hitung_handshake_rekursif, n_input)

# Menampilkan Hasil dalam bentuk Metric
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Total Jabat Tangan", value=f"{res_it}")
with col2:
    st.metric(label="Kompleksitas Teoretis", value="O(n)")

st.markdown("---")

# Bagian 2: Visualisasi Running Time
st.subheader("2. Grafik Running Time")

# Membuat sampling data (20 titik) untuk membentuk garis grafik yang halus
n_values = np.linspace(1, n_input, 20, dtype=int)
t_iter = []
t_rek = []

for v in n_values:
    _, ti = measure_time(hitung_handshake_iteratif, v)
    _, tr = measure_time(hitung_handshake_rekursif, v)
    t_iter.append(ti)
    t_rek.append(tr)

# Plotting menggunakan Plotly (Interaktif dan Halus)
fig = go.Figure()

# Garis Iteratif dengan Spline (Halus)
fig.add_trace(go.Scatter(
    x=n_values, 
    y=t_iter, 
    name='Iteratif',
    line=dict(shape='spline', color='#1f77b4', width=3),
    mode='lines+markers'
))

# Garis Rekursif dengan Spline (Halus)
fig.add_trace(go.Scatter(
    x=n_values, 
    y=t_rek, 
    name='Rekursif',
    line=dict(shape='spline', color='#ff7f0e', width=3, dash='dash'),
    mode='lines+markers'
))

fig.update_layout(
    xaxis_title="Jumlah Orang (n)",
    yaxis_title="Waktu Eksekusi (ms)",
    template="plotly_white",
    hovermode="x unified",
    legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
)

st.plotly_chart(fig, use_container_width=True)

# Bagian 3: Tabel Detail Perbandingan
st.subheader("3. Tabel Detail Analisis")
st.table({
    "Metode": ["Iteratif (Loop FOR)", "Rekursif (Linear)"],
    "Waktu Eksekusi (ms)": [f"{time_it:.6f}", f"{time_rek:.6f}"],
    "Jumlah Langkah": [f"{n_input} iterasi", f"{n_input} pemanggilan"],
    "Kompleksitas": ["O(n)", "O(n)"]
})

st.success("Analisis Selesai: Grafik di atas membuktikan bahwa kedua metode berjalan secara linear mengikuti pertumbuhan input n.")