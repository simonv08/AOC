from collections import deque
from pathlib import Path
import time

favorite = int(Path(__file__).with_name("day13.txt").read_text().strip())
target = (31, 39)
t0 = time.perf_counter()
queue = deque([((1, 1), 0)])
seen = {(1, 1)}
while queue:
    (x, y), steps = queue.popleft()
    if (x, y) == target:
        ans = steps
        break
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if nx < 0 or ny < 0 or (nx, ny) in seen:
            continue
        value = nx * nx + 3 * nx + 2 * nx * ny + ny + ny * ny + favorite
        if value.bit_count() % 2 == 0:
            seen.add((nx, ny))
            queue.append(((nx, ny), steps + 1))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
