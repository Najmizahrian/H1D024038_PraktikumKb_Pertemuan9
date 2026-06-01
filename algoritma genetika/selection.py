# ==========================================
# FILE: selection.py
# Deskripsi: Modul untuk melakukan proses seleksi parent (orang tua)
#            menggunakan Roulette Wheel dan Tournament Selection.
# ==========================================

import random

def roulette_wheel_selection(populasi, fitness_populasi):
    """
    Fungsi seleksi orang tua dengan metode Roulette Wheel Selection.
    Probabilitas terpilihnya suatu individu sebanding dengan nilai fitness-nya.
    Individu dengan fitness tinggi memiliki porsi roda yang lebih besar,
    sehingga lebih sering terpilih.

    Parameter:
    - populasi (list): List dari seluruh individu/kromosom dalam populasi saat ini.
    - fitness_populasi (list): List nilai fitness dari masing-masing individu.

    Return:
    - tuple: (individu terpilih, indeks individu terpilih dalam populasi)
    """
    total_fitness = sum(fitness_populasi)
    
    # Jika total fitness bernilai 0 (misal semua individu overweight/kena penalti),
    # maka lakukan pemilihan secara acak (random) untuk menjaga keberlangsungan evolusi.
    if total_fitness == 0:
        idx = random.randrange(len(populasi))
        return populasi[idx], idx
        
    # Hitung probabilitas seleksi masing-masing individu
    probabilitas = [fitness / total_fitness for fitness in fitness_populasi]
    
    # Hitung probabilitas kumulatif
    kumulatif_prob = []
    kumulatif = 0
    for p in probabilitas:
        kumulatif += p
        kumulatif_prob.append(kumulatif)
        
    # Putar roda dengan men-generate nilai acak r antara 0 dan 1
    r = random.random()
    for i, kum_prob in enumerate(kumulatif_prob):
        if r <= kum_prob:
            return populasi[i], i # Mengembalikan individu terpilih dan indeksnya
            
    # Fallback apabila terjadi pembulatan floating-point, kembalikan individu terakhir
    return populasi[-1], len(populasi) - 1


def tournament_selection(populasi, fitness_populasi, k=3):
    """
    Fungsi seleksi orang tua dengan metode Tournament Selection.
    Memilih 'k' individu secara acak dari populasi untuk bertarung di turnamen,
    kemudian pemenangnya adalah individu dengan nilai fitness tertinggi di antara mereka.

    Parameter:
    - populasi (list): List dari seluruh individu/kromosom.
    - fitness_populasi (list): List nilai fitness masing-masing individu.
    - k (int): Ukuran turnamen (jumlah kontestan yang diundi secara acak). Default = 3.

    Return:
    - tuple: (individu pemenang turnamen, indeks individu pemenang dalam populasi asli)
    """
    # Pastikan ukuran k tidak melebihi jumlah populasi yang ada
    if len(populasi) < k:
        k = len(populasi)
        
    # Pilih k indeks individu secara acak
    peserta_indices = random.sample(range(len(populasi)), k)
    
    # Kumpulkan peserta beserta fitness dan indeks aslinya
    peserta = [(populasi[i], fitness_populasi[i], i) for i in peserta_indices]
    
    # Urutkan peserta berdasarkan fitness terbesar ke terkecil
    peserta.sort(key=lambda x: x[1], reverse=True)
    
    # Pemenang adalah elemen pertama setelah pengurutan descending
    pemenang_individu = peserta[0][0]
    pemenang_indeks_asli = peserta[0][2]
    
    return pemenang_individu, pemenang_indeks_asli


# Blok pengujian mandiri (hanya berjalan jika file ini dieksekusi secara langsung)
if __name__ == "__main__":
    print("=== Demo Seleksi Parent ===")
    sample_populasi = ['IndividuA', 'IndividuB', 'IndividuC', 'IndividuD']
    sample_fitness = [10, 50, 100, 40] # C memiliki fitness tertinggi
    
    print(f"Populasi: {sample_populasi}")
    print(f"Fitness : {sample_fitness}")
    
    # Uji Roulette Wheel
    parent_r, idx_r = roulette_wheel_selection(sample_populasi, sample_fitness)
    print(f"\nHasil Roulette Wheel Selection:")
    print(f"Parent Terpilih: {parent_r} (Indeks ke-{idx_r})")
    
    # Uji Tournament Selection
    parent_t, idx_t = tournament_selection(sample_populasi, sample_fitness, k=2)
    print(f"\nHasil Tournament Selection (k=2):")
    print(f"Parent Terpilih: {parent_t} (Indeks ke-{idx_t})")
