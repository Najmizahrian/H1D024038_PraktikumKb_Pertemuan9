# ==========================================
# FILE: mutation.py
# Deskripsi: Modul untuk melakukan proses mutasi genetik (Mutation)
#            menggunakan Swap, Inversion, dan Uniform Mutation.
# ==========================================

import random

def swap_mutation(kromosom):
    """
    Fungsi Swap Mutation.
    Memilih dua posisi gen secara acak pada kromosom dan menukar posisinya.

    Parameter:
    - kromosom (list): Kromosom individu yang akan dimutasi.

    Return:
    - list: Kromosom baru setelah mengalami swap mutation.
    """
    # Buat salinan agar tidak merubah kromosom asli secara langsung
    kromosom_mutasi = list(kromosom)
    
    if len(kromosom_mutasi) < 2:
        return kromosom_mutasi
        
    # Pilih 2 posisi secara acak dari panjang kromosom tanpa duplikasi
    posisi1, posisi2 = random.sample(range(len(kromosom_mutasi)), 2)
    
    # Tukar nilai gen di kedua posisi tersebut
    kromosom_mutasi[posisi1], kromosom_mutasi[posisi2] = kromosom_mutasi[posisi2], kromosom_mutasi[posisi1]
    
    return kromosom_mutasi


def inversion_mutation(kromosom):
    """
    Fungsi Inversion Mutation.
    Memilih sub-segmen acak dari kromosom dan membalikkan urutan gen di dalamnya.

    Parameter:
    - kromosom (list): Kromosom individu yang akan dimutasi.

    Return:
    - list: Kromosom baru setelah mengalami inversion mutation.
    """
    kromosom_mutasi = list(kromosom)
    
    if len(kromosom_mutasi) < 2:
        return kromosom_mutasi
        
    # Tentukan indeks awal dan akhir untuk segmen yang akan diinversi
    posisi1 = random.randint(0, len(kromosom_mutasi) - 2)
    posisi2 = random.randint(posisi1 + 1, len(kromosom_mutasi) - 1)
    
    # Balik segmen gen dari posisi1 hingga posisi2 (indeks posisi2 tidak termasuk/eksklusif di slice assignment Python)
    # Agar lebih intuitif, kita menginversi potongan posisi1:posisi2+1 sehingga posisi2 ikut diinversi
    segmen_terbalik = list(reversed(kromosom_mutasi[posisi1:posisi2 + 1]))
    kromosom_mutasi[posisi1:posisi2 + 1] = segmen_terbalik
    
    return kromosom_mutasi


def uniform_mutation(kromosom, mutation_rate=0.1):
    """
    Fungsi Uniform Mutation.
    Setiap gen dalam kromosom memiliki peluang sebesar mutation_rate untuk dibalik nilainya (0 -> 1 atau 1 -> 0).

    Parameter:
    - kromosom (list): Kromosom individu yang akan dimutasi.
    - mutation_rate (float): Probabilitas terjadinya mutasi pada tiap gen. Default = 0.1 (10%).

    Return:
    - list: Kromosom baru setelah mengalami uniform mutation.
    """
    kromosom_mutasi = list(kromosom)
    
    for i in range(len(kromosom_mutasi)):
        if random.random() < mutation_rate:
            # Membalik nilai gen (0 menjadi 1, atau 1 menjadi 0)
            kromosom_mutasi[i] = 1 - kromosom_mutasi[i]
            
    return kromosom_mutasi


# Blok pengujian mandiri (hanya berjalan jika file ini dieksekusi secara langsung)
if __name__ == "__main__":
    print("=== Demo Mutasi ===")
    sample_anak = [0, 1, 1, 0, 0, 1, 0]
    
    print(f"Sebelum Mutasi: {sample_anak}")
    
    swapped = swap_mutation(sample_anak)
    print(f"Setelah Swap Mutation     : {swapped}")
    
    inverted = inversion_mutation(sample_anak)
    print(f"Setelah Inversion Mutation: {inverted}")
    
    uniformed = uniform_mutation(sample_anak, mutation_rate=0.3)
    print(f"Setelah Uniform Mutation  : {uniformed}")
