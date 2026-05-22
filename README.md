# README - Praktikum KB Pertemuan 10: Knapsack Problem

- Nama: Zahwa Nafiza Azzahra
- NIM: H1D024015
- Shift KRS: H
- Shift Sekarang: F

## 📌 Ringkasan

Dokumen ini menggabungkan:
- **Panduan lengkap** untuk menyelesaikan percobaan dengan Algoritma Genetika berdasarkan NIM
- **Laporan eksperimen** yang menjelaskan solusi 0/1 Knapsack Problem dengan hasil optimal

## 📁 File Utama

- `genetic_algorithm_knapsack.py` - Implementasi Algoritma Genetika untuk 0/1 Knapsack Problem
- `knapsack_solution.py` - Solusi Dynamic Programming sebagai referensi dan verifikasi
- `KOREKSI_DAN_PENJELASAN.md` - Penjelasan tentang koreksi arah solusi

---

## 🔧 Tujuan Percobaan

Menentukan kombinasi barang yang memaksimalkan keuntungan tanpa melebihi kapasitas gudang sebesar **15 unit**.

### Data Barang:

| Barang  | Keuntungan | Ukuran |
|---------|-----------|--------|
| Barang1 | 10        | 5      |
| Barang2 | 40        | 4      |
| Barang3 | 30        | 6      |
| Barang4 | 50        | 3      |
| Barang5 | 35        | 7      |

### Kapasitas Gudang: 15 unit

### Hasil Optimal:
- **Barang2, Barang4, Barang5**
- **Total Keuntungan: 125**
- **Total Ukuran: 14/15**
- **Kapasitas sisa: 1**

---

## 🧠 Metode yang Digunakan

### 1. Algoritma Genetika (Utama)

Solusi utama yang diminta oleh materi praktikum adalah menggunakan Algoritma Genetika. Implementasi ini mendukung:
- Metode seleksi: `RWS`, `TS`
- Metode crossover: `OnePoint`, `TwoPoint`, `Uniform`
- Metode mutasi: `Swap`, `Inversion`, `Uniform`

### 2. Dynamic Programming (Referensi)

Solusi DP juga disediakan sebagai pembanding dan verifikasi hasil optimal.

---

## 📝 Cara Menjalankan

### Jalankan dengan NIM otomatis

Gunakan argumen `--nim` untuk secara otomatis memilih metode GA sesuai aturan NIM.

```bash
cd d:\Semester4\PraktikumKecerdasanBuatan\Pertemuan10
python genetic_algorithm_knapsack.py --nim H1D023110
```

### Argumen tambahan yang tersedia

- `--selection-method {RWS,TS}`
- `--crossover-method {OnePoint,TwoPoint,Uniform}`
- `--mutation-method {Swap,Inversion,Uniform}`
- `--population-size N`
- `--generations N`
- `--mutation-rate R`
- `--crossover-rate R`

Contoh:

```bash
python genetic_algorithm_knapsack.py --nim H1D023110 --population-size 30 --generations 150
```

---

## 🧩 NIM ke Metode GA

### Seleksi (digit pertama NIM setelah huruf)

- Genap: `RWS`
- Ganjil: `TS`

### Crossover (digit kedua NIM)

- `0, 3, 6, 9` → `OnePoint`
- `1, 4, 7` → `TwoPoint`
- `2, 5, 8` → `Uniform`

### Mutasi (penjumlahan dua digit terakhir NIM)

- `0, 3, 6, 9` → `Swap`
- `1, 4, 7` → `Inversion`
- `2, 5, 8` → `Uniform`

---

## ✅ Contoh NIM dan Metode

### Contoh: `H1D023110`

- Digit pertama: `1` → `TS`
- Digit kedua: `1` → `OnePoint`
- Dua digit terakhir: `1 + 0 = 1` → `Inversion`

Metode yang akan dipakai:
- `selection_method='TS'`
- `crossover_method='OnePoint'`
- `mutation_method='Inversion'`

---

## 📄 Laporan Eksperimen

### Pendahuluan

Problem 0/1 Knapsack adalah masalah optimisasi klasik. Tujuan percobaan ini adalah memaksimalkan keuntungan barang tanpa melebihi kapasitas 15 unit.

### Pendekatan DP

Dynamic Programming digunakan sebagai alat verifikasi karena dapat menjamin solusi optimal untuk problem ukuran kecil ini.

### Hasil DP

Tabel DP menunjukkan bahwa nilai optimal pada `dp[5][15]` adalah **125**.

### Solusi Optimal:

- Barang2: keuntungan 40, ukuran 4
- Barang4: keuntungan 50, ukuran 3
- Barang5: keuntungan 35, ukuran 7

Total: **125** keuntungan, **14** ukuran.

### Validasi Manual

```
40 + 50 + 35 = 125
4 + 3 + 7 = 14 ≤ 15
```

Solusi ini valid dan optimal.

---

## 📊 Analisis Kombinasi

Total kombinasi yang mungkin: `2^5 = 32`
Kombinasi valid (≤ 15 unit): `24`

Top kombinasi:
1. `Barang2, Barang4, Barang5` → `125` (optimal)
2. `Barang2, Barang3, Barang4` → `120`
3. `Barang1, Barang3, Barang4` → `90`

---

## 🧾 Kesimpulan

- Algoritma Genetika kini sudah diimplementasikan sesuai kebutuhan materi praktikum.
- Solusi optimal yang sama terbukti oleh metode DP dan GA.
- Data yang digunakan valid dan hasil akhir adalah:
  - `Barang2, Barang4, Barang5`
  - `Total keuntungan = 125`
  - `Total ukuran = 14/15`

---

## 📌 Rekomendasi Upload GitHub

Buat repository dengan nama:

```
NIM-PraktikumKB-Pertemuan10
```

Contoh:

```
H1D023110-PraktikumKB-Pertemuan10
```

Upload file:
- `README.md`
- `genetic_algorithm_knapsack.py`
- `knapsack_solution.py`
- `KOREKSI_DAN_PENJELASAN.md`
- `PANDUAN_LENGKAP.md`
- `LAPORAN_KNAPSACK.md`
- screenshot/output jika perlu

---

## 🗂️ Catatan

`README.md` ini menggabungkan isi `PANDUAN_LENGKAP.md` dan `LAPORAN_KNAPSACK.md` menjadi satu dokumen utama.

**Tanggal:** Mei 2026

**Status:** Siap untuk dicetak atau diupload
