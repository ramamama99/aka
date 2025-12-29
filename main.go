package main

import "fmt"

// IsPrimeIterative menentukan apakah N adalah bilangan prima (iteratif)
func IsPrimeIterative(n int) bool {
	if n <= 1 {
		return false
	}

	// Perulangan untuk i * i <= n (menggantikan i <= sqrt(n))
	for i := 2; i*i <= n; i++ {
		if n%i == 0 {
			return false // Bukan prima
		}
	}
	return true // Prima
}

// FactorPrimaIterative mencetak faktor-faktor prima dari N (iteratif)
func FactorPrimaIterative(n int) {
	tempN := n
	if tempN <= 1 {
		return // Tidak ada faktor prima
	}

	// Tangani faktor 2
	for tempN%2 == 0 {
		fmt.Print("2 ")
		tempN /= 2
	}

	// Tangani faktor ganjil dari 3, 5, 7, ...
	// i += 2 untuk melewati bilangan genap.
	// Kondisi i*i <= tempN menggantikan batasan akar kuadrat.
	for i := 3; i*i <= tempN; i += 2 {
		for tempN%i == 0 {
			fmt.Printf("%d ", i)
			tempN /= i
		}
	}

	// Jika sisa tempN lebih besar dari 2, sisa tersebut adalah faktor prima
	if tempN > 2 {
		fmt.Printf("%d ", tempN)
	}
	// Tambahkan baris baru untuk kebersihan output
	fmt.Println() 
}

// === 2. Implementasi Rekursif (Hanya untuk Faktorisasi) ===

// faktorPrimaRekursif adalah fungsi pembantu rekursif
func faktorPrimaRekursif(n, pembagi int) {
	// Kasus Dasar: Semua faktor sudah ditemukan
	if n == 1 {
		return
	}

	// Kasus Rekursif 1: Jika N habis dibagi pembagi saat ini
	if n%pembagi == 0 {
		fmt.Printf("%d ", pembagi)
		// Panggil rekursif dengan N dibagi, dan pembagi yang SAMA (untuk faktor berulang)
		faktorPrimaRekursif(n/pembagi, pembagi)
		return
	}

	// Kasus Rekursif 2: Coba pembagi berikutnya
	// Optimasi untuk berhenti jika pembagi sudah melewati batas yang wajar (i*i > n)
	if pembagi*pembagi > n && n > 1 {
		// Jika pembagi sudah terlalu besar dan N masih > 1, maka N adalah faktor prima terakhir
		fmt.Printf("%d ", n)
		return
	}

	// Pindah ke pembagi ganjil berikutnya
	if pembagi == 2 {
		faktorPrimaRekursif(n, pembagi+1) // Ke 3
	} else {
		faktorPrimaRekursif(n, pembagi+2) // Ke 5, 7, 9, ...
	}
}

// FactorPrimaRekursif fungsi utama untuk mencari faktor prima secara rekursif
func FactorPrimaRekursif(n int) {
	if n <= 1 {
		return
	}
	faktorPrimaRekursif(n, 2) // Mulai mencari dari pembagi 2
	fmt.Println()
}

func main() {
	var n int
	fmt.Print("Masukkan bilangan: ")
	fmt.Scan(&n)

	// --- Cek Prima ---
	fmt.Println("\n--- Cek Bilangan Prima Iteratif ---")
	if IsPrimeIterative(n) {
		fmt.Printf("%d adalah bilangan PRIMA.\n", n)
	} else {
		fmt.Printf("%d BUKAN bilangan prima.\n", n)
	}

	// --- Faktorisasi Prima ---
	fmt.Println("\n--- Faktor Prima Iteratif ---")
	fmt.Printf("Faktor-faktor prima dari %d: ", n)
	FactorPrimaIterative(n)

	fmt.Println("\n--- Faktor Prima Rekursif ---")
	fmt.Printf("Faktor-faktor prima dari %d: ", n)
	FactorPrimaRekursif(n)
}