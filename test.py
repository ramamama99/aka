import streamlit as st
import time
import pandas as pd
import sys

# Menaikkan batas rekursi untuk mendukung algoritma O(n) rekursif
sys.setrecursionlimit(10000)

# Variabel global untuk menghitung iterasi/panggilan agar signature fungsi tetap mirip pseudocode
counter = 0

# --- 1. Implementasi Algoritma Sesuai Pseudocode User ---

def isPrima(n):
    global counter
    counter = 0
    # algoritma
    if n <= 1:
        return False
    
    # for i = 2 to n - 1
    for i in range(2, n):
        counter += 1
        if n % i == 0:
            return False
            
    return True

def faktorPrima(n):
    global counter
    counter = 0
    factors = [] # untuk menampung output(i)
    # algoritma
    i = 2
    temp_n = n
    while temp_n > 1:
        counter += 1
        if temp_n % i == 0:
            factors.append(i) # output(i)
            temp_n = temp_n // i # n div i
        else:
            i = i + 1
    return factors

def isPrimaRek(n, i):
    global counter
    counter += 1
    # algoritma
    if n <= 1:
        return False
    
    if i == n:
        return True
    
    if n % i == 0:
        return False
    
    return isPrimaRek(n, i + 1)

def faktorPrimaRek(n, i, factors=None):
    global counter
    counter += 1
    if factors is None: factors = [] # inisialisasi list output
    
    # algoritma
    if n == 1:
        return factors
    
    if n % i == 0:
        factors.append(i) # output(i)
        return faktorPrimaRek(n // i, i, factors) # n div i
    else:
        return faktorPrimaRek(n, i + 1, factors)

# --- 2. Fungsi Analisis Utama ---

def run_analysis(N, func_type):
    global counter
    results = {}

    # --- Analisis Iteratif ---
    start_time_i = time.perf_counter()
    if func_type == 'isPrime':
        result = isPrima(N)
        count_i = counter
        output = f"{N} adalah Bilangan Prima" if result else f"{N} BUKAN Bilangan Prima"
    else: # primeFactors
        result = faktorPrima(N)
        count_i = counter
        output = " x ".join(map(str, result))
    
    end_time_i = time.perf_counter()
    time_i = (end_time_i - start_time_i) * 1_000_000  # Mikrodetik
    results['Iteratif'] = {'Waktu (µs)': time_i, 'Iterasi/Panggilan': count_i, 'Hasil': output}


    # --- Analisis Rekursif ---
    counter = 0 # reset counter sebelum rekursi
    start_time_r = time.perf_counter()
    try:
        if func_type == 'isPrime':
            result = isPrimaRek(N, 2)
            count_r = counter
            output = f"{N} adalah Bilangan Prima" if result else f"{N} BUKAN Bilangan Prima"
        else: # primeFactors
            result = faktorPrimaRek(N, 2)
            count_r = counter
            output = " x ".join(map(str, result))
    except RecursionError:
        count_r = counter
        output = "Error: Stack Overflow (N terlalu besar)"

    end_time_r = time.perf_counter()
    time_r = (end_time_r - start_time_r) * 1_000_000
    results['Rekursif'] = {'Waktu (µs)': time_r, 'Iterasi/Panggilan': count_r, 'Hasil': output}

    return results

# --- 3. Antarmuka Streamlit (UI) ---

st.set_page_config(page_title="Analisis Algoritma User", layout="wide")

st.title("🔬 Analisis Efisiensi Algoritma (Logika User)")
st.info("Algoritma ini sekarang menggunakan logika yang sama persis dengan pseudocode Anda.")

with st.sidebar:
    st.header("Konfigurasi")
    N = st.number_input("Masukkan N:", min_value=1, value=101, step=1)
    
    analysis_type = st.radio(
        "Pilih Tugas:",
        ('isPrime', 'primeFactors'),
        format_func=lambda x: "Cek Bilangan Prima" if x == 'isPrime' else "Faktorisasi Prima"
    )
    
    run_btn = st.button("Jalankan Analisis", type="primary")

if run_btn:
    res = run_analysis(N, analysis_type)
    
    # Tampilkan Tabel
    df = pd.DataFrame(res).T
    st.subheader(f"Hasil Analisis N = {N}")
    
    styled_df = df.copy()
    styled_df['Waktu (µs)'] = styled_df['Waktu (µs)'].map(lambda x: f"{x:,.2f} µs")
    styled_df['Iterasi/Panggilan'] = styled_df['Iterasi/Panggilan'].map(lambda x: f"{x:,.0f}")
    st.table(styled_df)

    # Tampilkan Grafik
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Perbandingan Waktu (µs)")
        chart_time = pd.DataFrame({
            'Metode': ['Iteratif', 'Rekursif'],
            'Waktu': [res['Iteratif']['Waktu (µs)'], res['Rekursif']['Waktu (µs)']]
        }).set_index('Metode')
        st.bar_chart(chart_time, color="#3498db")

    with col2:
        st.write("### Perbandingan Iterasi/Panggilan")
        chart_count = pd.DataFrame({
            'Metode': ['Iteratif', 'Rekursif'],
            'Jumlah': [res['Iteratif']['Iterasi/Panggilan'], res['Rekursif']['Iterasi/Panggilan']]
        }).set_index('Metode')
        st.bar_chart(chart_count, color="#e67e22")

    st.success(f"Hasil Akhir: {res['Iteratif']['Hasil']}")