import random

from maze.grid import Grid

DIRS = (
    ("N", -1, 0, "S"),
    ("S", 1, 0, "N"),
    ("E", 0, 1, "W"),
    ("W", 0, -1, "E"),
)


def generate(rows, cols, seed=None):
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    grid = Grid(rows, cols)
    visited = set()
    stack = [(0, 0)]
    visited.add((0, 0))
    while len(stack) > 0:
        row, col = stack[-1]
        options = []
        for name, dr, dc, back in DIRS:
            nr = row + dr
            nc = col + dc
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols:
                continue
            if (nr, nc) in visited:
                continue
            options.append((name, nr, nc, back))
        if len(options) == 0:
            stack.pop()
            continue
        pick = options[rng.randrange(len(options))]
        name, nr, nc, back = pick
        grid.cell(row, col).walls[name] = False
        grid.cell(nr, nc).walls[back] = False
        visited.add((nr, nc))
        stack.append((nr, nc))
    if len(visited) != rows * cols:
        raise RuntimeError("generator left a closed cell")
    return grid
