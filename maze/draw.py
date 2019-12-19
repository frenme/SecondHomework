def render(grid, path=None, start=(0, 0), goal=None):
    if goal is None:
        goal = (grid.rows - 1, grid.cols - 1)
    marks = set(path or [])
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
            point = (row, col)
            if point == start:
                mark = "S"
            elif point == goal:
                mark = "E"
            elif point in marks:
                mark = "*"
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


def save_png(grid, path, image_path, start=(0, 0), goal=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    if goal is None:
        goal = (grid.rows - 1, grid.cols - 1)
    route = set(path or [])
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect("equal")
    ax.set_xlim(0, grid.cols)
    ax.set_ylim(0, grid.rows)
    ax.axis("off")
    for row in range(grid.rows):
        for col in range(grid.cols):
            cell = grid.cell(row, col)
            x = col
            y = grid.rows - 1 - row
            if cell.walls["N"]:
                ax.plot([x, x + 1], [y + 1, y + 1], color="black", linewidth=1.5)
            if cell.walls["S"]:
                ax.plot([x, x + 1], [y, y], color="black", linewidth=1.5)
            if cell.walls["W"]:
                ax.plot([x, x], [y, y + 1], color="black", linewidth=1.5)
            if cell.walls["E"]:
                ax.plot([x + 1, x + 1], [y, y + 1], color="black", linewidth=1.5)
            point = (row, col)
            if point == start:
                ax.plot(x + 0.5, y + 0.5, "o", color="green", markersize=6)
            elif point == goal:
                ax.plot(x + 0.5, y + 0.5, "o", color="red", markersize=6)
            elif point in route:
                ax.plot(x + 0.5, y + 0.5, "o", color="blue", markersize=4)
    fig.savefig(image_path)
    plt.close(fig)
