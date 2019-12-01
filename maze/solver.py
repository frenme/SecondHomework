from maze.generator import DIRS


def neighbors(grid, row, col):
    cell = grid.cell(row, col)
    found = []
    for name, dr, dc, _back in DIRS:
        nr = row + dr
        nc = col + dc
        if nr < 0 or nc < 0 or nr >= grid.rows or nc >= grid.cols:
            continue
        if cell.walls[name]:
            found.append((nr, nc))
    return found


def solve(grid, start=(0, 0), goal=None):
    if goal is None:
        goal = (grid.rows - 1, grid.cols - 1)
    queue = [start]
    parent = {start: None}
    while len(queue) > 0:
        current = queue.pop(0)
        if current == goal:
            break
        for nxt in neighbors(grid, current[0], current[1]):
            if nxt in parent:
                continue
            parent[nxt] = current
            queue.append(nxt)
    if goal not in parent:
        return None
    path = []
    cursor = goal
    while cursor is not None:
        path.append(cursor)
        cursor = parent[cursor]
    path.reverse()
    return path
