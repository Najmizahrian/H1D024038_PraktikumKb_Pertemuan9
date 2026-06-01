# ==========================================
# FILE: crossover.py
# Deskripsi: Modul untuk melakukan proses perkawinan silang (Crossover)
#            menggunakan One-Point, Two-Point, dan Uniform Crossover.
# ==========================================

import random

def one_point_crossover(parent1, parent2):
    """
    Fungsi One-Point Crossover.
    Memotong kromosom di satu titik potong acak dan menggabungkan potongan tersebut:
    - Anak 1: Bagian awal Parent 1 + Bagian akhir Parent 2
    - Anak 2: Bagian awal Parent 2 + Bagian akhir Parent 1

    Parameter:
    - parent1 (list): Kromosom orang tua pertama.
    - parent2 (list): Kromosom orang tua kedua.

    Return:
    - tuple: (anak1, anak2)
    """
    if len(parent1) < 2:
        return parent1[:], parent2[:]
        
    # Tentukan titik potong secara acak antara indeks 1 sampai len(parent1)-1
    titik_potong = random.randint(1, len(parent1) - 1)
    
    # Gabungkan segmen
    anak1 = parent1[:titik_potong] + parent2[titik_potong:]
    anak2 = parent2[:titik_potong] + parent1[titik_potong:]
    
    return anak1, anak2


def two_point_crossover(parent1, parent2):
    """
    Fungsi Two-Point Crossover.
    Memotong kromosom di dua titik potong acak dan menukar segmen di antara kedua titik tersebut.

    Parameter:
    - parent1 (list): Kromosom orang tua pertama.
    - parent2 (list): Kromosom orang tua kedua.

    Return:
    - tuple: (anak1, anak2)
    """
    if len(parent1) < 3:
        # Jika panjang kromosom terlalu pendek untuk dua titik potong, gunakan one-point
        return one_point_crossover(parent1, parent2)
        
    # Tentukan dua titik potong secara acak
    titik1 = random.randint(1, len(parent1) - 2)
    titik2 = random.randint(titik1 + 1, len(parent1) - 1)
    
    # Tukar segmen tengah di antara titik1 dan titik2
    anak1 = parent1[:titik1] + parent2[titik1:titik2] + parent1[titik2:]
    anak2 = parent2[:titik1] + parent1[titik1:titik2] + parent2[titik2:]
    
    return anak1, anak2


def uniform_crossover(parent1, parent2):
    """
    Fungsi Uniform Crossover.
    Setiap gen pada anak ditentukan secara independen berdasarkan pola masking biner acak.
    - Masking bernilai 0: Anak 1 mengambil gen Parent 1, Anak 2 mengambil gen Parent 2.
    - Masking bernilai 1: Anak 1 mengambil gen Parent 2, Anak 2 mengambil gen Parent 1.

    Parameter:
    - parent1 (list): Kromosom orang tua pertama.
    - parent2 (list): Kromosom orang tua kedua.

    Return:
    - tuple: (anak1, anak2)
    """
    # Generate pola masking secara acak dengan panjang yang sama dengan kromosom
    mask = [random.randint(0, 1) for _ in range(len(parent1))]
    anak1 = []
    anak2 = []
    
    for i in range(len(parent1)):
        if mask[i] == 0:
            # Jika mask bernilai 0, child1 ambil dari parent1, child2 ambil dari parent2
            anak1.append(parent1[i])
            anak2.append(parent2[i])
        else:
            # Jika mask bernilai 1, child1 ambil dari parent2, child2 ambil dari parent1 (ditukar)
            anak1.append(parent2[i])
            anak2.append(parent1[i])
            
    return anak1, anak2


# Blok pengujian mandiri (hanya berjalan jika file ini dieksekusi secara langsung)
if __name__ == "__main__":
    print("=== Demo Crossover ===")
    sample_parent1 = [1, 1, 1, 1, 1]
    sample_parent2 = [0, 0, 0, 0, 0]
    
    print(f"Parent 1: {sample_parent1}")
    print(f"Parent 2: {sample_parent2}")
    
    a1_op, a2_op = one_point_crossover(sample_parent1, sample_parent2)
    print(f"\nHasil One-Point Crossover:")
    print(f"Anak 1: {a1_op}")
    print(f"Anak 2: {a2_op}")
    
    a1_tp, a2_tp = two_point_crossover(sample_parent1, sample_parent2)
    print(f"\nHasil Two-Point Crossover:")
    print(f"Anak 1: {a1_tp}")
    print(f"Anak 2: {a2_tp}")
    
    a1_un, a2_un = uniform_crossover(sample_parent1, sample_parent2)
    print(f"\nHasil Uniform Crossover:")
    print(f"Anak 1: {a1_un}")
    print(f"Anak 2: {a2_un}")
