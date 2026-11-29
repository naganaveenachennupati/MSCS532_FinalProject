
import csv
from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = PROJECT_DIR / "results"
SUMMARY_FILE = RESULTS_DIR / "benchmark_summary.csv"


def load_results():
    """Load the actual measured benchmark summary."""
    with SUMMARY_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        return list(csv.DictReader(file))


def plot_runtime_comparison(rows, grid_size):
    """Compare baseline and optimized runtimes for one grid."""
    selected = sorted(
        [
            row for row in rows
            if int(row["grid_size"]) == grid_size
        ],
        key=lambda row: int(row["particles"])
    )

    sizes = [int(row["particles"]) for row in selected]

    baseline = [
        float(row["baseline_mean_ms"]) for row in selected
    ]
    optimized = [
        float(row["optimized_mean_ms"]) for row in selected
    ]

    baseline_std = [
        float(row["baseline_std_ms"]) for row in selected
    ]
    optimized_std = [
        float(row["optimized_std_ms"]) for row in selected
    ]

    plt.figure(figsize=(9, 5.5))

    plt.errorbar(
        sizes, baseline,
        yerr=baseline_std,
        marker="o", capsize=4,
        linewidth=2,
        label="Baseline: All-Pairs Comparison"
    )

    plt.errorbar(
        sizes, optimized,
        yerr=optimized_std,
        marker="s", capsize=4,
        linewidth=2,
        label="Optimized: Cell-Based Grouping"
    )

    plt.title(
        f"Particle Collision Detection - "
        f"{grid_size} x {grid_size} Grid"
    )
    plt.xlabel("Number of Particles")
    plt.ylabel("Mean Runtime (ms)")
    plt.xticks(sizes)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    filename = (
        RESULTS_DIR /
        f"runtime_comparison_grid_{grid_size}.png"
    )

    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Created: {filename.name}")


def plot_speedup_comparison(rows):
    """Show measured speedup across all grid configurations."""
    plt.figure(figsize=(9, 5.5))

    for grid_size in [1, 8, 16]:
        selected = sorted(
            [
                row for row in rows
                if int(row["grid_size"]) == grid_size
            ],
            key=lambda row: int(row["particles"])
        )

        sizes = [
            int(row["particles"]) for row in selected
        ]
        speedups = [
            float(row["speedup"]) for row in selected
        ]

        plt.plot(
            sizes, speedups,
            marker="o", linewidth=2,
            label=f"{grid_size} x {grid_size} Grid"
        )

    plt.axhline(
        y=1.0, linestyle="--",
        color="gray", linewidth=1,
        label="No Speedup (1x)"
    )

    plt.title("Runtime Speedup from Cell-Based Optimization")
    plt.xlabel("Number of Particles")
    plt.ylabel("Speedup (Baseline / Optimized)")
    plt.xticks([300, 600, 1200, 2400])
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    filename = RESULTS_DIR / "speedup_comparison.png"

    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Created: {filename.name}")


def main():
    rows = load_results()

    for grid_size in [1, 8, 16]:
        plot_runtime_comparison(rows, grid_size)

    plot_speedup_comparison(rows)

    print("All four performance graphs generated successfully.")


if __name__ == "__main__":
    main()
