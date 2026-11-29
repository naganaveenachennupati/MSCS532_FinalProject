
from collections import defaultdict

from baseline_collision import Particle, baseline_collision_count


def optimized_collision_count(
    particles: list[Particle],
    collision_radius: float
) -> tuple[int, int]:
    """
    Detect collisions using cell-based particle grouping.

    Particles are grouped by their cell coordinates.
    Only particles within the same cell are compared.

    Returns:
        Number of collisions and total candidate pair checks.
    """
    if collision_radius < 0:
        raise ValueError("Collision radius cannot be negative.")

    cell_groups = defaultdict(list)

    for particle in particles:
        cell_groups[particle.cell].append(particle)

    collisions = 0
    pair_checks = 0
    radius_squared = collision_radius ** 2

    for cell_particles in cell_groups.values():
        for i in range(len(cell_particles)):
            for j in range(i + 1, len(cell_particles)):
                pair_checks += 1

                first = cell_particles[i]
                second = cell_particles[j]

                dx = first.x - second.x
                dy = first.y - second.y

                distance_squared = dx * dx + dy * dy

                if distance_squared <= radius_squared:
                    collisions += 1

    return collisions, pair_checks


if __name__ == "__main__":
    sample_particles = [
        Particle(1, (0, 0), 0.1, 0.1),
        Particle(2, (0, 0), 0.2, 0.2),
        Particle(3, (0, 0), 0.9, 0.9),
        Particle(4, (1, 0), 1.1, 0.1),
        Particle(5, (1, 0), 1.2, 0.2),
    ]

    baseline_collisions, baseline_checks = baseline_collision_count(
        sample_particles, collision_radius=0.25
    )

    optimized_collisions, optimized_checks = optimized_collision_count(
        sample_particles, collision_radius=0.25
    )

    assert baseline_collisions == optimized_collisions, (
        "Collision counts do not match."
    )

    reduction = (
        (baseline_checks - optimized_checks) / baseline_checks * 100
        if baseline_checks > 0 else 0.0
    )

    print("Cell-Based Collision Detection Comparison")
    print("-----------------------------------------")
    print("Number of particles:", len(sample_particles))
    print("Baseline pair checks:", baseline_checks)
    print("Optimized pair checks:", optimized_checks)
    print("Baseline collisions:", baseline_collisions)
    print("Optimized collisions:", optimized_collisions)
    print(f"Pair-check reduction: {reduction:.2f}%")
    print("Correctness verification: PASSED")
