import os
import json
import csv
import copy
import statistics

from algorithms.bellman_ford import bellman_ford
from algorithms.floyd_warshall import floyd_warshall
from algorithms.dijkstra import dijkstra
from measurement.energy_meter import measure_time_and_energy

INF = 10**9
NUM_RUNS = 5

DATASETS = {
    "small_sparse": os.path.join("datasets", "graph_small_sparse.json"),
    "small_medium": os.path.join("datasets", "graph_small_medium.json"),
    "small_dense": os.path.join("datasets", "graph_small_dense.json"),
    "medium_sparse": os.path.join("datasets", "graph_medium_sparse.json"),
    "medium_medium": os.path.join("datasets", "graph_medium_medium.json"),
    "medium_dense": os.path.join("datasets", "graph_medium_dense.json"),
    "large_sparse": os.path.join("datasets", "graph_large_sparse.json"),
    "large_medium": os.path.join("datasets", "graph_large_medium.json"),
    "large_dense": os.path.join("datasets", "graph_large_dense.json"),
}


def load_matrix(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def matrix_to_edge_list(matrix):
    edges = []
    n = len(matrix)

    for i in range(n):
        for j in range(n):
            w = matrix[i][j]
            if i != j and w != INF:
                edges.append((i, j, w))

    return edges


def matrix_to_adj_list(matrix):
    n = len(matrix)
    adj = [[] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            w = matrix[i][j]
            if i != j and w != INF:
                adj[i].append((j, w))

    return adj


def run_multiple_times(func, *args, num_runs=NUM_RUNS, copy_input=False):
    times = []
    energies = []

    for _ in range(num_runs):
        if copy_input:
            current_args = [copy.deepcopy(arg) for arg in args]
        else:
            current_args = list(args)

        elapsed, energy, _ = measure_time_and_energy(func, *current_args)
        times.append(elapsed)
        energies.append(energy)

    time_mean = statistics.mean(times)
    time_std = statistics.stdev(times) if len(times) > 1 else 0.0

    energy_mean = statistics.mean(energies)
    energy_std = statistics.stdev(energies) if len(energies) > 1 else 0.0

    return time_mean, time_std, energy_mean, energy_std


def main():
    os.makedirs("results", exist_ok=True)

    results_path = os.path.join("results", "results_detailed.csv")

    with open(results_path, "w", newline="", encoding="utf-8") as rf:
        writer = csv.writer(rf)
        writer.writerow([
            "Algorithm",
            "Dataset",
            "NumNodes",
            "NumEdges",
            "TimeMean_s",
            "TimeStd_s",
            "EnergyMean_J",
            "EnergyStd_J",
            "Runs"
        ])

        for dataset_name, dataset_path in DATASETS.items():
            print(f"\n=== Dataset: {dataset_name} ===")

            matrix = load_matrix(dataset_path)
            n = len(matrix)
            edges = matrix_to_edge_list(matrix)
            adj_list = matrix_to_adj_list(matrix)
            num_edges = len(edges)

            print(f"Düğüm sayısı: {n}")
            print(f"Kenar sayısı: {num_edges}")

            print("Floyd-Warshall çalıştırılıyor...")
            fw_time_mean, fw_time_std, fw_energy_mean, fw_energy_std = run_multiple_times(
                floyd_warshall,
                matrix,
                num_runs=NUM_RUNS,
                copy_input=True
            )
            writer.writerow([
                "FloydWarshall",
                dataset_name,
                n,
                num_edges,
                fw_time_mean,
                fw_time_std,
                fw_energy_mean,
                fw_energy_std,
                NUM_RUNS
            ])

            print("Bellman-Ford çalıştırılıyor...")
            bf_time_mean, bf_time_std, bf_energy_mean, bf_energy_std = run_multiple_times(
                bellman_ford,
                edges,
                0,
                num_runs=NUM_RUNS,
                copy_input=False
            )
            writer.writerow([
                "BellmanFord",
                dataset_name,
                n,
                num_edges,
                bf_time_mean,
                bf_time_std,
                bf_energy_mean,
                bf_energy_std,
                NUM_RUNS
            ])

            print("Dijkstra çalıştırılıyor...")
            dj_time_mean, dj_time_std, dj_energy_mean, dj_energy_std = run_multiple_times(
                dijkstra,
                adj_list,
                0,
                num_runs=NUM_RUNS,
                copy_input=False
            )
            writer.writerow([
                "Dijkstra",
                dataset_name,
                n,
                num_edges,
                dj_time_mean,
                dj_time_std,
                dj_energy_mean,
                dj_energy_std,
                NUM_RUNS
            ])

            print(f"Floyd-Warshall  -> süre: {fw_time_mean:.6f} s | enerji: {fw_energy_mean:.6f} J")
            print(f"Bellman-Ford    -> süre: {bf_time_mean:.6f} s | enerji: {bf_energy_mean:.6f} J")
            print(f"Dijkstra        -> süre: {dj_time_mean:.6f} s | enerji: {dj_energy_mean:.6f} J")

    print("\nTüm deneyler tamamlandı.")
    print(f"Ayrıntılı sonuç dosyası: {results_path}")


if __name__ == "__main__":
    main()