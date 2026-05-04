#Nama Program    : Binary Search
#Nim             : 301250021
#Nama Pembuat    : Herdy Amar Fadlillah

import os


def binary_search(data: list, target: int) -> dict:
    """
    Mencari nilai target dengan membagi ruang pencarian menjadi dua
    setiap langkahnya. Data HARUS sudah terurut.

    Kompleksitas: O(log n)
    """
    awal      = 0
    akhir     = len(data) - 1
    langkah   = 0
    ditemukan = False

    while awal <= akhir:
        langkah += 1
        tengah   = (awal + akhir) // 2

        if data[tengah] == target:
            ditemukan = True
            return {"ditemukan": ditemukan, "indeks": tengah, "langkah": langkah}
        elif target < data[tengah]:
            akhir = tengah - 1
        else:
            awal = tengah + 1

    return {"ditemukan": ditemukan, "indeks": -1, "langkah": langkah}


def tampilkan_hasil(hasil: dict, target: int):
    if hasil["ditemukan"]:
        print(f"\nData {target} ditemukan pada indeks ke-{hasil['indeks']}")
    else:
        print(f"\nData {target} tidak ditemukan")
    print(f"Jumlah langkah: {hasil['langkah']}")


def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    data = [
         6, 14, 22, 35, 41,
        53, 60, 68, 74, 79,
        83, 88, 93, 97, 105,
       112, 118, 126, 133, 147
    ]

    print("===== PROGRAM BINARY SEARCH =====")
    print("Data:", data)

    target = int(input("\nMasukkan angka yang dicari: "))
    hasil  = binary_search(data, target)
    tampilkan_hasil(hasil, target)


if __name__ == "__main__":
    main()
