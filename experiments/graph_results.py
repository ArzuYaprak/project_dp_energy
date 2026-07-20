import os
import pandas as pd
import matplotlib.pyplot as plt

RESULTS_FILE = os.path.join("results", "results_detailed.csv")
OUTPUT_DIR = "results"

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(RESULTS_FILE)

# Dataset bilgisini parçala: small_sparse -> size=small, density=sparse
df[["Size", "Density"]] = df["Dataset"].str.split("_", expand=True)

size_order = ["small", "medium", "large"]
density_order = ["sparse", "medium", "dense"]
algorithm_order = ["Dijkstra", "BellmanFord", "FloydWarshall"]

df["Size"] = pd.Categorical(df["Size"], categories=size_order, ordered=True)
df["Density"] = pd.Categorical(df["Density"], categories=density_order, ordered=True)
df["Algorithm"] = pd.Categorical(df["Algorithm"], categories=algorithm_order, ordered=True)

df = df.sort_values(["Size", "Density", "Algorithm"])


def save_line_plot_by_density(metric_col, ylabel, filename, title_prefix):
    for density in density_order:
        subset = df[df["Density"] == density]

        plt.figure(figsize=(8, 5))
        for algo in algorithm_order:
            algo_subset = subset[subset["Algorithm"] == algo].sort_values("Size")
            plt.plot(
                algo_subset["Size"],
                algo_subset[metric_col],
                marker="o",
                label=algo
            )

        plt.title(f"{title_prefix} ({density.capitalize()} Graphs)")
        plt.xlabel("Graph Size")
        plt.ylabel(ylabel)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, f"{filename}_{density}.png"))
        plt.close()


def save_bar_plot_for_each_size(metric_col, ylabel, filename, title_prefix):
    for size in size_order:
        subset = df[df["Size"] == size].sort_values(["Density", "Algorithm"])

        densities = density_order
        x = range(len(densities))
        width = 0.25

        plt.figure(figsize=(9, 5))

        for i, algo in enumerate(algorithm_order):
            algo_values = []
            for density in densities:
                row = subset[
                    (subset["Density"] == density) &
                    (subset["Algorithm"] == algo)
                ]
                algo_values.append(row.iloc[0][metric_col])

            positions = [p + (i - 1) * width for p in x]
            plt.bar(positions, algo_values, width=width, label=algo)

        plt.xticks(list(x), [d.capitalize() for d in densities])
        plt.title(f"{title_prefix} ({size.capitalize()} Graphs)")
        plt.xlabel("Graph Density")
        plt.ylabel(ylabel)
        plt.legend()
        plt.grid(True, axis="y")
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, f"{filename}_{size}.png"))
        plt.close()


def save_scatter_time_vs_energy():
    plt.figure(figsize=(8, 5))

    markers = {
        "small": "o",
        "medium": "s",
        "large": "^"
    }

    for algo in algorithm_order:
        algo_df = df[df["Algorithm"] == algo]
        for size in size_order:
            subset = algo_df[algo_df["Size"] == size]
            plt.scatter(
                subset["TimeMean_s"],
                subset["EnergyMean_J"],
                marker=markers[size],
                label=f"{algo}-{size}"
            )

    plt.title("Time vs Energy Consumption")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Energy (Joules)")
    plt.legend(fontsize=8)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "time_vs_energy_scatter.png"))
    plt.close()


def save_summary_tables():
    time_table = df.pivot_table(
        index=["Size", "Density"],
        columns="Algorithm",
        values="TimeMean_s"
    )
    energy_table = df.pivot_table(
        index=["Size", "Density"],
        columns="Algorithm",
        values="EnergyMean_J"
    )

    time_table.to_csv(os.path.join(OUTPUT_DIR, "time_summary_table.csv"))
    energy_table.to_csv(os.path.join(OUTPUT_DIR, "energy_summary_table.csv"))


# 1) Density bazlı line graph
save_line_plot_by_density(
    metric_col="TimeMean_s",
    ylabel="Time (seconds)",
    filename="time_line",
    title_prefix="Execution Time Comparison"
)

save_line_plot_by_density(
    metric_col="EnergyMean_J",
    ylabel="Energy (Joules)",
    filename="energy_line",
    title_prefix="Energy Consumption Comparison"
)

# 2) Size bazlı bar graph
save_bar_plot_for_each_size(
    metric_col="TimeMean_s",
    ylabel="Time (seconds)",
    filename="time_bar",
    title_prefix="Execution Time by Density"
)

save_bar_plot_for_each_size(
    metric_col="EnergyMean_J",
    ylabel="Energy (Joules)",
    filename="energy_bar",
    title_prefix="Energy Consumption by Density"
)

# 3) Time-Energy scatter
save_scatter_time_vs_energy()

# 4) Özet tablolar
save_summary_tables()

print("Grafikler ve özet tablolar başarıyla oluşturuldu.")