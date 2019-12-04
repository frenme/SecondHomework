import argparse
import sys

from maze.draw import render
from maze.generator import generate
from maze.solver import solve


def main(argv):
    parser = argparse.ArgumentParser(prog="maze")
    parser.add_argument("--rows", type=int, default=8)
    parser.add_argument("--cols", type=int, default=8)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--png", default="")
    args = parser.parse_args(argv[1:])
    if args.rows < 2 or args.cols < 2 or args.rows > 40 or args.cols > 40:
        print("rows and cols must be from 2 to 40")
        return 2
    grid = generate(args.rows, args.cols, args.seed)
    path = solve(grid)
    sys.stdout.write(render(grid, path))
    if args.png:
        from maze.draw import save_png
        save_png(grid, path, args.png)
        print("saved %s" % args.png)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
