#Nama Program    : Bubble Sort
#Nim             : 301250022
#Nama Pembuat    : Gilang Septian Cahya Saputra
#Tanggal Pembuat : 02 Mei 2026
#Nama file       : 301250022_GilangSeptianCahyaSaputra_Tugas6_Algo2_02-05-2026

import os


def bubble_sort(data: list) -> dict:
    """
    Mengurutkan data dengan membandingkan dua elemen berdekatan
    dan menukarnya jika urutannya salah.

    Kompleksitas: O(n²)
    """
    arr          = data.copy()
    perbandingan = 0
    pertukaran   = 0
    n            = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            perbandingan += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                pertukaran += 1

    return {"hasil": arr, "perbandingan": perbandingan, "pertukaran": pertukaran}


def tampilkan_hasil(data_awal: list, hasil: dict):
    print("\nData setelah sorting:")
    print(hasil["hasil"])
    print(f"\nJumlah perbandingan: {hasil['perbandingan']}")
    print(f"Jumlah pertukaran  : {hasil['pertukaran']}")


def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    data = [
        72, 19, 55, 38, 87,
        26, 61, 44, 93, 13,
        80, 37, 66, 51, 29,
        95, 48, 17, 83, 42
    ]

    print("===== PROGRAM BUBBLE SORT =====")
    print("Data sebelum sorting:")
    print(data)

    hasil = bubble_sort(data)
    tampilkan_hasil(data, hasil)


if __name__ == "__main__":
    main()
