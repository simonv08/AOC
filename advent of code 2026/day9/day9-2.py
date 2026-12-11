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
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    count = rows * cols
    active = []
    incident = [[] for _ in range(count)]
    edge_ends = []
    edge_dirs = []
    edge_by_pair = {}

    for r in range(rows):
        for c in range(cols):
            i = r * cols + c
            if grid[r][c] != "#":
                active.append(i)
            for dr, dc in ((1, 0), (0, 1)):
                nr, nc = r + dr, c + dc
                if nr < rows and nc < cols and grid[nr][nc] != "#" and grid[r][c] != "#":
                    j = nr * cols + nc
                    edge = len(edge_ends)
                    edge_ends.append((i, j))
                    edge_dirs.append((dr, dc))
                    edge_by_pair[i, j] = edge
                    incident[i].append(edge)
                    incident[j].append(edge)

    state = [-1] * len(edge_ends)
    for i in active:
        r, c = divmod(i, cols)
        tile = grid[r][c]
        if tile == ".":
            continue
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            has_neighbor = 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#"
            connected = (dr, dc) in PORTS[tile]
            if connected and not has_neighbor:
                raise ValueError(f"Trace at row {r}, column {c} points off the board")
            if has_neighbor:
                j = nr * cols + nc
                edge = edge_by_pair[min(i, j), max(i, j)]
                value = int(connected)
                if state[edge] != -1 and state[edge] != value:
                    raise ValueError("Adjacent known traces have incompatible connections")
                state[edge] = value

    def propagate(edges):
        queue = deque(active)
        queued = set(active)
        while queue:
            i = queue.popleft()
            queued.remove(i)
            selected = sum(edges[e] == 1 for e in incident[i])
            undecided = [e for e in incident[i] if edges[e] == -1]
            if selected > 2 or selected + len(undecided) < 2:
                return False
            required = 0 if selected == 2 else 1 if selected + len(undecided) == 2 else -1
            if required != -1:
                for e in undecided:
                    edges[e] = required
                    a, b = edge_ends[e]
                    if a not in queued:
                        queue.append(a)
                        queued.add(a)
                    if b not in queued:
                        queue.append(b)
                        queued.add(b)
        return True

    def feasible(edges):
        parent = list(range(count))
        size = [1] * count

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for e, value in enumerate(edges):
            if value != 1:
                continue
            a, b = edge_ends[e]
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                if size[root_a] < len(active):
                    return False
            else:
                parent[root_b] = root_a
                size[root_a] += size[root_b]

        adjacency = [[] for _ in range(count)]
        for e, value in enumerate(edges):
            if value != 0:
                a, b = edge_ends[e]
                adjacency[a].append(b)
                adjacency[b].append(a)
        seen = {active[0]}
        stack = [active[0]]
        while stack:
            i = stack.pop()
            for j in adjacency[i]:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        return len(seen) == len(active)

    def search(edges):
        if not propagate(edges) or not feasible(edges):
            return None
        undecided = [e for e, value in enumerate(edges) if value == -1]
        if not undecided:
            return edges
        best_cell = min(
            (i for i in active if any(edges[e] == -1 for e in incident[i])),
            key=lambda i: (
                sum(edges[e] == -1 for e in incident[i]),
                -sum(edges[e] == 1 for e in incident[i]),
            ),
        )
        branch_edge = next(e for e in incident[best_cell] if edges[e] == -1)
        for value in (1, 0):
            branch = edges.copy()
            branch[branch_edge] = value
            result = search(branch)
            if result is not None:
                return result
        return None

    result = search(state)
    if result is None:
        raise ValueError("No single-circuit repair satisfies the board")

    shape_for_ports = {frozenset(ports): tile for tile, ports in PORTS.items() if tile != "#"}
    total = 0
    for i in active:
        r, c = divmod(i, cols)
        ports = set()
        for edge in incident[i]:
            if result[edge] == 1:
                a, b = edge_ends[edge]
                dr, dc = edge_dirs[edge]
                ports.add((dr, dc) if i == a else (-dr, -dc))
        tile = shape_for_ports[frozenset(ports)]
        total += PRINT_TIMES[tile] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    data = Path(__file__).with_name("day9.txt").read_text().rstrip("\r\n")
    grid = data.splitlines()
    t0 = time.perf_counter()
    ans = solve(grid)
    print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
