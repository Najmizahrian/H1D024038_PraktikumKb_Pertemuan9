# ==========================================
# FILE: EvaluasiFitness.py
# Deskripsi: Modul untuk menghitung nilai fitness (Evaluasi)
#            pada kasus Knapsack Problem.
# ==========================================

def hitung_fitness(kromosom, barang, kapasitas_tas):
    """
    Fungsi untuk menghitung nilai fitness dari suatu kromosom.
    Fitness didefinisikan sebagai total harga (nilai) dari barang yang dipilih,
    dengan batasan bahwa total bobot barang tidak boleh melebihi kapasitas tas.
    Jika total bobot melebihi kapasitas tas, maka individu diberi penalti (fitness = 0).

    Parameter:
    - kromosom (list): Array biner penanda barang terpilih (1) atau tidak terpilih (0).
    - barang (list of tuple): Daftar barang yang tersedia, format: [("Nama", Harga, Bobot), ...]
    - kapasitas_tas (int): Kapasitas maksimal bobot yang dapat ditampung tas.

    Return:
    - int: Nilai fitness dari individu (total harga barang terpilih atau 0 jika melanggar kapasitas).
    """
    total_harga = 0
    total_bobot = 0
    
    # Periksa setiap gen pada kromosom
    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_harga += barang[i][1] # barang[i][1] adalah Harga/Nilai
            total_bobot += barang[i][2] # barang[i][2] adalah Bobot
            
    # Evaluasi batasan kapasitas tas (Constraint handling)
    if total_bobot > kapasitas_tas:
        return 0 # Penalti jika melebihi kapasitas tas
    else:
        return total_harga # Nilai fitness adalah total harga barang terpilih

# Blok pengujian mandiri (hanya berjalan jika file ini dieksekusi secara langsung)
if __name__ == "__main__":
    print("=== Demo Evaluasi Fitness ===")
    # Contoh data barang (nama, harga, bobot)
    sample_barang = [
        ("Barang1", 60, 10),
        ("Barang2", 100, 20),
        ("Barang3", 120, 30),
        ("Barang4", 90, 25),
        ("Barang5", 70, 15)
    ]
    sample_kapasitas = 50
    
    # 1. Individu dengan bobot aman
    ind1 = [0, 1, 0, 1, 0] # Barang2 (bobot 20, harga 100) + Barang4 (bobot 25, harga 90) => total bobot = 45, total harga = 190
    # 2. Individu dengan bobot melebihi kapasitas (Overweight)
    ind2 = [1, 0, 1, 0, 1] # Barang1 (bobot 10) + Barang3 (bobot 30) + Barang5 (bobot 15) => total bobot = 55 (Melebihi 50!)
    
    print(f"Individu 1 {ind1}: Fitness = {hitung_fitness(ind1, sample_barang, sample_kapasitas)} (Aman, total bobot = 45)")
    print(f"Individu 2 {ind2}: Fitness = {hitung_fitness(ind2, sample_barang, sample_kapasitas)} (Overweight, total bobot = 55 => Penalti 0)")
