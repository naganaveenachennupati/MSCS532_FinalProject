
import csv
import random
import statistics
from pathlib import Path
from time import perf_counter_ns

from baseline_collision import Particle, baseline_collision_count
from optimized_collision import optimized_collision_count


SEED = 532
PARTICLE_COUNTS = [300, 600, 1200, 2400]
GRID_SIZES = [1, 8, 16]
REPEATS = 5
COLLISION_RADIUS = 0.02

RESULTS_DIR = Path("results")


def generate_particles(count, grid_size):
    """Generate reproducible particles in a 2D unit square."""
    rng = random.Random(SEED + count * 31 + grid_size * 1009)
    particles = []

    for particle_id in range(count):
        x = rng.random()
        y = rng.random()

        cell = (
            min(int(x * grid_size), grid_size - 1),
            min(int(y * grid_size), grid_size - 1),
        )

        particles.append(Particle(particle_id, cell, x, y))

    return particles


def measure(algorithm, particles):
    """Measure only the collision-counting operation."""
    start = perf_counter_ns()

    collisions, pair_checks = algorithm(
        particles, COLLISION_RADIUS
    )

    elapsed_ms = (perf_counter_ns() - start) / 1_000_000
    return collisions, pair_checks, elapsed_ms


def write_csv(path, rows, fieldnames):
    """Save experiment results to a CSV file."""
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def run_benchmarks():
    RESULTS_DIR.mkdir(exist_ok=True)

    trial_rows = []
    summary_rows = []

    print("MSCS-532 Final Project: Collision Optimization Benchmark")
    print("=" * 66)
    print(f"Trials per configuration: {REPEATS}")
    print(f"Collision radius: {COLLISION_RADIUS}")
    print()

    for grid_size in GRID_SIZES:
        for count in PARTICLE_COUNTS:
            particles = generate_particles(count, grid_size)

            baseline_times = []
            optimized_times = []

            for trial in range(1, REPEATS + 1):
                # Alternate execution order to reduce ordering bias.
                algorithms = [
                    ("baseline", baseline_collision_count),
                    ("optimized", optimized_collision_count),
                ]

                if trial % 2 == 0:
                    algorithms.reverse()

                results = {}

                for name, algorithm in algorithms:
                    collisions, checks, elapsed = measure(
                        algorithm, particles
                    )

                    results[name] = (collisions, checks)

                    if name == "baseline":
                        baseline_times.append(elapsed)
                    else:
                        optimized_times.append(elapsed)

                    trial_rows.append({
                        "grid_size": grid_size,
                        "particles": count,
                        "trial": trial,
                        "algorithm": name,
                        "runtime_ms": round(elapsed, 6),
                        "collisions": collisions,
                        "pair_checks": checks,
                    })

                baseline_result = results["baseline"]
                optimized_result = results["optimized"]

                if baseline_result[0] != optimized_result[0]:
                    raise AssertionError(
                        "Collision results do not match."
                    )

                if optimized_result[1] > baseline_result[1]:
                    raise AssertionError(
                        "Optimized pair count exceeds baseline."
                    )

            baseline_mean = statistics.mean(baseline_times)
            optimized_mean = statistics.mean(optimized_times)

            baseline_std = statistics.stdev(baseline_times)
            optimized_std = statistics.stdev(optimized_times)

            speedup = baseline_mean / optimized_mean

            baseline_checks = baseline_result[1]
            optimized_checks = optimized_result[1]

            reduction = (
                100 * (baseline_checks - optimized_checks)
                / baseline_checks
                if baseline_checks else 0.0
            )

            summary_rows.append({
                "grid_size": grid_size,
                "particles": count,
                "baseline_mean_ms": round(baseline_mean, 6),
                "optimized_mean_ms": round(optimized_mean, 6),
                "baseline_std_ms": round(baseline_std, 6),
                "optimized_std_ms": round(optimized_std, 6),
                "speedup": round(speedup, 4),
                "baseline_checks": baseline_checks,
                "optimized_checks": optimized_checks,
                "pair_reduction_pct": round(reduction, 4),
                "collisions": baseline_result[0],
            })

            print(
                f"Grid {grid_size}x{grid_size} | "
                f"n={count:4d} | "
                f"Baseline={baseline_mean:9.3f} ms | "
                f"Optimized={optimized_mean:9.3f} ms | "
                f"Speedup={speedup:7.2f}x | "
                f"Reduction={reduction:6.2f}%"
            )

    write_csv(
        RESULTS_DIR / "benchmark_trials.csv",
        trial_rows,
        list(trial_rows[0].keys()),
    )

    write_csv(
        RESULTS_DIR / "benchmark_summary.csv",
        summary_rows,
        list(summary_rows[0].keys()),
    )

    print()
    print(f"Completed {len(trial_rows)} timed runs.")
    print("Saved: results/benchmark_trials.csv")
    print("Saved: results/benchmark_summary.csv")
    print("All collision correctness checks: PASSED")


if __name__ == "__main__":
    run_benchmarks()
