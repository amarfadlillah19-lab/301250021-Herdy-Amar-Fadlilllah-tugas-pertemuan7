#Nama Program    : Perbandingan Jumlah Langkah Linear Search & Binary Search
#Nim             : 301250021
#Nama Pembuat    : Herdy Amar Fadlillah

import os
from LinearSearch import linear_search
from BinarySearch import binary_search


def tampilkan_perbandingan(hasil_linear: dict, hasil_binary: dict, target: int):
    print("\n===== HASIL PENCARIAN =====")

    print("\nLinear Search:")
    if hasil_linear["ditemukan"]:
        print(f"Data ditemukan di indeks {hasil_linear['indeks']}")
    else:
        print("Data tidak ditemukan")
    print(f"Jumlah langkah: {hasil_linear['langkah']}")

    print("\nBinary Search:")
    if hasil_binary["ditemukan"]:
        print(f"Data ditemukan di indeks {hasil_binary['indeks']}")
    else:
        print("Data tidak ditemukan")
    print(f"Jumlah langkah: {hasil_binary['langkah']}")

    print("\n===== PERBANDINGAN =====")
    if hasil_linear["langkah"] > hasil_binary["langkah"]:
        print("Binary Search lebih efisien")
    elif hasil_linear["langkah"] < hasil_binary["langkah"]:
        print("Linear Search lebih efisien")
    else:
        print("Keduanya memiliki jumlah langkah yang sama")


def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    data = [
         6, 14, 22, 35, 41,
        53, 60, 68, 74, 79,
        83, 88, 93, 97, 105,
       112, 118, 126, 133, 147
    ]

    print("===== PERBANDINGAN SEARCH =====")
    print("Data:", data)

    target       = int(input("\nMasukkan angka yang dicari: "))
    hasil_linear = linear_search(data, target)
    hasil_binary = binary_search(data, target)

    tampilkan_perbandingan(hasil_linear, hasil_binary, target)


if __name__ == "__main__":
    main()
