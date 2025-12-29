import streamlit as st
import time
import plotly.graph_objects as go
import numpy as np
import sys

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Analisis Algoritma Jabat Tangan", layout="wide")

# Custom CSS untuk tampilan Metric
st.markdown("""
    <style>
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
    # Pastikan memanggil nama fungsi yang benar (hitung_handshake_rekursif)
    return (n - 1) + hitung_handshake_rekursif(n - 1)

def measure_time(func, n_val, samples=7):
    if n_val == 0: return 0, 0
    exec_times = []
    for _ in range(samples):
        start = time.perf_counter()
        res = func(n_val)
        end = time.perf_counter()
        exec_times.append((end - start) * 1000) # Konversi ke ms
    return res, np.mean(exec_times)

# --- ANTARMUKA PENGGUNA ---
st.title("Analisis Algoritma Jabat Tangan")
st.write("Perbandingan performa Iteratif vs Rekursif dengan sinkronisasi satuan Milidetik (ms).")
st.markdown("---")

st.subheader("1. Input Parameter")
n_input = st.number_input("Masukkan Jumlah Orang (n):", min_value=1, max_value=2500, value=18, step=1)

# Menaikkan limit rekursi untuk input besar
sys.setrecursionlimit(5000)

# --- PROSES DATA (SUMBER TUNGGAL) ---
n_values = np.linspace(1, n_input, 20, dtype=int)
if n_input not in n_values:
    n_values = np.append(n_values, n_input)
    n_values.sort()

data_points = []
my_bar = st.progress(0, text="Menghitung performa...")

for i, v in enumerate(n_values):
    _, t_it = measure_time(hitung_handshake_iteratif, int(v))
    res_rek, t_rek = measure_time(hitung_handshake_rekursif, int(v))
    data_points.append({
        "n": int(v),
        "Iteratif_Waktu": round(t_it, 6),
        "Rekursif_Waktu": round(t_rek, 6),
        "Hasil": res_rek
    })
    my_bar.progress((i + 1) / len(n_values))

my_bar.empty()

# Mengambil data terakhir untuk tampilan atas
final_data = data_points[-1]

# --- DISPLAY METRIC (Bagian yang kamu minta) ---
# Menggunakan 3 kolom agar rapi: Hasil Total, Waktu Iteratif, dan Waktu Rekursif
m_col1, m_col2, m_col3 = st.columns(3)

with m_col1:
    st.metric(label="Total Jabat Tangan", value=f"{final_data['Hasil']}")

with m_col2:
    st.metric(label="Waktu Iteratif (ms)", value=f"{final_data['Iteratif_Waktu']:.6f}")

with m_col3:
    st.metric(label="Waktu Rekursif (ms)", value=f"{final_data['Rekursif_Waktu']:.6f}")

st.markdown("---")

# Bagian Grafik
st.subheader("2. Grafik Running Time")
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=[d['n'] for d in data_points], 
    y=[d['Iteratif_Waktu'] for d in data_points],
    name='Iteratif', mode='lines+markers', line=dict(color='#1f77b4'),
    hovertemplate='n: %{x}<br>Waktu: %{y:.6f} ms<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=[d['n'] for d in data_points], 
    y=[d['Rekursif_Waktu'] for d in data_points],
    name='Rekursif', mode='lines+markers', line=dict(color='#ff7f0e', dash='dash'),
    hovertemplate='n: %{x}<br>Waktu: %{y:.6f} ms<extra></extra>'
))

fig.update_layout(
    xaxis_title="Jumlah Orang (n)",
    yaxis_title="Waktu Eksekusi (ms)",
    template="plotly_white",
    hovermode="x unified",
    yaxis=dict(tickformat=".4f", exponentformat="none") 
)
st.plotly_chart(fig, use_container_width=True)

# Bagian Tabel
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