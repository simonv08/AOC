from collections import deque
from heapq import heappop, heappush
from pathlib import Path
import time


def parse(text):
    blocks = [block.strip() for block in text.strip().split("\n\n") if block.strip()]
    if len(blocks) % 3:
        raise ValueError("Expected recursive and mundane maps for every room")

    recursive = {}
    mundane = {}
    for i in range(0, len(blocks), 3):
        name = blocks[i].removeprefix('Room "').removesuffix('":')
        recursive[name] = tuple(blocks[i + 1].splitlines())
        mundane[name] = tuple(blocks[i + 2].splitlines())
    return recursive, mundane


def boundary_distances(grid):
    size = len(grid)
    boundaries = (
        [(0, c) for c in range(size) if grid[0][c] == "."],
        [(r, size - 1) for r in range(size) if grid[r][size - 1] == "."],
        [(size - 1, c) for c in range(size) if grid[size - 1][c] == "."],
        [(r, 0) for r in range(size) if grid[r][0] == "."],
    )
    if any(len(side) != 1 for side in boundaries):
        raise ValueError("Each room must have exactly one doorway per side")

    result = [[float("inf")] * 4 for _ in range(4)]
    for start_side, (start_r, start_c) in enumerate(side[0] for side in boundaries):
        distances = {(start_r, start_c): 0}
        queue = deque([(start_r, start_c)])
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < size
                    and 0 <= nc < size
                    and grid[nr][nc] == "."
                    and (nr, nc) not in distances
                ):
                    distances[nr, nc] = distances[r, c] + 1
                    queue.append((nr, nc))
        for end_side, position in enumerate(side[0] for side in boundaries):
            if position in distances:
                result[start_side][end_side] = distances[position]
    return result


def compose(template, child_distances):
    size = len(template)
    adjacency = [[] for _ in range(size * size * 4)]

    def connect(a, b, distance):
        adjacency[a].append((b, distance))
        adjacency[b].append((a, distance))

    for r, row in enumerate(template):
        for c, name in enumerate(row):
            base = (r * size + c) * 4
            distances = child_distances[name]
            for a in range(4):
                for b in range(a + 1, 4):
                    if distances[a][b] != float("inf"):
                        connect(base + a, base + b, distances[a][b])
            if c + 1 < size:
                connect(base + 1, base + 4 + 3, 1)
            if r + 1 < size:
                connect(base + 2, base + size * 4, 1)

    middle = size // 2
    boundary_nodes = (
        (0, middle, 0),
        (middle, size - 1, 1),
        (size - 1, middle, 2),
        (middle, 0, 3),
    )
    result = [[float("inf")] * 4 for _ in range(4)]
    for start_side, (r, c, port) in enumerate(boundary_nodes):
        start = (r * size + c) * 4 + port
        distances = [float("inf")] * len(adjacency)
        distances[start] = 0
        queue = [(0, start)]
        while queue:
            distance, node = heappop(queue)
            if distance != distances[node]:
                continue
            for neighbor, cost in adjacency[node]:
                candidate = distance + cost
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    heappush(queue, (candidate, neighbor))
        for end_side, (r, c, port) in enumerate(boundary_nodes):
            end = (r * size + c) * 4 + port
            result[start_side][end_side] = distances[end]
    return result


def solve(recursive, mundane, levels):
    distances = {name: boundary_distances(grid) for name, grid in mundane.items()}
    for _ in range(levels):
        distances = {
            name: compose(template, distances)
            for name, template in recursive.items()
        }
    answer = distances["T"][1][3]
    if answer == float("inf"):
        raise ValueError("No path connects the workshop entrance to the receiver")
    return answer


text = Path(__file__).with_name("day12.txt").read_text().rstrip("\r\n")
recursive, mundane = parse(text)
t0 = time.perf_counter()
ans = solve(recursive, mundane, 1)
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")