from itertools import combinations
from pathlib import Path


Point = tuple[int, int]
Square = tuple[Point, Point, Point, Point]


def count_tree_squares(grid: list[str]) -> int:
    if not grid:
        return 0

    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("Grid rows must all have the same width")

    trees = {
        (x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == "#"
    }

    squares: set[Square] = set()
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx, dy = x2 - x1, y2 - y1
        for px, py in ((-dy, dx), (dy, -dx)):
            third = (x1 + px, y1 + py)
            fourth = (x2 + px, y2 + py)
            if third in trees and fourth in trees:
                squares.add(tuple(sorted(((x1, y1), (x2, y2), third, fourth))))

    return len(squares)


def main() -> None:
    grid = Path(__file__).with_name("day3.txt").read_text().splitlines()
    print(f"Total squares: {count_tree_squares(grid)}")


if __name__ == "__main__":
    main()