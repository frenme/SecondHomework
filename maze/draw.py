def render(grid, path=None, start=(0, 0), goal=None):
    if goal is None:
        goal = (grid.rows - 1, grid.cols - 1)
    lines = []
    top = "+"
    for _col in range(grid.cols):
        top += "---+"
    lines.append(top)
    for row in range(grid.rows):
        mid = ""
        bot = ""
        for col in range(grid.cols):
            cell = grid.cell(row, col)
            if col == 0:
                mid += "|"
                bot += "+"
            if (row, col) == start:
                mark = "S"
            elif (row, col) == goal:
                mark = "E"
            else:
                mark = " "
            mid += " " + mark + " "
            if cell.walls["E"]:
                mid += "|"
            else:
                mid += " "
            if cell.walls["S"]:
                bot += "---+"
            else:
                bot += "   +"
        lines.append(mid)
        lines.append(bot)
    return "\n".join(lines) + "\n"
