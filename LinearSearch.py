#Nama Program    : Linear Search
#Nim             : 301250022
#Nama Pembuat    : Gilang Septian Cahya Saputra
#Tanggal Pembuat : 02 Mei 2026
#Nama file       : 301250022_GilangSeptianCahyaSaputra_Tugas5_Algo2_02-05-2026

import os


def linear_search(data: list, target: int) -> dict:
    """
    Mencari nilai target dengan menelusuri data satu per satu
    dari indeks pertama hingga ditemukan atau habis.

    Kompleksitas: O(n)
    """
    langkah   = 0
    ditemukan = False

    for i in range(len(data)):
        langkah += 1
        if data[i] == target:
            ditemukan = True
            return {"ditemukan": ditemukan, "indeks": i, "langkah": langkah}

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

    print("===== PROGRAM LINEAR SEARCH =====")
    print("Data:", data)

    target = int(input("\nMasukkan angka yang dicari: "))
    hasil  = linear_search(data, target)
    tampilkan_hasil(hasil, target)


if __name__ == "__main__":
    main()
