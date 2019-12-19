import unittest

from maze.draw import render
from maze.generator import generate
from maze.solver import neighbors, solve


class MazeTest(unittest.TestCase):
    def test_same_seed(self):
        first = generate(6, 8, 7)
        second = generate(6, 8, 7)
        for row in range(6):
            for col in range(8):
                self.assertEqual(first.cell(row, col).walls, second.cell(row, col).walls)

    def test_path_uses_open_walls(self):
        grid = generate(8, 8, 4)
        path = solve(grid)
        self.assertIsNotNone(path)
        self.assertEqual((0, 0), path[0])
        self.assertEqual((7, 7), path[-1])
        for left, right in zip(path, path[1:]):
            self.assertIn(right, neighbors(grid, left[0], left[1]))

    def test_tiny_maze(self):
        grid = generate(2, 2, 1)
        path = solve(grid)
        self.assertGreaterEqual(len(path), 2)

    def test_finish_mark_stays(self):
        grid = generate(5, 5, 9)
        path = solve(grid)
        text = render(grid, path)
        self.assertIn("S", text)
        self.assertIn("E", text)
        self.assertIn("*", text)


if __name__ == "__main__":
    unittest.main()
