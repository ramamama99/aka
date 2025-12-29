import streamlit as st
import matplotlib.pyplot as plt
import time
import sys

# Mengatur limit rekursi untuk menghindari error pada nilai N besar
sys.setrecursionlimit(10000)

# ---------------------------------------------------------
# 1. IMPLEMENTASI ALGORITMA SESUAI PSEUDOCODE
# ---------------------------------------------------------

def isPrimaIter(n):
    if n <= 1: return False
    for i in range(2, n):
        if n % i == 0: return False
    return True

def faktorPrimaIter(n):
    i = 2
    temp_n = n
    while temp_n > 1:
        if temp_n % i == 0:
            temp_n //= i
        else:
            i += 1

def isPrimaRek(n, i):
    if n <= 1: return False
    if i == n: return True
    if n % i == 0: return False
    return isPrimaRek(n, i + 1)

def faktorPrimaRek(n, i):
    if n == 1: return
    if n % i == 0:
        faktorPrimaRek(n // i, i)
    else:
        faktorPrimaRek(n, i + 1)

# ---------------------------------------------------------
# 2. ANTARMUKA STREAMLIT
# ---------------------------------------------------------

st.set_page_config(page_title="Tubes AKA - Total Running Time", layout="centered")
st.title("📊 Analisis Total Running Time")
st.write("Menghitung total waktu eksekusi (isPrima + faktorPrima) per kategori.")

# Pilihan Kategori dan Input N
kategori = st.radio("Pilih Kategori Algoritma yang ingin diuji:", ("Iteratif", "Rekursif"))
n_val = st.number_input("Masukkan nilai N:", min_value=2, value=500)

if st.button("⚡ Jalankan Pengujian"):
    # Mulai hitung total waktu
    start_total = time.perf_counter()

    if kategori == "Iteratif":
        # Jalankan keduanya secara berurutan
        isPrimaIter(n_val)
        faktorPrimaIter(n_val)
    else:
        # Jalankan keduanya secara berurutan
        isPrimaRek(n_val, 2)
        faktorPrimaRek(n_val, 2)

    end_total = time.perf_counter()
    
    # Hitung total dalam mikrosekon (μs)
    total_time_us = (end_total - start_total) * 1_000_000

    # ---------------------------------------------------------
    # 3. VISUALISASI BAR CHART
    # ---------------------------------------------------------
    
    fig, ax = plt.subplots(figsize=(6, 5))
    color = '#3498db' if kategori == "Iteratif" else '#9b59b6'
    
    bar = ax.bar([kategori], [total_time_us], color=color, width=0.4)
    
    # Label nilai di atas bar
    ax.text(0, total_time_us, f'{total_time_us:.2f} μs', 
            va='bottom', ha='center', fontweight='bold', fontsize=12)

    ax.set_ylabel('Total Waktu (Mikrosekon - μs)')
    ax.set_title(f'Total Running Time {kategori} (N = {n_val})\n[isPrima + faktorPrima]', fontweight='bold')
    ax.set_ylim(0, total_time_us * 1.2) # Beri ruang di atas untuk label
    
    st.pyplot(fig)

    # Info Analisis untuk Laporan
    st.success(f"**Total Eksekusi Selesai!**")
    st.info(f"""
    **Detail Analisis (N = {n_val}):**
    - Kategori yang dipilih: **{kategori}**
    - Total Waktu Eksekusi: **{total_time_us:.2f} μs**
    
    **Penjelasan untuk Laporan:**
    Running time total ini mencakup pemrosesan pengecekan sifat prima sekaligus penguraian faktor-faktor primanya. 
    Karena keduanya memiliki kompleksitas $O(n)$, maka total waktu $T_{total}(n) = T_{prima}(n) + T_{faktor}(n)$ 
    tetap menghasilkan kelas kompleksitas linear $O(n)$.
    """)