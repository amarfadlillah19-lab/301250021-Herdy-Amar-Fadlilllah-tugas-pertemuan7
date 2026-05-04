#Nama Program    : Insertion Sort
#Nim             : 301250022
#Nama Pembuat    : Gilang Septian Cahya Saputra
#Tanggal Pembuat : 02 Mei 2026
#Nama file       : 301250022_GilangSeptianCahyaSaputra_Tugas6_Algo2_02-05-2026

import os


def insertion_sort(data: list) -> dict:
    """
    Mengurutkan data dengan mengambil satu elemen lalu menyisipkannya
    ke posisi yang tepat pada bagian yang sudah terurut.

    Kompleksitas: O(n²) worst case, O(n) best case
    """
    arr          = data.copy()
    perbandingan = 0
    pergeseran   = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j   = i - 1
        while j >= 0:
            perbandingan += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                pergeseran += 1
                j -= 1
            else:
                break
        arr[j + 1] = key

    return {"hasil": arr, "perbandingan": perbandingan, "pergeseran": pergeseran}


def tampilkan_hasil(data_awal: list, hasil: dict):
    print("\nData setelah sorting:")
    print(hasil["hasil"])
    print(f"\nJumlah perbandingan: {hasil['perbandingan']}")
    print(f"Jumlah pergeseran  : {hasil['pergeseran']}")


def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    data = [
        72, 19, 55, 38, 87,
        26, 61, 44, 93, 13,
        80, 37, 66, 51, 29,
        95, 48, 17, 83, 42
    ]

    print("===== PROGRAM INSERTION SORT =====")
    print("Data sebelum sorting:")
    print(data)

    hasil = insertion_sort(data)
    tampilkan_hasil(data, hasil)


if __name__ == "__main__":
    main()
