import streamlit as st
import time
import plotly.graph_objects as go
import numpy as np
import sys
import pandas as pd

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Analisis Algoritma Jabat Tangan", layout="centered")

# Custom CSS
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

def hitung_handshake_iteratif(n):
    total = 0
    for i in range(1, n + 1):
        total += (i - 1)
    return total

def hitung_handshake_rekursif(n):
    if n <= 1:
        return 0
    return (n - 1) + hitung_handshake_rekursif(n - 1)

def measure_time(func, n_val, samples=5):
    if n_val == 0: return 0, 0
    exec_times = []
    for _ in range(samples):
        start = time.perf_counter()
        res = func(n_val)
        end = time.perf_counter()
        exec_times.append((end - start) * 1000)
    return res, np.mean(exec_times)

# --- ANTARMUKA PENGGUNA ---
st.title("Analisis Algoritma Jabat Tangan")
st.write("Data di tabel, grafik, dan metric sekarang tersinkronisasi sepenuhnya.")
st.markdown("---")

# Input Parameter
st.subheader("1. Input Parameter")
n_input = st.number_input("Masukkan Jumlah Orang (n):", min_value=1, max_value=2500, value=150, step=1)

sys.setrecursionlimit(5000)

# --- PROSES DATA (Satu sumber untuk semua) ---
# Membuat titik sampling
n_values = np.linspace(1, n_input, 20, dtype=int)
if n_input not in n_values:
    n_values = np.append(n_values, n_input)
    n_values.sort()

data_points = []

# Progress bar karena n=2500 dengan averaging butuh waktu sedikit lebih lama
progress_text = "Menghitung data..."
my_bar = st.progress(0, text=progress_text)

for i, v in enumerate(n_values):
    res_it, t_it = measure_time(hitung_handshake_iteratif, v)
    res_rek, t_rek = measure_time(hitung_handshake_rekursif, v)
    data_points.append({
        "n": v,
        "Iteratif_Waktu": t_it,
        "Rekursif_Waktu": t_rek,
        "Hasil": res_it
    })
    my_bar.progress((i + 1) / len(n_values))

my_bar.empty()

# Mengambil data terakhir (n_input) untuk Tabel dan Metric
final_data = data_points[-1]

# --- DISPLAY ---

# Bagian Metric
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Total Jabat Tangan", value=f"{final_data['Hasil']}")
with col2:
    st.metric(label="Waktu Rekursif (Terakhir)", value=f"{final_data['Rekursif_Waktu']:.4f} ms")

st.markdown("---")

# Bagian Grafik
st.subheader("2. Grafik Running Time")
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=[d['n'] for d in data_points], 
    y=[d['Iteratif_Waktu'] for d in data_points],
    name='Iteratif', mode='lines+markers', line=dict(color='#1f77b4')
))
fig.add_trace(go.Scatter(
    x=[d['n'] for d in data_points], 
    y=[d['Rekursif_Waktu'] for d in data_points],
    name='Rekursif', mode='lines+markers', line=dict(color='#ff7f0e', dash='dash')
))

fig.update_layout(
    xaxis_title="Jumlah Orang (n)",
    yaxis_title="Waktu Eksekusi (ms)",
    template="plotly_white",
    hovermode="x unified",
    yaxis=dict(tickformat=".4f") # Kunci format ms
)
st.plotly_chart(fig, use_container_width=True)

# Bagian Tabel (MENGAMBIL DARI DATA_POINTS TERAKHIR)
st.subheader("3. Tabel Detail Analisis")
st.table({
    "Metode": ["Iteratif (Loop FOR)", "Rekursif (Linear)"],
    "Waktu Eksekusi (ms)": [
        f"{final_data['Iteratif_Waktu']:.6f}", 
        f"{final_data['Rekursif_Waktu']:.6f}"
    ],
    "Jumlah Langkah": [f"{n_input} iterasi", f"{n_input} pemanggilan"],
    "Kompleksitas": ["O(n)", "O(n)"]
})

st.success("Analisis Selesai: Grafik di atas membuktikan bahwa kedua metode berjalan secara linear mengikuti pertumbuhan input n.")