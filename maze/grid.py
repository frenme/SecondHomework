class Cell(object):
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.walls = {"N": True, "E": True, "S": True, "W": True}


class Grid(object):
    def __init__(self, rows, cols):
        if rows < 2 or cols < 2:
            raise ValueError("maze must be at least 2 by 2")
        self.rows = rows
        self.cols = cols
        self.cells = []
        for row in range(rows):
            line = []
            for col in range(cols):
                line.append(Cell(row, col))
            self.cells.append(line)

    def cell(self, row, col):
        return self.cells[row][col]
