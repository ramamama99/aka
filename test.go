package main

import "fmt"

func isPrima(n int) bool {
	if n <= 1 {
		return false
	}

	for i := 2; i <= n-1; i++ {
		if n%i == 0 {
			return false
		}
	}
	return true
}

func faktorPrima(n int) {
	i := 2
	for n > 1 {
		if n%i == 0 {
			println(i)
			n = n / i
		} else {
			i++
		}
	}
}

func isPrimaRek(n int, i int) bool {
	if n <= 1 {
		return false
	}
	if i == n {
		return true
	}
	if n%i == 0 {
		return false
	}
	return isPrimaRek(n, i+1)
}

func faktorPrimaRek(n int, i int) {
	if n == 1 {
		return
	}

	if n%i == 0 {
		println(i)
		faktorPrimaRek(n/i, i)
	} else {
		faktorPrimaRek(n, i+1)
	}
}

func main() {
	var n int
	var i int
	i = 2
	print("Masukkan bilangan: ")
	fmt.Scan(&n)

	if isPrima(n) {
		println("Bilangan Prima (Iteratif)")
	} else {
		println("Bukan Bilangan Prima (Iteratif)")
	}

	if isPrimaRek(n, i ) {
		println("Bilangan Prima (Rekursif)")
	} else {
		println("Bukan Bilangan Prima (Rekursif)")
	}

	println("Faktor Prima (Iteratif):")
	faktorPrima(n)

	println("Faktor Prima (Rekursif):")
	faktorPrimaRek(n, 2)
}
 