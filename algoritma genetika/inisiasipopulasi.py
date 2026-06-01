# ==========================================
# FILE: inisiasipopulasi.py
# Deskripsi: Modul untuk inisialisasi populasi awal
#            dalam Algoritma Genetika.
# ==========================================

import random

def inisialisasi_populasi(jumlah_populasi, jumlah_gen):
    """
    Fungsi untuk membangkitkan populasi awal secara acak.
    Setiap individu direpresentasikan sebagai list biner (kromosom),
    di mana:
    - 1 berarti barang dipilih untuk dimasukkan ke dalam tas.
    - 0 berarti barang tidak dipilih.

    Parameter:
    - jumlah_populasi (int): Jumlah individu (kromosom) dalam satu populasi.
    - jumlah_gen (int): Jumlah gen dalam setiap kromosom (sama dengan jumlah barang).

    Return:
    - list of list: Populasi awal yang berisi individu-individu acak.
    """
    populasi = []
    
    for i in range(jumlah_populasi):
        # Membuat kromosom dengan gen biner secara acak (0 atau 1)
        # untuk sepanjang jumlah barang yang ada.
        kromosom = [random.randint(0, 1) for _ in range(jumlah_gen)]
        populasi.append(kromosom)
        
    return populasi

# Blok pengujian mandiri (hanya berjalan jika file ini dieksekusi secara langsung)
if __name__ == "__main__":
    print("=== Demo Inisialisasi Populasi ===")
    sample_pop_size = 10 # 10 individu
    sample_gen_size = 5  # 5 barang
    
    pop_awal = inisialisasi_populasi(sample_pop_size, sample_gen_size)
    
    print("Populasi Awal Berhasil Dibuat:")
    for idx, individu in enumerate(pop_awal):
        print(f"Individu {idx + 1}: {individu}")
