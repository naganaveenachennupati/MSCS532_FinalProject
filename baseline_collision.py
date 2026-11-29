
from dataclasses import dataclass


@dataclass(frozen=True)
class Particle:
    """Represent a particle with a cell and 2D position."""

    particle_id: int
    cell: tuple[int, int]
    x: float
    y: float


def baseline_collision_count(
    particles: list[Particle],
    collision_radius: float
) -> tuple[int, int]:
    """
    Detect collisions by checking every unique particle pair.

    Only particles in the same cell are eligible to collide.
    Returns the number of collisions and total pair checks.
    """
    if collision_radius < 0:
        raise ValueError("Collision radius cannot be negative.")

    collisions = 0
    pair_checks = 0
    radius_squared = collision_radius ** 2

    for i in range(len(particles)):
        for j in range(i + 1, len(particles)):
            pair_checks += 1

            first = particles[i]
            second = particles[j]

            if first.cell != second.cell:
                continue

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

    collisions, checks = baseline_collision_count(
        sample_particles,
        collision_radius=0.25
    )

    print("Baseline Particle Collision Detection")
    print("Number of particles:", len(sample_particles))
    print("Total pair checks:", checks)
    print("Collisions detected:", collisions)
