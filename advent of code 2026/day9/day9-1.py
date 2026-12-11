from collections import deque
from pathlib import Path
import time


PORTS = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
    "#": set(),
}
TRACES = "|-F7LJ"
PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    domains = {}

    for r in range(rows):
        for c in range(cols):
            tile = grid[r][c]
            candidates = {tile} if tile != "." else set(TRACES)
            domains[r, c] = candidates

    def neighbors(r, c):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                yield (nr, nc), (dr, dc)

    for (r, c), domain in domains.items():
        domains[r, c] = {
            tile
            for tile in domain
            if all(
                (0 <= r + dr < rows and 0 <= c + dc < cols)
                or (dr, dc) not in PORTS[tile]
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
            )
        }

    queue = deque(
        ((r, c), neighbor)
        for r in range(rows)
        for c in range(cols)
        for neighbor, _ in neighbors(r, c)
    )
    while queue:
        (r, c), (nr, nc) = queue.popleft()
        dr, dc = nr - r, nc - c
        opposite = (-dr, -dc)
        supported = {
            tile
            for tile in domains[r, c]
            if any(
                ((dr, dc) in PORTS[tile]) == (opposite in PORTS[other])
                for other in domains[nr, nc]
            )
        }
        if supported != domains[r, c]:
            domains[r, c] = supported
            for (pr, pc), _ in neighbors(r, c):
                if (pr, pc) != (nr, nc):
                    queue.append(((pr, pc), (r, c)))

    total = 0
    for (r, c), domain in domains.items():
        if not domain:
            raise ValueError(f"No valid trace shape at row {r}, column {c}")
        if len(domain) == 1:
            tile = next(iter(domain))
            if tile in PRINT_TIMES:
                total += PRINT_TIMES[tile] * (1 + r + 1000 * c)
    return total


data = Path(__file__).with_name("day9.txt").read_text().rstrip("\r\n")
grid = data.splitlines()
t0 = time.perf_counter()
ans = solve(grid)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
