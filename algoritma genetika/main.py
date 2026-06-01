# ==========================================
# FILE: main.py
# Deskripsi: Program utama (main) untuk menjalankan
#            Algoritma Genetika pada kasus Knapsack Problem.
# ==========================================

import random
import matplotlib.pyplot as plt
import numpy as np

# Mengimpor fungsi-fungsi dari modul terpisah
from inisiasipopulasi import inisialisasi_populasi
from EvaluasiFitness import hitung_fitness
from selection import roulette_wheel_selection, tournament_selection
from crossover import one_point_crossover, two_point_crossover, uniform_crossover
from mutation import swap_mutation, inversion_mutation, uniform_mutation

# Data barang sesuai dengan ketentuan modul praktikum: (Nama, Harga/Nilai, Bobot)
barang = [
    ("Barang1", 60, 10),
    ("Barang2", 100, 20),
    ("Barang3", 120, 30),
    ("Barang4", 90, 25),
    ("Barang5", 69, 11),
    ("Barang6", 70, 9),
    ("Barang7", 80, 15),
    ("Barang8", 90, 10),
    ("Barang9", 25, 3)
]

def run_ga(jumlah_generasi=50, jumlah_populasi=20, prob_crossover=0.5, prob_mutasi=0.1, kapasitas_tas=50,
           metode_seleksi="roulette", metode_crossover="one_point", metode_mutasi="swap"):
    """
    Fungsi untuk menjalankan alur lengkap Algoritma Genetika sampai selesai.

    Parameter:
    - jumlah_generasi (int): Jumlah iterasi/generasi.
    - jumlah_populasi (int): Jumlah individu dalam populasi (harus genap agar crossover optimal).
    - prob_crossover (float): Probabilitas terjadinya crossover.
    - prob_mutasi (float): Probabilitas terjadinya mutasi pada individu baru.
    - kapasitas_tas (int): Kapasitas bobot maksimal Knapsack.
    - metode_seleksi (str): "roulette" atau "tournament".
    - metode_crossover (str): "one_point", "two_point", atau "uniform".
    - metode_mutasi (str): "swap", "inversion", atau "uniform".
    """
    # Menentukan jumlah gen berdasarkan jumlah barang yang tersedia
    jumlah_gen = len(barang)
    
    # 1. Inisialisasi Populasi Awal
    populasi = inisialisasi_populasi(jumlah_populasi, jumlah_gen)
    
    # List untuk mencatat statistik fitness setiap generasi
    best_fitness_list = []
    worst_fitness_list = []
    avg_fitness_list = []
    all_fitness = [] # Untuk menyimpan sebaran seluruh individu (untuk scatter plot)
    
    # Variabel global pencatat individu terbaik sepanjang sejarah
    best_individu = None
    best_fitness_overall = -1
    
    print("=" * 60)
    print(f" MEMULAI EVOLUSI ALGORITMA GENETIKA (Knapsack)")
    print(f" Seleksi  : {metode_seleksi.upper()}")
    print(f" Crossover: {metode_crossover.upper()}")
    print(f" Mutasi   : {metode_mutasi.upper()}")
    print("=" * 60)
    
    # 2. Proses Evolusi Generasi
    for generasi in range(jumlah_generasi):
        # Evaluasi Fitness untuk populasi saat ini
        fitness_populasi = [hitung_fitness(ind, barang, kapasitas_tas) for ind in populasi]
        
        # Hitung statistik untuk generasi saat ini
        best_fitness = max(fitness_populasi)
        worst_fitness = min(fitness_populasi)
        avg_fitness = sum(fitness_populasi) / len(fitness_populasi)
        
        # Simpan statistik ke list
        best_fitness_list.append(best_fitness)
        worst_fitness_list.append(worst_fitness)
        avg_fitness_list.append(avg_fitness)
        all_fitness.append(fitness_populasi.copy())
        
        # Tampilkan log generasi
        print(f"Generasi {generasi + 1:02d}: Terbaik = {best_fitness:3d} | Rata-rata = {avg_fitness:5.1f} | Terburuk = {worst_fitness:3d}")
        
        # Update individu terbaik secara keseluruhan jika ditemukan yang lebih baik
        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness
            index_best = fitness_populasi.index(best_fitness)
            best_individu = populasi[index_best].copy()
            
        # Pembentukan Populasi Baru (Generasi Selanjutnya)
        new_populasi = []
        
        while len(new_populasi) < jumlah_populasi:
            # 3. Proses Seleksi Orang Tua
            # Seleksi Parent 1
            if metode_seleksi == "roulette":
                parent1, idx1 = roulette_wheel_selection(populasi, fitness_populasi)
            else: # tournament
                parent1, idx1 = tournament_selection(populasi, fitness_populasi, k=3)
                
            # Seleksi Parent 2 (diusahakan agar indeksnya berbeda dari Parent 1)
            available_indices = [i for i in range(len(populasi)) if i != idx1]
            if not available_indices:
                available_indices = [idx1]
                
            if metode_seleksi == "roulette":
                sub_pop = [populasi[i] for i in available_indices]
                sub_fit = [fitness_populasi[i] for i in available_indices]
                parent2, _ = roulette_wheel_selection(sub_pop, sub_fit)
            else: # tournament
                sub_pop = [populasi[i] for i in available_indices]
                sub_fit = [fitness_populasi[i] for i in available_indices]
                parent2, _ = tournament_selection(sub_pop, sub_fit, k=3)
                
            # 4. Proses Crossover (Penyilangan)
            if random.random() < prob_crossover:
                if metode_crossover == "one_point":
                    anak1, anak2 = one_point_crossover(parent1, parent2)
                elif metode_crossover == "two_point":
                    anak2_temp = list(parent2) # safety copy
                    anak1, anak2 = two_point_crossover(parent1, parent2)
                else: # uniform
                    anak1, anak2 = uniform_crossover(parent1, parent2)
            else:
                anak1, anak2 = parent1.copy(), parent2.copy()
                
            # 5. Proses Mutasi
            if random.random() < prob_mutasi:
                if metode_mutasi == "swap":
                    anak1 = swap_mutation(anak1)
                elif metode_mutasi == "inversion":
                    anak1 = inversion_mutation(anak1)
                else: # uniform
                    anak1 = uniform_mutation(anak1, mutation_rate=prob_mutasi)
                    
            if random.random() < prob_mutasi:
                if metode_mutasi == "swap":
                    anak2 = swap_mutation(anak2)
                elif metode_mutasi == "inversion":
                    anak2 = inversion_mutation(anak2)
                else: # uniform
                    anak2 = uniform_mutation(anak2, mutation_rate=prob_mutasi)
                    
            # Masukkan kedua anak ke populasi baru
            new_populasi.extend([anak1, anak2])
            
        # Potong populasi baru jika berlebih agar sesuai dengan ukuran populasi awal
        populasi = new_populasi[:jumlah_populasi]
        
    print("\n" + "=" * 60)
    print(" EVOLUSI SELESAI")
    print("=" * 60)
    
    # 6. Menampilkan Hasil Terbaik Akhir
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    selected_value = hitung_fitness(best_individu, barang, kapasitas_tas)
    selected_weight = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    
    print(f"Kromosom Terbaik     : {best_individu}")
    print(f"Nilai Fitness Terbaik: {selected_value}")
    print(f"Total Bobot          : {selected_weight} (Kapasitas Maksimal: {kapasitas_tas})")
    print("Barang Terpilih:")
    for item in selected_items:
        print(f"- {item}")
    print("=" * 60)
    
    # 7. Membuat dan Menyimpan Grafik Perkembangan Fitness
    plt.figure(figsize=(12, 7))
    
    # Plot sebaran fitness individu (gray scatter points dengan alpha transparansi)
    for i in range(jumlah_generasi):
        x = [i + 1] * len(all_fitness[i])
        y = all_fitness[i]
        plt.scatter(x, y, color='gray', alpha=0.15, s=20)
        
    # Plot nilai fitness terbaik, terburuk, dan rata-rata dengan garis tebal yang premium
    plt.plot(range(1, jumlah_generasi + 1), best_fitness_list, color='#004aad', linewidth=2.5, label='Fitness Tertinggi (Terbaik)')
    plt.plot(range(1, jumlah_generasi + 1), avg_fitness_list, color='#ff3131', linewidth=2.0, label='Fitness Rata-rata')
    plt.plot(range(1, jumlah_generasi + 1), worst_fitness_list, color='#ffbd59', linewidth=1.8, label='Fitness Terendah (Terburuk)')
    
    # Estetika Grafik
    plt.title('Grafik Perkembangan Nilai Fitness - Algoritma Genetika', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Generasi', fontsize=12, labelpad=10)
    plt.ylabel('Nilai Fitness', fontsize=12, labelpad=10)
    plt.xlim(0.5, jumlah_generasi + 0.5)
    plt.xticks(np.arange(1, jumlah_generasi + 1, step=max(1, jumlah_generasi // 10)))
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(loc='lower right', frameon=True, shadow=True, facecolor='white', framealpha=0.95)
    
    # CRITICAL: Simpan grafik ke file SEBELUM plt.show() agar gambar tidak kosong!
    plt.savefig('fitness_development.png', dpi=300, bbox_inches='tight')
    print("Grafik perkembangan fitness berhasil disimpan sebagai 'fitness_development.png'!")
    
    # Tampilkan grafik ke layar
    plt.show()

if __name__ == "__main__":
    # Menjalankan GA dengan parameter sesuai modul praktikum
    # Default: 50 generasi, 20 populasi, prob_crossover=0.5, prob_mutasi=0.1, kapasitas=50
    run_ga(
        jumlah_generasi=50,
        jumlah_populasi=20,
        prob_crossover=0.5,
        prob_mutasi=0.1,
        kapasitas_tas=50,
        metode_seleksi="roulette",     # Bisa diubah: "roulette" atau "tournament"
        metode_crossover="one_point",   # Bisa diubah: "one_point", "two_point", atau "uniform"
        metode_mutasi="swap"           # Bisa diubah: "swap", "inversion", atau "uniform"
    )
