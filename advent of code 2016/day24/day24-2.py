from collections import deque
from itertools import permutations
from pathlib import Path
import time

grid = Path(__file__).with_name("day24.txt").read_text().rstrip("\r\n").splitlines()
points = {int(ch): (r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch.isdigit()}
t0 = time.perf_counter()
distances = {}
for source, start in points.items():
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        pos, distance = queue.popleft()
        for number, target in points.items():
            if target == pos:
                distances[source, number] = distance
        r, c = pos
        for nxt in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if (nxt not in seen and 0 <= nxt[0] < len(grid)
                    and 0 <= nxt[1] < len(grid[0]) and grid[nxt[0]][nxt[1]] != "#"):
                seen.add(nxt)
                queue.append((nxt, distance + 1))
ans = min(sum(distances[a, b] for a, b in zip((0,) + route, route))
          + distances[route[-1], 0]
          for route in permutations(n for n in points if n != 0))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
