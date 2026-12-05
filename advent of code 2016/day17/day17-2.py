from collections import deque
from hashlib import md5
from pathlib import Path
import time

passcode = Path(__file__).with_name("day17.txt").read_text().strip()
t0 = time.perf_counter()
queue = deque([(0, 0, "")])
ans = 0
while queue:
    x, y, path = queue.popleft()
    if (x, y) == (3, 3):
        ans = len(path)
        continue
    doors = md5((passcode + path).encode()).hexdigest()[:4]
    for (dx, dy, move), value in zip(
        ((0, -1, "U"), (0, 1, "D"), (-1, 0, "L"), (1, 0, "R")), doors
    ):
        nx, ny = x + dx, y + dy
        if value in "bcdef" and 0 <= nx < 4 and 0 <= ny < 4:
            queue.append((nx, ny, path + move))
print(f"{ans} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
