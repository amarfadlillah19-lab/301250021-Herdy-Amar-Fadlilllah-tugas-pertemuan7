#Nama Program    : Perbandingan Bubble Sort & Insertion Sort
#Nim             : 301250021
#Nama Pembuat    : Herdy Amar Fadlillah

import os
from BubbleSort    import bubble_sort
from InsertionSort import insertion_sort


def tampilkan_perbandingan(hasil_bubble: dict, hasil_insertion: dict):
    print("\n===== HASIL SORTING =====")

    print("\nBubble Sort:")
    print(hasil_bubble["hasil"])
    print(f"Jumlah perbandingan: {hasil_bubble['perbandingan']}")

    print("\nInsertion Sort:")
    print(hasil_insertion["hasil"])
    print(f"Jumlah perbandingan: {hasil_insertion['perbandingan']}")

    print("\n===== PERBANDINGAN =====")
    if hasil_bubble["perbandingan"] > hasil_insertion["perbandingan"]:
        print("Insertion Sort lebih efisien")
    elif hasil_bubble["perbandingan"] < hasil_insertion["perbandingan"]:
        print("Bubble Sort lebih efisien")
    else:
        print("Keduanya memiliki jumlah perbandingan yang sama")


def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    data = [
        72, 19, 55, 38, 87,
        26, 61, 44, 93, 13,
        80, 37, 66, 51, 29,
        95, 48, 17, 83, 42
    ]

    print("===== PERBANDINGAN SORTING =====")
    print("Data Awal:")
    print(data)

    hasil_bubble    = bubble_sort(data)
    hasil_insertion = insertion_sort(data)

    tampilkan_perbandingan(hasil_bubble, hasil_insertion)


if __name__ == "__main__":
    main()
