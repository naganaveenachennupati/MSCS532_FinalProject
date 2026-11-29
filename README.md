
# MSCS 532 Final Project Part 1
## Cell-Based Data Structure Optimization for Particle Collision Detection

**Student:** Naga Naveena Chennupati  
**Course:** MSCS 532 – Algorithms and Data Structures  
**University:** University of the Cumberlands

## Project Overview

This project demonstrates a cell-based data structure optimization technique inspired by the empirical study *An Empirical Study of High Performance Computing (HPC) Performance Bugs*.

The goal is to reduce unnecessary particle-pair comparisons by organizing particles into spatial cells.

Two Python implementations are compared:

1. **Baseline:** Examines every unique particle pair and checks whether the particles share a cell before testing their distance.
2. **Optimized:** Uses a dictionary to group particles by cell and examines only pairs belonging to the same cell.

Both implementations use the same simplified collision rule, allowing correctness and performance to be compared directly.

This is a single-threaded Python prototype, not a full HPC simulation or an implementation of OpenFOAM.

## Project Structure

```text
MSCS532_FinalProject/
├── baseline_collision.py
├── optimized_collision.py
├── test_collision.py
├── benchmark_collision.py
├── generate_graphs.py
├── requirements.txt
├── README.md
└── results/
    ├── benchmark_trials.csv
    ├── benchmark_summary.csv
    ├── runtime_comparison_grid_1.png
    ├── runtime_comparison_grid_8.png
    ├── runtime_comparison_grid_16.png
    └── speedup_comparison.png
```

## Implementation

### Baseline Algorithm

The baseline algorithm checks all unique particle pairs.

For n particles, the number of pair checks is:

n(n - 1) / 2

Its time complexity is O(n²), even when most particles belong to different cells.

### Optimized Algorithm

The optimized implementation uses `defaultdict(list)` to group particles by their cell coordinates.

Instead of checking every possible pair, the algorithm compares particles only within each cell.

The expected running time is:

O(n + sum(k_i²))

Here, k_i represents the number of particles in cell i.

The optimization can substantially reduce candidate comparisons when particles are distributed across many cells. Its worst-case time complexity remains O(n²) when all particles occupy one cell.

Dictionary grouping also requires additional auxiliary memory, approximately O(n + b), where b is the number of occupied cells.

## Testing and Validation

The project includes 12 automated tests covering:

- Normal collision detection
- Empty input
- Single-particle input
- Same-cell and different-cell cases
- Collision-distance boundaries
- Zero and negative collision radii
- Dense single-cell configurations
- One particle per cell
- Random particle distributions
- Input preservation
- Agreement between baseline and optimized collision counts

Final verified result:

**12 tests passed successfully.**

Run the tests using:

```powershell
python -m unittest -v test_collision.py
```

## Benchmark Methodology

The performance experiment evaluates:

- Particle counts: 300, 600, 1200, and 2400
- Grid configurations: 1 × 1, 8 × 8, and 16 × 16
- Algorithms: Baseline and optimized
- Repetitions: Five per configuration
- Collision radius: 0.02
- Reproducible seed: 532

The experiment includes 120 timed algorithm executions.

Execution times were recorded using Python's `time.perf_counter_ns()`.

The benchmark reports mean runtime, sample standard deviation, runtime speedup, and reduction in candidate pair comparisons.

Collision counts are validated for agreement between the two algorithms.

## Experimental Results

The following results were measured at 2,400 particles.

| Grid | Baseline (ms) | Optimized (ms) | Speedup | Pair Reduction |
|---|---:|---:|---:|---:|
| 1 × 1 | 339.804 | 262.035 | 1.30x | 0.00% |
| 8 × 8 | 166.033 | 3.745 | 44.33x | 98.43% |
| 16 × 16 | 163.106 | 1.339 | 121.79x | 99.60% |

These values are from the completed local benchmark, rather than estimates of HPC cluster performance.

### Key Findings

The 1 × 1 grid produces no reduction in candidate pairs because every particle belongs to the same cell. The optimized implementation nevertheless runs somewhat faster because its code follows a different execution path.

For the 8 × 8 and 16 × 16 grids, cell-based grouping eliminates most unnecessary candidate comparisons.

The largest observed speedup was approximately 121.79x for 2,400 particles in the 16 × 16 configuration.

These results demonstrate that optimization effectiveness depends on particle distribution, cell occupancy, and implementation overhead.

## Performance Visualizations

The `results` directory includes four graphs:

1. `runtime_comparison_grid_1.png`
2. `runtime_comparison_grid_8.png`
3. `runtime_comparison_grid_16.png`
4. `speedup_comparison.png`

The runtime graphs show measured mean execution times with standard-deviation error bars. The speedup graph compares the three grid configurations.

## How to Run the Project

### Requirements

Python 3 and Matplotlib are required.

Install the plotting dependency:

```powershell
python -m pip install -r requirements.txt
```

### Run the baseline demonstration

```powershell
python baseline_collision.py
```

### Run the optimized demonstration

```powershell
python optimized_collision.py
```

### Run automated tests

```powershell
python -m unittest -v test_collision.py
```

### Run the benchmark

```powershell
python benchmark_collision.py
```

This generates:

- `results/benchmark_trials.csv`
- `results/benchmark_summary.csv`

**Note:** The completed benchmark CSV files contain the results used in the report. Rerunning the benchmark can produce different timings and overwrite these files.

### Generate performance graphs

```powershell
python generate_graphs.py
```

This generates the four performance figures from `benchmark_summary.csv`.

## Limitations

This project models same-cell collision eligibility and does not perform cross-cell neighbor searches or simulate full particle physics.

The prototype is single-threaded and was evaluated using Python on a local computer. Its measurements should not be interpreted as performance results from an actual HPC cluster.

The optimized algorithm introduces dictionary storage and grouping overhead. When particles are concentrated in one cell, it cannot reduce the number of pair comparisons.

## Conclusion

This project demonstrates how organizing data according to the operations performed on it can improve algorithmic efficiency.

The experiments show that cell-based grouping can provide substantial performance improvements when particles are distributed across many cells, while also revealing the limitations of the approach for dense single-cell configurations.

The findings illustrate why both theoretical complexity and measured execution time are necessary when evaluating data structure optimizations.
