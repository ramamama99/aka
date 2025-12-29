
def jabatTanganIteratif(n):
    total_jabat = 0
    for i in range(1, n + 1):
        total_jabat = total_jabat + (i - 1)
    return total_jabat
 

def jabatTanganRekursif(n):
    if n <= 1:
        return 0
    else:
        return (n - 1) + jabatTanganRekursif(n - 1)
 
n = int(input("Masukkan jumlah orang: "))
print("Jumlah Jabat Tangan Hasil Iteratif:", jabatTanganIteratif(n))
print("Jumlah Jabat Tangan Hasil Rekursif:", jabatTanganRekursif(n))


