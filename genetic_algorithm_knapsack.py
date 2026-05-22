"""
Algoritma Genetika untuk 0/1 Knapsack Problem
Pertemuan 10 - Praktikum Kecerdasan Buatan
"""

import argparse
import numpy as np
import random
from typing import List, Tuple, Dict
import matplotlib.pyplot as plt

# ============================================================================
# KONFIGURASI PROBLEM
# ============================================================================

# Data Barang
ITEMS = {
    'Barang1': {'profit': 10, 'weight': 5},
    'Barang2': {'profit': 40, 'weight': 4},
    'Barang3': {'profit': 30, 'weight': 6},
    'Barang4': {'profit': 50, 'weight': 3},
    'Barang5': {'profit': 35, 'weight': 7}
}

MAX_WEIGHT = 15

# ============================================================================
# KONFIGURASI ALGORITMA GENETIKA
# ============================================================================

class GeneticAlgorithmKnapsack:
    """Implementasi Algoritma Genetika untuk 0/1 Knapsack Problem"""
    
    def __init__(self, 
                 items: Dict, 
                 max_weight: int,
                 population_size: int = 20,
                 max_generations: int = 100,
                 mutation_rate: float = 0.1,
                 crossover_rate: float = 0.8,
                 selection_method: str = 'RWS',  # RWS atau TS
                 crossover_method: str = 'OnePoint',  # OnePoint, TwoPoint, Uniform
                 mutation_method: str = 'Swap'):  # Swap, Inversion, Uniform
        
        self.items = items
        self.max_weight = max_weight
        self.n_items = len(items)
        self.item_names = list(items.keys())
        self.profits = np.array([items[name]['profit'] for name in self.item_names])
        self.weights = np.array([items[name]['weight'] for name in self.item_names])
        
        self.population_size = population_size
        self.max_generations = max_generations
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.selection_method = selection_method
        self.crossover_method = crossover_method
        self.mutation_method = mutation_method
        
        self.population = []
        self.fitness_scores = []
        self.best_individual = None
        self.best_fitness = 0
        self.fitness_history = []
        self.avg_fitness_history = []
        
    def initialize_population(self):
        """Inisialisasi populasi awal secara random"""
        self.population = []
        for _ in range(self.population_size):
            individual = np.random.randint(0, 2, self.n_items)
            self.population.append(individual)
        self.population = np.array(self.population)
    
    def fitness(self, individual: np.ndarray) -> float:
        """
        Hitung fitness untuk satu individu
        Fitness = total profit (jika weight valid) atau penalty (jika melebihi)
        """
        total_weight = np.dot(individual, self.weights)
        total_profit = np.dot(individual, self.profits)
        
        if total_weight <= self.max_weight:
            return total_profit
        else:
            # Penalty untuk individu yang melebihi kapasitas
            penalty = 1000  # Hukuman besar
            excess = total_weight - self.max_weight
            return max(0, total_profit - penalty * excess)
    
    def evaluate_population(self):
        """Hitung fitness untuk semua individu dalam populasi"""
        self.fitness_scores = np.array([self.fitness(ind) for ind in self.population])
        
        # Track best individual
        best_idx = np.argmax(self.fitness_scores)
        if self.fitness_scores[best_idx] > self.best_fitness:
            self.best_fitness = self.fitness_scores[best_idx]
            self.best_individual = self.population[best_idx].copy()
        
        self.fitness_history.append(self.best_fitness)
        self.avg_fitness_history.append(np.mean(self.fitness_scores))
    
    def selection_rws(self) -> List[int]:
        """
        Roulette Wheel Selection (RWS)
        Probabilitas seleksi berbanding lurus dengan fitness
        """
        # Normalize fitness scores (jangan ada yang negatif)
        min_fitness = np.min(self.fitness_scores)
        if min_fitness < 0:
            adjusted_fitness = self.fitness_scores - min_fitness + 1
        else:
            adjusted_fitness = self.fitness_scores + 1
        
        # Hitung probabilitas
        total_fitness = np.sum(adjusted_fitness)
        probabilities = adjusted_fitness / total_fitness
        
        # Pilih parents
        selected_indices = np.random.choice(
            len(self.population),
            size=2,
            p=probabilities,
            replace=True
        )
        return selected_indices
    
    def selection_tournament(self, tournament_size: int = 3) -> List[int]:
        """
        Tournament Selection (TS)
        Random tournament dengan beberapa individu, ambil yang terbaik
        """
        selected_indices = []
        for _ in range(2):
            tournament_idx = np.random.choice(len(self.population), tournament_size, replace=False)
            best_in_tournament = tournament_idx[np.argmax(self.fitness_scores[tournament_idx])]
            selected_indices.append(best_in_tournament)
        return selected_indices
    
    def select_parents(self) -> Tuple[np.ndarray, np.ndarray]:
        """Pilih 2 parent berdasarkan metode seleksi"""
        if self.selection_method.upper() == 'RWS':
            parent_indices = self.selection_rws()
        else:  # TS
            parent_indices = self.selection_tournament()
        
        return self.population[parent_indices[0]], self.population[parent_indices[1]]
    
    def crossover_onepoint(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """One-Point Crossover: potong di satu titik"""
        if np.random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()
        
        point = np.random.randint(1, self.n_items)
        child1 = np.concatenate([parent1[:point], parent2[point:]])
        child2 = np.concatenate([parent2[:point], parent1[point:]])
        return child1, child2
    
    def crossover_twopoint(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Two-Point Crossover: potong di dua titik"""
        if np.random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()
        
        point1 = np.random.randint(1, self.n_items - 1)
        point2 = np.random.randint(point1 + 1, self.n_items)
        
        child1 = np.concatenate([parent1[:point1], parent2[point1:point2], parent1[point2:]])
        child2 = np.concatenate([parent2[:point1], parent1[point1:point2], parent2[point2:]])
        return child1, child2
    
    def crossover_uniform(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Uniform Crossover: setiap gen dipilih random dari parent"""
        if np.random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()
        
        child1 = np.array([parent1[i] if np.random.random() < 0.5 else parent2[i] for i in range(self.n_items)])
        child2 = np.array([parent2[i] if np.random.random() < 0.5 else parent1[i] for i in range(self.n_items)])
        return child1, child2
    
    def crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Crossover berdasarkan metode yang dipilih"""
        if self.crossover_method == 'OnePoint':
            return self.crossover_onepoint(parent1, parent2)
        elif self.crossover_method == 'TwoPoint':
            return self.crossover_twopoint(parent1, parent2)
        else:  # Uniform
            return self.crossover_uniform(parent1, parent2)
    
    def mutate_swap(self, individual: np.ndarray) -> np.ndarray:
        """Swap Mutation: tukar nilai dua gen"""
        if np.random.random() < self.mutation_rate:
            individual = individual.copy()
            idx1, idx2 = np.random.choice(self.n_items, 2, replace=False)
            individual[idx1], individual[idx2] = individual[idx2], individual[idx1]
        return individual
    
    def mutate_inversion(self, individual: np.ndarray) -> np.ndarray:
        """Inversion Mutation: balik urutan gen dalam range"""
        if np.random.random() < self.mutation_rate:
            individual = individual.copy()
            idx1 = np.random.randint(0, self.n_items - 1)
            idx2 = np.random.randint(idx1 + 1, self.n_items)
            individual[idx1:idx2+1] = individual[idx1:idx2+1][::-1]
        return individual
    
    def mutate_uniform(self, individual: np.ndarray) -> np.ndarray:
        """Uniform Mutation: flip setiap gen dengan probabilitas tertentu"""
        if np.random.random() < self.mutation_rate:
            individual = individual.copy()
            for i in range(self.n_items):
                if np.random.random() < self.mutation_rate / self.n_items:
                    individual[i] = 1 - individual[i]
        return individual
    
    def mutate(self, individual: np.ndarray) -> np.ndarray:
        """Mutasi berdasarkan metode yang dipilih"""
        if self.mutation_method == 'Swap':
            return self.mutate_swap(individual)
        elif self.mutation_method == 'Inversion':
            return self.mutate_inversion(individual)
        else:  # Uniform
            return self.mutate_uniform(individual)
    
    def evolve(self) -> Dict:
        """Jalankan algoritma genetika selama max_generations"""
        print("="*80)
        print("ALGORITMA GENETIKA - KNAPSACK PROBLEM")
        print("="*80)
        print(f"Metode Seleksi: {self.selection_method}")
        print(f"Metode Crossover: {self.crossover_method}")
        print(f"Metode Mutasi: {self.mutation_method}")
        print(f"Populasi: {self.population_size} | Generasi: {self.max_generations}")
        print("="*80 + "\n")
        
        # Inisialisasi populasi
        self.initialize_population()
        
        # Evolusi
        for generation in range(self.max_generations):
            # Evaluate current population
            self.evaluate_population()
            
            # Create new population
            new_population = []
            
            # Elitism: simpan individu terbaik
            best_idx = np.argmax(self.fitness_scores)
            new_population.append(self.population[best_idx].copy())
            
            # Generate offspring
            while len(new_population) < self.population_size:
                parent1, parent2 = self.select_parents()
                child1, child2 = self.crossover(parent1, parent2)
                child1 = self.mutate(child1)
                child2 = self.mutate(child2)
                
                new_population.append(child1)
                if len(new_population) < self.population_size:
                    new_population.append(child2)
            
            self.population = np.array(new_population[:self.population_size])
            
            # Print progress
            if (generation + 1) % 10 == 0 or generation == 0:
                print(f"Generasi {generation + 1:3d}: Best Fitness = {self.best_fitness:.2f} | "
                      f"Avg Fitness = {self.avg_fitness_history[-1]:.2f}")
        
        # Final evaluation
        self.evaluate_population()
        
        print("\n" + "="*80)
        print("HASIL AKHIR")
        print("="*80)
        
        return self.get_best_solution()
    
    def get_best_solution(self) -> Dict:
        """Dapatkan solusi terbaik yang ditemukan"""
        selected_items = [self.item_names[i] for i in range(self.n_items) if self.best_individual[i] == 1]
        total_weight = np.dot(self.best_individual, self.weights)
        total_profit = np.dot(self.best_individual, self.profits)
        
        return {
            'selected_items': selected_items,
            'total_profit': total_profit,
            'total_weight': total_weight,
            'individual': self.best_individual,
            'fitness_history': self.fitness_history,
            'avg_fitness_history': self.avg_fitness_history
        }
    
    def print_solution(self, solution: Dict):
        """Tampilkan solusi dengan format yang rapi"""
        print(f"\nBarang yang dipilih: {', '.join(solution['selected_items']) if solution['selected_items'] else 'Tidak ada'}")
        print(f"\nDetail Barang:")
        print(f"{'Barang':<15} {'Keuntungan':<15} {'Ukuran':<15}")
        print("-"*45)
        
        total_profit = 0
        total_weight = 0
        for item_name in solution['selected_items']:
            profit = self.items[item_name]['profit']
            weight = self.items[item_name]['weight']
            total_profit += profit
            total_weight += weight
            print(f"{item_name:<15} {profit:<15} {weight:<15}")
        
        print("-"*45)
        print(f"{'TOTAL':<15} {total_profit:<15} {total_weight:<15}")
        print(f"\nTotal Keuntungan: {solution['total_profit']}")
        print(f"Total Ukuran: {solution['total_weight']}/{self.max_weight}")
        print(f"Kapasitas Sisa: {self.max_weight - solution['total_weight']}")
        print("="*80)


def parse_nim(nim: str) -> Dict[str, int]:
    """Parse NIM dan kembalikan digit yang diperlukan"""
    digits = [int(ch) for ch in nim if ch.isdigit()]
    if len(digits) < 2:
        raise ValueError("NIM harus berisi paling sedikit dua digit angka.")

    return {
        'first_digit': digits[0],
        'second_digit': digits[1],
        'last_two_digits': digits[-2:]
    }


def get_selection_method_from_digit(digit: int) -> str:
    """Tentukan metode seleksi dari digit pertama NIM"""
    return 'TS' if digit % 2 == 1 else 'RWS'


def get_crossover_method_from_digit(digit: int) -> str:
    """Tentukkan metode crossover dari digit kedua NIM"""
    if digit in {0, 3, 6, 9}:
        return 'OnePoint'
    if digit in {1, 4, 7}:
        return 'TwoPoint'
    return 'Uniform'


def get_mutation_method_from_sum(last_two: Tuple[int, int]) -> str:
    """Tentukan metode mutasi berdasarkan penjumlahan dua digit terakhir"""
    total = sum(last_two) % 10
    if total in {0, 3, 6, 9}:
        return 'Swap'
    if total in {1, 4, 7}:
        return 'Inversion'
    return 'Uniform'


def determine_methods_from_nim(nim: str) -> Dict[str, str]:
    """Tentukan metode GA berdasarkan NIM"""
    parsed = parse_nim(nim)
    return {
        'selection_method': get_selection_method_from_digit(parsed['first_digit']),
        'crossover_method': get_crossover_method_from_digit(parsed['second_digit']),
        'mutation_method': get_mutation_method_from_sum(tuple(parsed['last_two_digits']))
    }


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Genetic Algorithm for 0/1 Knapsack Problem')
    parser.add_argument('--nim', type=str, help='NIM mahasiswa untuk memilih metode GA secara otomatis')
    parser.add_argument('--selection-method', type=str, choices=['RWS', 'TS'], help='Metode seleksi: RWS atau TS')
    parser.add_argument('--crossover-method', type=str, choices=['OnePoint', 'TwoPoint', 'Uniform'], help='Metode crossover')
    parser.add_argument('--mutation-method', type=str, choices=['Swap', 'Inversion', 'Uniform'], help='Metode mutasi')
    parser.add_argument('--population-size', type=int, default=20, help='Jumlah populasi')
    parser.add_argument('--generations', type=int, default=100, help='Jumlah generasi')
    parser.add_argument('--mutation-rate', type=float, default=0.1, help='Probabilitas mutasi')
    parser.add_argument('--crossover-rate', type=float, default=0.8, help='Probabilitas crossover')
    args = parser.parse_args()

    selection_method = args.selection_method
    crossover_method = args.crossover_method
    mutation_method = args.mutation_method

    if args.nim:
        data = determine_methods_from_nim(args.nim)
        if selection_method is None:
            selection_method = data['selection_method']
        if crossover_method is None:
            crossover_method = data['crossover_method']
        if mutation_method is None:
            mutation_method = data['mutation_method']

        print(f"NIM terdeteksi: {args.nim}")
        print(f"Metode otomatis dari NIM: Seleksi={data['selection_method']}, Crossover={data['crossover_method']}, Mutasi={data['mutation_method']}")

    selection_method = selection_method or 'RWS'
    crossover_method = crossover_method or 'OnePoint'
    mutation_method = mutation_method or 'Swap'

    ga = GeneticAlgorithmKnapsack(
        items=ITEMS,
        max_weight=MAX_WEIGHT,
        population_size=args.population_size,
        max_generations=args.generations,
        mutation_rate=args.mutation_rate,
        crossover_rate=args.crossover_rate,
        selection_method=selection_method,
        crossover_method=crossover_method,
        mutation_method=mutation_method
    )

    solution = ga.evolve()
    ga.print_solution(solution)
    plot_fitness_history(solution)


def plot_fitness_history(solution: Dict):
    """Plot fitness history"""
    plt.figure(figsize=(10, 6))
    generations = range(len(solution['fitness_history']))
    
    plt.plot(generations, solution['fitness_history'], label='Best Fitness', marker='o', markersize=3)
    plt.plot(generations, solution['avg_fitness_history'], label='Average Fitness', marker='s', markersize=3)
    
    plt.xlabel('Generasi')
    plt.ylabel('Fitness')
    plt.title('Evolusi Fitness Algoritma Genetika - Knapsack Problem')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('d:\\Semester4\\PraktikumKecerdasanBuatan\\Pertemuan10\\fitness_history.png', dpi=300)
    plt.show()
    print("\n✓ Grafik fitness history tersimpan di fitness_history.png")


if __name__ == "__main__":
    main()
