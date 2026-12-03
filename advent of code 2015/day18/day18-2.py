import time
from pathlib import Path


def parse_grid(text: str) -> tuple[set[complex], int, int]:
    rows = text.splitlines()
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Grid must be non-empty and rectangular")
    if any(char not in ".#" for row in rows for char in row):
        raise ValueError("Grid may contain only '.' and '#'")
    active = {
        complex(row, col)
        for row, line in enumerate(rows)
        for col, char in enumerate(line)
        if char == "#"
    }
    return active, len(rows), len(rows[0])


def run_lights(active: set[complex], height: int, width: int, steps: int) -> int:
    corners = {
        complex(0, 0),
        complex(0, width - 1),
        complex(height - 1, 0),
        complex(height - 1, width - 1),
    }
    active |= corners
    offsets = tuple(
        complex(dr, dc)
        for dr in (-1, 0, 1)
        for dc in (-1, 0, 1)
        if dr or dc
    )
    for _ in range(steps):
        updated = set()
        for row in range(height):
            for col in range(width):
                cell = complex(row, col)
                count = sum(cell + offset in active for offset in offsets)
                if cell in corners or count == 3 or (cell in active and count == 2):
                    updated.add(cell)
        active = updated
    return len(active)


def main() -> None:
    text = Path(__file__).with_name("day18.txt").read_text().rstrip("\r\n")
    active, height, width = parse_grid(text)

    start = time.perf_counter()
    answer = run_lights(active, height, width, 100)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
