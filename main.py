import os
import time
import csv
import sys
from src import (
    load_graph,
    generate_undirected_simple,
    generate_directed_multigraph,
    save_graph,
    roberts_flores_ahs,
    roberts_flores_ahg,
    fleury_aes,
    fleury_aeg,
    generate_3d_surface
)

sys.setrecursionlimit(20000)

def run_performance_tests(k_max, data_dir="data", results_dir="results"):
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(data_dir, exist_ok=True)

    step = max(1, (k_max - 10) // 9)
    n_values = [10 + i * step for i in range(10)]
    s_values = [10, 20, 30, 40, 50, 60, 70, 80, 90]

    csv_path = os.path.join(results_dir, "czasy_obliczen.csv")
    
    with open(csv_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Algorithm", "n", "s", "Time"])

        for n in n_values:
            for s in s_values:
                edges_u = generate_undirected_simple(n, s)
                path_u = os.path.join(data_dir, f"undir_n{n}_s{s}.txt")
                save_graph(n, edges_u, path_u)
                
                graph_ahs = load_graph(path_u, 'AHS')
                graph_aes = load_graph(path_u, 'AES')

                start = time.perf_counter()
                roberts_flores_ahs(graph_ahs)
                t_ahs = time.perf_counter() - start
                writer.writerow(['AHS', n, s, t_ahs])

                start = time.perf_counter()
                fleury_aes(graph_aes)
                t_aes = time.perf_counter() - start
                writer.writerow(['AES', n, s, t_aes])

                edges_d = generate_directed_multigraph(n, s)
                path_d = os.path.join(data_dir, f"dir_n{n}_s{s}.txt")
                save_graph(n, edges_d, path_d)
                
                graph_ahg = load_graph(path_d, 'AHG')
                graph_aeg = load_graph(path_d, 'AEG')

                start = time.perf_counter()
                roberts_flores_ahg(graph_ahg)
                t_ahg = time.perf_counter() - start
                writer.writerow(['AHG', n, s, t_ahg])

                start = time.perf_counter()
                fleury_aeg(graph_aeg)
                t_aeg = time.perf_counter() - start
                writer.writerow(['AEG', n, s, t_aeg])
                
    print(f"Zakonczono testy. Wyniki zapisano w: {csv_path}")

def main_menu():
    k_max = 25 
    
    while True:
        print("\n1. Generuj grafy i przeprowadz testy czasowe")
        print("2. Generuj wykresy powierzchniowe 3D")
        print("3. Wyjscie")
        
        choice = input("Wybor: ")
        
        if choice == '1':
            print(f"Rozpoczynanie testow dla k_max = {k_max}...")
            run_performance_tests(k_max)
        elif choice == '2':
            print("Generowanie wykresow 3D...")
            generate_3d_surface("results/czasy_obliczen.csv", "results")
            print("Wykresy zostaly wygenerowane.")
        elif choice == '3':
            break
        else:
            print("Nieprawidlowy wybor.")

if __name__ == "__main__":
    main_menu()