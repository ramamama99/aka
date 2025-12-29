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

# --- 2. Fungsi Analisis Gabungan ---

def run_full_analysis(N):
    global counter
    all_results = {}

    # --- A. CEK PRIMA (Iteratif) ---
    start = time.perf_counter()
    res_bool = isPrima(N)
    time_val = (time.perf_counter() - start) * 1_000_000
    out_text = f"{N} adalah Bilangan Prima" if res_bool else f"{N} BUKAN Bilangan Prima"
    all_results['Cek Prima (Iteratif)'] = {'Waktu (µs)': time_val, 'Iterasi/Panggilan': counter, 'Hasil': out_text}

    # --- B. CEK PRIMA (Rekursif) ---
    counter = 0
    start = time.perf_counter()
    try:
        res_bool = isPrimaRek(N, 2)
        out_text = f"{N} adalah Bilangan Prima" if res_bool else f"{N} BUKAN Bilangan Prima"
    except RecursionError:
        out_text = "Error: Stack Overflow"
    time_val = (time.perf_counter() - start) * 1_000_000
    all_results['Cek Prima (Rekursif)'] = {'Waktu (µs)': time_val, 'Iterasi/Panggilan': counter, 'Hasil': out_text}

    # --- C. FAKTOR PRIMA (Iteratif) ---
    start = time.perf_counter()
    res_list = faktorPrima(N)
    time_val = (time.perf_counter() - start) * 1_000_000
    out_text = " x ".join(map(str, res_list))
    all_results['Faktorisasi (Iteratif)'] = {'Waktu (µs)': time_val, 'Iterasi/Panggilan': counter, 'Hasil': out_text}

    # --- D. FAKTOR PRIMA (Rekursif) ---
    counter = 0
    start = time.perf_counter()
    try:
        res_list = faktorPrimaRek(N, 2)
        out_text = " x ".join(map(str, res_list))
    except RecursionError:
        out_text = "Error: Stack Overflow"
    time_val = (time.perf_counter() - start) * 1_000_000
    all_results['Faktorisasi (Rekursif)'] = {'Waktu (µs)': time_val, 'Iterasi/Panggilan': counter, 'Hasil': out_text}

    return all_results

# --- 3. Antarmuka Streamlit (UI) ---

st.set_page_config(page_title="Analisis Efisiensi Lengkap", layout="wide")

st.title("🔬 Analisis Efisiensi Algoritma Iteratif & Rekursif")
st.markdown("Aplikasi ini secara otomatis menjalankan pengujian **Bilangan Prima** dan **Faktorisasi Prima** untuk membandingkan kinerjanya.")

with st.sidebar:
    st.header("Input Data")
    N = st.number_input("Masukkan angka N:", min_value=1, value=101, step=1)
    st.info("Algoritma ini menggunakan logika O(N).")
    run_btn = st.button("Jalankan Semua Analisis", type="primary")

if run_btn:
    results = run_full_analysis(N)
    
    # 1. Tabel Hasil
    st.subheader(f"Hasil Analisis Komprehensif untuk N = {N}")
    df = pd.DataFrame(results).T
    
    # Format angka agar rapi di tabel
    display_df = df.copy()
    display_df['Waktu (µs)'] = display_df['Waktu (µs)'].map(lambda x: f"{x:,.2f} µs")
    display_df['Iterasi/Panggilan'] = display_df['Iterasi/Panggilan'].map(lambda x: f"{x:,.0f}")
    st.table(display_df)

    # 2. Visualisasi Grafik
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Grafik Waktu Eksekusi (µs)")
        time_data = pd.DataFrame({
            'Metode': results.keys(),
            'Waktu': [v['Waktu (µs)'] for v in results.values()]
        }).set_index('Metode')
        st.bar_chart(time_data, color="#3498db")

    with col2:
        st.write("### Grafik Jumlah Iterasi / Panggilan")
        count_data = pd.DataFrame({
            'Metode': results.keys(),
            'Iterasi': [v['Iterasi/Panggilan'] for v in results.values()]
        }).set_index('Metode')
        st.bar_chart(count_data, color="#e67e22")

    st.success("Seluruh analisis telah berhasil dijalankan.")