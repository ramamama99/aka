import streamlit as st
import matplotlib.pyplot as st_plt
import pandas as pd
import time

# --- LOGIKA PERHITUNGAN T(n) ---
def get_tn_isPrimaIter(n):
    # Rumus: T(n) = n - 2
    return max(0, n - 2)

def get_tn_isPrimaRek(n):
    # Rumus: T(i) = n - i, pemanggilan awal i=2
    # Maka T(n) = n - 2
    return max(0, n - 2)

def get_tn_faktorPrima(n):
    # Rumus: T(n) = n - 1
    return max(0, n - 1)

# --- TAMPILAN STREAMLIT ---
st.set_page_config(page_title="Tubes AKA - Analisis Prima", layout="wide")

st.title("📊 Aplikasi Analisis Kompleksitas Algoritma")
st.subheader("Studi Kasus: Cek Prima & Faktor Prima (Iteratif vs Rekursif)")

# Sidebar untuk Input
with st.sidebar:
    st.header("Konfigurasi Input")
    n_input = st.number_input("Masukkan Nilai n:", min_value=2, max_value=10000, value=100)
    st.info("Nilai n digunakan untuk menghitung jumlah operasi dasar T(n)")

# Layout Kolom
col1, col2 = st.columns(2)

with col1:
    st.write("### Hasil Perhitungan $T(n)$")
    data = {
        "Algoritma": ["isPrima (Iteratif)", "isPrima (Rekursif)", "faktorPrima (Iteratif)"],
        "Rumus T(n)": ["n - 2", "n - i (i=2)", "n - 1"],
        "Jumlah Operasi": [
            get_tn_isPrimaIter(n_input),
            get_tn_isPrimaRek(n_input),
            get_tn_faktorPrima(n_input)
        ]
    }
    df = pd.DataFrame(data)
    st.table(df)

with col2:
    st.write("### Grafik Pertumbuhan Linear $O(n)$")
    # Generate data untuk grafik
    list_n = list(range(2, n_input + 1))
    list_tn_prima = [get_tn_isPrimaIter(x) for x in list_n]
    list_tn_faktor = [get_tn_isPrimaIter(x) + 1 for x in list_n] # n-1

    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()
    ax.plot(list_n, list_tn_prima, label="isPrima (n-2)", color='blue')
    ax.plot(list_n, list_tn_faktor, label="faktorPrima (n-1)", color='red', linestyle='--')
    ax.set_xlabel("Nilai n")
    ax.set_ylabel("Jumlah Operasi (Langkah)")
    ax.set_title("Grafik Efisiensi Algoritma")
    ax.legend()
    st.pyplot(fig)

st.divider()

# --- BAGIAN ANALISIS TEoretis ---
st.write("### 📝 Analisis Teoretis")
st.info("""
Berdasarkan grafik di atas, terlihat bahwa semua algoritma yang diuji memiliki kurva **Linear**. 
Artinya, penambahan nilai **n** akan berbanding lurus dengan jumlah operasi dasar yang dilakukan.
Dalam notasi Big-O, ini disebut sebagai **O(n)**.
""")

st.write("#### Perbandingan Struktur")
tab1, tab2 = st.tabs(["Struktur Iteratif", "Struktur Rekursif"])

with tab1:
    st.code("""
# Iteratif menggunakan perulangan (Loop)
for i in range(2, n):
    if n % i == 0: return False
    """, language="python")
    st.write("Kelebihan: Hemat memori karena tidak menggunakan stack.")

with tab2:
    st.code("""
# Rekursif menggunakan pemanggilan fungsi
def isPrimaRek(n, i):
    if i == n: return True
    if n % i == 0: return False
    return isPrimaRek(n, i + 1)
    """, language="python")
    st.write("Kelebihan: Kode lebih deklaratif, namun berisiko 'Recursion Depth Exceeded' untuk n sangat besar.")