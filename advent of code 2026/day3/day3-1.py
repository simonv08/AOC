from pathlib import Path


def count_tree_squares(grid: list[str]) -> int:
    if not grid:
        return 0

    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("Grid rows must all have the same width")

    squares = 0
    for top in range(len(grid) - 1):
        for left in range(width - 1):
            if grid[top][left] != "#":
                continue

            max_side = min(len(grid) - 1 - top, width - 1 - left)
            for side in range(1, max_side + 1):
                if (
                    grid[top][left + side] == "#"
                    and grid[top + side][left] == "#"
                    and grid[top + side][left + side] == "#"
                ):
                    squares += 1

    return squares


def main() -> None:
    grid = Path(__file__).with_name("day3.txt").read_text().splitlines()
    print(f"Total squares: {count_tree_squares(grid)}")


if __name__ == "__main__":
    main()
