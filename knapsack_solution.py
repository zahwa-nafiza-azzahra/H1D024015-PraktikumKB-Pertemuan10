"""
Solusi 0/1 Knapsack Problem (Masalah Ransel)
Menggunakan Dynamic Programming
"""

# Data barang
items = {
    'Barang1': {'profit': 10, 'size': 5},
    'Barang2': {'profit': 40, 'size': 4},
    'Barang3': {'profit': 30, 'size': 6},
    'Barang4': {'profit': 50, 'size': 3},
    'Barang5': {'profit': 35, 'size': 7}
}

max_size = 15

def knapsack_dp(items, max_size):
    """
    Solve 0/1 Knapsack Problem using Dynamic Programming
    
    Args:
        items: Dictionary dengan nama barang sebagai key dan profit & size sebagai value
        max_size: Kapasitas maksimal gudang
        
    Returns:
        Dictionary berisi solusi optimal
    """
    
    n = len(items)
    item_names = list(items.keys())
    profits = [items[name]['profit'] for name in item_names]
    sizes = [items[name]['size'] for name in item_names]
    
    # Inisialisasi DP table
    # dp[i][w] = profit maksimal dengan menggunakan i barang dan kapasitas w
    dp = [[0 for _ in range(max_size + 1)] for _ in range(n + 1)]
    
    # Isi DP table
    for i in range(1, n + 1):
        for w in range(max_size + 1):
            # Barang ke-(i-1) (karena index mulai dari 0)
            item_profit = profits[i - 1]
            item_size = sizes[i - 1]
            
            # Jika barang ini tidak bisa dimasukkan
            if item_size > w:
                dp[i][w] = dp[i - 1][w]
            else:
                # Pilih maksimal antara include dan exclude barang ini
                include = item_profit + dp[i - 1][w - item_size]
                exclude = dp[i - 1][w]
                dp[i][w] = max(include, exclude)
    
    # Backtrack untuk menemukan barang mana yang dipilih
    selected_items = []
    total_size = 0
    total_profit = dp[n][max_size]
    
    w = max_size
    for i in range(n, 0, -1):
        # Jika profit berbeda, berarti barang ini dimasukkan
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(item_names[i - 1])
            total_size += sizes[i - 1]
            w -= sizes[i - 1]
    
    selected_items.reverse()
    
    return {
        'selected_items': selected_items,
        'total_profit': total_profit,
        'total_size': total_size,
        'dp_table': dp
    }

def print_solution(result, items, max_size):
    """Tampilkan hasil solusi dengan format yang rapi"""
    print("=" * 80)
    print("SOLUSI 0/1 KNAPSACK PROBLEM (Masalah Ransel)")
    print("=" * 80)
    print()
    
    print("DATA INPUT:")
    print("-" * 80)
    print(f"{'Barang':<10} {'Keuntungan':<15} {'Ukuran':<15}")
    print("-" * 80)
    for name, data in items.items():
        print(f"{name:<10} {data['profit']:<15} {data['size']:<15}")
    print("-" * 80)
    print(f"{'Ukuran Maksimal Gudang:':<25} {max_size}")
    print()
    
    print("SOLUSI OPTIMAL:")
    print("-" * 80)
    print(f"Barang yang dipilih: {', '.join(result['selected_items']) if result['selected_items'] else 'Tidak ada barang yang dipilih'}")
    print()
    
    if result['selected_items']:
        print("Detail barang yang dipilih:")
        total_profit_check = 0
        total_size_check = 0
        for item_name in result['selected_items']:
            profit = items[item_name]['profit']
            size = items[item_name]['size']
            total_profit_check += profit
            total_size_check += size
            print(f"  {item_name}: Keuntungan = {profit}, Ukuran = {size}")
        print()
    
    print(f"Total Keuntungan: {result['total_profit']}")
    print(f"Total Ukuran yang digunakan: {result['total_size']}/{max_size}")
    print(f"Kapasitas sisa: {max_size - result['total_size']}")
    print()
    
    print("DP TABLE (Profit maksimal untuk setiap kombinasi barang dan kapasitas):")
    print("-" * 80)
    
    # Header
    print(f"{'i':<5}", end='')
    for w in range(max_size + 1):
        print(f"{w:<5}", end='')
    print()
    
    # Isi table
    item_names = list(items.keys())
    for i in range(len(result['dp_table'])):
        if i == 0:
            print(f"{'0':<5}", end='')
        else:
            print(f"{item_names[i-1]:<5}", end='')
        
        for w in range(len(result['dp_table'][i])):
            print(f"{result['dp_table'][i][w]:<5}", end='')
        print()
    
    print()
    print("=" * 80)

def print_all_combinations(items, max_size):
    """
    Tampilkan semua kombinasi yang mungkin dan profit-nya
    (untuk verifikasi dengan brute force)
    """
    print("\nSEMUA KOMBINASI YANG MUNGKIN:")
    print("-" * 100)
    print(f"{'No':<5} {'Kombinasi':<40} {'Total Ukuran':<15} {'Total Keuntungan':<15} {'Valid':<10}")
    print("-" * 100)
    
    item_names = list(items.keys())
    n = len(items)
    
    valid_combinations = []
    
    # Try all 2^n combinations
    for mask in range(1 << n):
        combination = []
        total_size = 0
        total_profit = 0
        
        for i in range(n):
            if mask & (1 << i):
                combination.append(item_names[i])
                total_size += items[item_names[i]]['size']
                total_profit += items[item_names[i]]['profit']
        
        is_valid = total_size <= max_size
        if is_valid:
            valid_combinations.append((combination, total_size, total_profit))
        
        comb_str = ', '.join(combination) if combination else 'Kosong'
        status = 'Valid' if is_valid else 'Invalid'
        
        print(f"{mask+1:<5} {comb_str:<40} {total_size:<15} {total_profit:<15} {status:<10}")
    
    print("-" * 100)
    print()
    
    # Cari solusi terbaik
    best_combination = max(valid_combinations, key=lambda x: x[2])
    print(f"Solusi terbaik: {', '.join(best_combination[0]) if best_combination[0] else 'Kosong'}")
    print(f"Profit maksimal: {best_combination[2]}")
    print()

if __name__ == "__main__":
    # Jalankan solver
    result = knapsack_dp(items, max_size)
    
    # Tampilkan hasil
    print_solution(result, items, max_size)
    
    # Tampilkan semua kombinasi untuk verifikasi
    print_all_combinations(items, max_size)
    
    # Simpan hasil ke file
    with open('d:\Semester4\PraktikumKecerdasanBuatan\Pertemuan10\hasil_knapsack.txt', 'w') as f:
        f.write("SOLUSI 0/1 KNAPSACK PROBLEM\n")
        f.write("="*80 + "\n\n")
        f.write("BARANG TERPILIH:\n")
        f.write(f"{', '.join(result['selected_items']) if result['selected_items'] else 'Tidak ada'}\n\n")
        f.write(f"Total Keuntungan: {result['total_profit']}\n")
        f.write(f"Total Ukuran: {result['total_size']}/{max_size}\n")
