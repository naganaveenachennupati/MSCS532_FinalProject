
import random
import unittest

from baseline_collision import Particle, baseline_collision_count
from optimized_collision import optimized_collision_count


class TestCollisionOptimization(unittest.TestCase):

    def compare_algorithms(self, particles, radius):
        """Verify that both algorithms detect identical collisions."""
        baseline = baseline_collision_count(particles, radius)
        optimized = optimized_collision_count(particles, radius)

        self.assertEqual(baseline[0], optimized[0])
        self.assertLessEqual(optimized[1], baseline[1])
        return baseline, optimized

    def test_reference_sample(self):
        particles = [
            Particle(1, (0, 0), 0.1, 0.1),
            Particle(2, (0, 0), 0.2, 0.2),
            Particle(3, (0, 0), 0.9, 0.9),
            Particle(4, (1, 0), 1.1, 0.1),
            Particle(5, (1, 0), 1.2, 0.2),
        ]

        baseline, optimized = self.compare_algorithms(particles, 0.25)
        self.assertEqual(baseline, (2, 10))
        self.assertEqual(optimized, (2, 4))

    def test_empty_input(self):
        baseline, optimized = self.compare_algorithms([], 0.2)
        self.assertEqual(baseline, (0, 0))
        self.assertEqual(optimized, (0, 0))

    def test_single_particle(self):
        particles = [Particle(1, (0, 0), 0.1, 0.1)]
        baseline, optimized = self.compare_algorithms(particles, 0.2)
        self.assertEqual(baseline, (0, 0))
        self.assertEqual(optimized, (0, 0))

    def test_same_cell_without_collision(self):
        particles = [
            Particle(1, (0, 0), 0.0, 0.0),
            Particle(2, (0, 0), 0.5, 0.5),
            Particle(3, (0, 0), 1.0, 1.0),
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.1)
        self.assertEqual(baseline, (0, 3))
        self.assertEqual(optimized, (0, 3))

    def test_different_cells_same_position(self):
        particles = [
            Particle(1, (0, 0), 0.5, 0.5),
            Particle(2, (1, 0), 0.5, 0.5),
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.2)
        self.assertEqual(baseline, (0, 1))
        self.assertEqual(optimized, (0, 0))

    def test_exact_collision_boundary(self):
        particles = [
            Particle(1, (0, 0), 0.0, 0.0),
            Particle(2, (0, 0), 0.3, 0.4),
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.5)
        self.assertEqual(baseline[0], 1)
        self.assertEqual(optimized[0], 1)

    def test_zero_radius_same_position(self):
        particles = [
            Particle(1, (0, 0), 0.5, 0.5),
            Particle(2, (0, 0), 0.5, 0.5),
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.0)
        self.assertEqual(baseline[0], 1)
        self.assertEqual(optimized[0], 1)

    def test_negative_collision_radius(self):
        particles = [Particle(1, (0, 0), 0.1, 0.1)]

        with self.assertRaises(ValueError):
            baseline_collision_count(particles, -0.1)

        with self.assertRaises(ValueError):
            optimized_collision_count(particles, -0.1)

    def test_all_particles_in_one_cell(self):
        particles = [
            Particle(i, (0, 0), i / 30, 0.0)
            for i in range(30)
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.1)
        self.assertEqual(baseline[1], 435)
        self.assertEqual(optimized[1], 435)

    def test_one_particle_per_cell(self):
        particles = [
            Particle(i, (i, 0), 0.5, 0.5)
            for i in range(30)
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.1)
        self.assertEqual(baseline[1], 435)
        self.assertEqual(optimized[1], 0)
        self.assertEqual(optimized[0], 0)

    def test_large_random_dataset(self):
        rng = random.Random(532)
        particles = [
            Particle(
                i,
                (rng.randrange(8), rng.randrange(8)),
                rng.random(),
                rng.random(),
            )
            for i in range(250)
        ]
        baseline, optimized = self.compare_algorithms(particles, 0.1)
        self.assertLess(optimized[1], baseline[1])

    def test_input_not_modified(self):
        particles = [
            Particle(1, (0, 0), 0.2, 0.3),
            Particle(2, (1, 0), 0.4, 0.5),
            Particle(3, (0, 0), 0.3, 0.4),
        ]
        original = particles.copy()

        self.compare_algorithms(particles, 0.2)
        self.assertEqual(particles, original)


if __name__ == "__main__":
    unittest.main()
