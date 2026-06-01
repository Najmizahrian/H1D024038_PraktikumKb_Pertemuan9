# Praktikum Kecerdasan Buatan - Pertemuan 9: Algoritma Genetika (Knapsack Problem)

Repositori ini berisi implementasi lengkap **Algoritma Genetika (Genetic Algorithm - GA)** untuk menyelesaikan permasalahan optimasi **Knapsack Problem** menggunakan bahasa pemrograman Python. Kode ini disusun secara modular sesuai dengan instruksi modul praktikum Pertemuan 9.

---

## 📂 Struktur Direktori Project

```text
Algoritma Genetika/
├── EvaluasiFitness.py     # Menghitung fitness & handling batasan kapasitas tas
├── crossover.py           # Operasi silang (One Point, Two Point, Uniform)
├── fitness_development.png # Grafik perkembangan fitness (dihasilkan setelah run)
├── inisiasipopulasi.py    # Membangkitkan populasi awal acak (biner)
├── main.py                # Main orchestrator evolusi generasi & visualisasi
├── mutation.py            # Operasi mutasi (Swap, Inversion, Uniform)
├── selection.py           # Pemilihan orang tua (Roulette Wheel & Tournament)
├── .gitignore             # File konfigurasi git ignore Python
└── README.md              # Dokumentasi lengkap petunjuk praktikum
```

---

## 🛠️ Instalasi Dependency

Sebelum menjalankan program, pastikan Anda telah menginstal Python (versi 3.10 ke atas direkomendasikan) dan library visualisasi data yang dibutuhkan.

Gunakan perintah `pip` berikut pada terminal (CMD/PowerShell/VS Code Terminal):

```bash
pip install matplotlib numpy
```

---

## 🚀 Cara Menjalankan Program

1. Buka folder repositori ini di VS Code atau editor kode pilihan Anda.
2. Jalankan script utama (`main.py`) secara langsung menggunakan perintah:

```bash
python main.py
```

---

## 📄 Penjelasan Singkat Setiap File

### 1. `inisiasipopulasi.py`
Menginisialisasi populasi awal yang berisi kumpulan individu secara acak.
*   **Fungsi Utama:** `inisialisasi_populasi(jumlah_populasi, jumlah_gen)`
*   **Representasi:** Kromosom biner (`1` berarti barang dimasukkan ke tas, `0` berarti barang ditinggalkan).

### 2. `EvaluasiFitness.py`
Menghitung seberapa optimal suatu solusi (kromosom) berdasarkan bobot dan harga barang.
*   **Fungsi Utama:** `hitung_fitness(kromosom, barang, kapasitas_tas)`
*   **Logika:** Menjumlahkan harga barang terpilih. Jika total bobot melebihi kapasitas tas (`50`), individu diberi penalti (fitness = `0`).

### 3. `selection.py`
Menyediakan mekanisme seleksi alam untuk memilih individu terbaik sebagai orang tua.
*   **Fungsi Utama:**
    *   `roulette_wheel_selection`: Seleksi roda roulette di mana probabilitas terpilih sebanding dengan nilai fitness.
    *   `tournament_selection`: Memilih sejumlah `k` peserta acak dan mengambil yang terbaik sebagai pemenang.

### 4. `crossover.py`
Melakukan rekombinasi (kawin silang) dari dua orang tua untuk menghasilkan keturunan baru.
*   **Fungsi Utama:**
    *   `one_point_crossover`: Memotong di satu titik acak dan menukar bagian akhir.
    *   `two_point_crossover`: Memotong di dua titik acak dan menukar segmen tengah.
    *   `uniform_crossover`: Menukar gen secara independen berdasarkan pola masking acak.

### 5. `mutation.py`
Mencegah konvergensi prematur (terjebak pada lokal optimum) dengan memodifikasi kecil gen individu secara acak.
*   **Fungsi Utama:**
    *   `swap_mutation`: Menukar posisi dua gen secara acak.
    *   `inversion_mutation`: Membalik urutan segmen gen di antara dua posisi acak.
    *   `uniform_mutation`: Membalik nilai biner tiap gen berdasarkan rate probabilitas tertentu.

### 6. `main.py`
Program utama yang mensimulasikan evolusi generasi secara teratur:
1. Membangkitkan populasi awal.
2. Mengevaluasi fitness setiap individu.
3. Melakukan seleksi, crossover, dan mutasi untuk melahirkan generasi baru.
4. Menampilkan logs per generasi.
5. Menyimpan grafik ke dalam file `fitness_development.png` dan menampilkannya menggunakan `matplotlib`.

---

## 📊 Contoh Output Program

Berikut adalah contoh log output terminal saat program dijalankan hingga selesai:

```text
============================================================
 MEMULAI EVOLUSI ALGORITMA GENETIKA (Knapsack)
 Seleksi  : ROULETTE
 Crossover: ONE_POINT
 Mutasi   : SWAP
============================================================
Generasi 01: Terbaik = 275 | Rata-rata =  70.8 | Terburuk =   0
Generasi 02: Terbaik = 295 | Rata-rata = 217.2 | Terburuk =   0
...
Generasi 49: Terbaik = 334 | Rata-rata = 300.8 | Terburuk =   0
Generasi 50: Terbaik = 334 | Rata-rata = 312.5 | Terburuk = 254

============================================================
 EVOLUSI SELESAI
============================================================
Kromosom Terbaik     : [0, 0, 0, 0, 1, 1, 1, 1, 1]
Nilai Fitness Terbaik: 334
Total Bobot          : 48 (Kapasitas Maksimal: 50)
Barang Terpilih:
- Barang5
- Barang6
- Barang7
- Barang8
- Barang9
============================================================
Grafik perkembangan fitness berhasil disimpan sebagai 'fitness_development.png'!
```

### 📈 Interpretasi Hasil & Grafik

*   **Penyelesaian Optimal:** Algoritma Genetika berhasil menemukan kombinasi barang yang sangat optimal dengan nilai keuntungan **334** dan total bobot **48** (sangat aman di bawah batas kapasitas **50**). Barang terpilih meliputi `Barang5`, `Barang6`, `Barang7`, `Barang8`, dan `Barang9`.
*   **Grafik Perkembangan (`fitness_development.png`):**
    *   **Garis Biru (Fitness Tertinggi):** Bergerak naik dari generasi awal dan stabil (konvergen) pada nilai maksimum, menunjukkan keberhasilan proses seleksi dan pewarisan gen unggul.
    *   **Garis Merah (Fitness Rata-rata):** Mengalami peningkatan tren, membuktikan populasi secara keseluruhan berevolusi menjadi lebih baik.
    *   **Garis Kuning (Fitness Terendah):** Berfluktuasi naik-turun karena adanya proses mutasi yang melahirkan individu baru secara acak guna mengeksplorasi ruang pencarian.
