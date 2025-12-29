import streamlit as st
import time
import matplotlib.pyplot as plt
import numpy as np
import sys

# === Algoritma Penghitung Jabat Tangan ===

# Versi ITERATIF
def hitung_handshake_iteratif(n):
    total_jabat = 0
    for i in range(1, n + 1):
        total_jabat += (i - 1)
    return total_jabat

# Versi REKURSIF
def hitung_handshake_rekursif(n):
    # Base Case
    if n <= 1:
        return 0
    # Rekurens
    return (n - 1) + hitung_handshake_rekursif(n - 1)

# === Fungsi Pengukuran Waktu ===
def measure_time(func, n_value):
    start_time = time.perf_counter() # Lebih presisi dari time.time()
    result = func(n_value)
    end_time = time.perf_counter()
    return result, (end_time - start_time) * 1000 # dalam milidetik

# === Aplikasi Streamlit ===
def main():
    st.set_page_config(layout="wide", page_title="Analisis Handshake")
    st.title("🤝 Analisis Kompleksitas Algoritma Handshake 🤝")
    st.subheader("Visualisasi Waktu Eksekusi Iteratif vs Rekursif")

    st.markdown("""
        Algoritma ini menghitung total jabat tangan yang terjadi di antara **`n`** orang,
        dengan asumsi setiap orang berjabat tangan tepat satu kali dengan semua orang lainnya.
        Input **`n`** adalah jumlah orang.
    """)

    # Input dari User
    n_input = st.slider("Pilih Jumlah Orang (n)", 1, 1000, 10) # Max 1000 untuk rekursif biar aman

    # --- Bagian Hasil Perhitungan & Waktu Eksekusi ---
    st.header("Hasil Perhitungan & Waktu Eksekusi")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Versi Iteratif")
        # Ukur waktu iteratif
        iter_result, iter_time = measure_time(hitung_handshake_iteratif, n_input)
        st.write(f"Jumlah Jabat Tangan: **{iter_result}**")
        st.write(f"Waktu Eksekusi: **{iter_time:.6f} ms**")

    with col2:
        st.subheader("Versi Rekursif")
        # Atur limit rekursi Python (default 1000, bisa kurang untuk beberapa sistem)
        # Akan memakan waktu lebih lama untuk rekursif pada n besar
        # Jika n terlalu besar (misal > 990), bisa terjadi RecursionError
        original_recursion_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(max(original_recursion_limit, n_input + 50))

        try:
            # Ukur waktu rekursif
            rek_result, rek_time = measure_time(hitung_handshake_rekursif, n_input)
            st.write(f"Jumlah Jabat Tangan: **{rek_result}**")
            st.write(f"Waktu Eksekusi: **{rek_time:.6f} ms**")
        except RecursionError:
            st.error(f"⚠️ **RecursionError:** Input `n={n_input}` terlalu besar untuk rekursi. Coba nilai yang lebih kecil.")
            rek_time = 0 # Set ke 0 agar tidak error di grafik
        finally:
            sys.setrecursionlimit(original_recursion_limit) # Reset limit

    st.markdown("---")

    # --- Bagian Grafik Running Time ---
    st.header("Perbandingan Waktu Eksekusi (Plot)")

    # Data untuk grafik
    # Kita akan menguji beberapa nilai n_range untuk melihat tren
    n_range = np.arange(1, min(n_input + 10, 1000), max(1, n_input // 10))
    if n_input < 100: # Untuk n kecil, ambil lebih banyak titik
        n_range = np.arange(1, n_input + 1, 1)
    
    iter_times = []
    rek_times = []

    # Bar progress untuk proses pengukuran grafik
    progress_bar = st.progress(0, text="Mengukur waktu untuk grafik...")
    
    for idx, n_val in enumerate(n_range):
        _, it_time = measure_time(hitung_handshake_iteratif, n_val)
        iter_times.append(it_time)

        try:
            sys.setrecursionlimit(max(original_recursion_limit, n_val + 50))
            _, rk_time = measure_time(hitung_handshake_rekursif, n_val)
            rek_times.append(rk_time)
        except RecursionError:
            rek_times.append(np.nan) # Jika rekursi error, tandai sebagai NaN
        finally:
            sys.setrecursionlimit(original_recursion_limit)

        progress_bar.progress((idx + 1) / len(n_range), text=f"Mengukur waktu untuk grafik... {idx+1}/{len(n_range)}")
    
    progress_bar.empty() # Sembunyikan progress bar setelah selesai

    # Buat Plot
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(n_range, iter_times, marker='o', linestyle='-', label='Iteratif (Theta(n))', markersize=4)
    ax.plot(n_range, rek_times, marker='x', linestyle='--', label='Rekursif (Theta(n))', markersize=4)
    
    ax.set_xlabel("Jumlah Orang (n)")
    ax.set_ylabel("Waktu Eksekusi (ms)")
    ax.set_title("Perbandingan Waktu Eksekusi Algoritma Handshake")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
    st.caption("Perhatikan: Waktu eksekusi sangat kecil untuk n rendah, dan bisa bervariasi tergantung hardware Anda.")
    st.markdown("---")

    st.subheader("Analisis Kompleksitas Teoretis:")
    st.markdown("""
        Baik algoritma iteratif maupun rekursif memiliki kompleksitas waktu **Θ(n)**.
        Ini berarti waktu eksekusi tumbuh secara linear seiring dengan peningkatan jumlah orang (n).
        Pada grafik, Anda akan melihat garis yang relatif lurus naik ke atas untuk kedua metode.
        Namun, implementasi rekursif biasanya sedikit lebih lambat karena overhead pemanggilan fungsi.
    """)

if __name__ == "__main__":
    main()